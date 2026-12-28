"""The filtering module contains the object representations of the filtering-category FHIRPath functions."""

from functools import cmp_to_key
from typing import Any

from fhircraft.exceptions import (
    FHIRPathIncompatibleUnitsError,
    FHIRPathRuntimeError,
    FHIRPathTypeError,
)
from fhircraft.fhir.path.engine.comparison import ComparisonOperator
from fhircraft.fhir.path.engine.core import (
    FHIRPathNode,
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathFunction,
    This,
    TypeSpecifier,
)
from fhircraft.fhir.path.engine.literals import TypePrecisionError
from fhircraft.fhir.path.engine.math import Polarity
from fhircraft.fhir.path.engine.types import As
from fhircraft.fhir.path.environment import FHIRPathEnvironment

__all__ = [
    "Where",
    "Select",
    "Repeat",
    "OfType",
    "Sort",
]


class Where(FHIRPathFunction):
    """
    Representation of the FHIRPath [`where()`](http://hl7.org/fhirpath/N1/#wherecriteria-expression-collection) function.

    Attributes:
        expression (FHIRPathNode): Expression to evaluate for each collection item.
    """

    def __init__(self, expression: FHIRPathNode):
        self.expression = expression

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns a collection containing only those elements in the input collection for which
        the stated criteria expression evaluates to `True`. Elements for which the expression
        evaluates to false or empty (`[]`) are not included in the result.
        If the input collection is empty (`[]`), the result is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection): The output collection.
        """
        expression_collection = [
            self.expression.evaluate(
                FHIRPathCollection([item]),
                environment.with_context(item, index),
            )
            for index, item in enumerate(collection._items)
        ]
        checks = [
            bool(collection[0]) if len(collection) > 0 else False
            for collection in expression_collection
        ]
        return FHIRPathCollection(
            [item for item, check in zip(collection._items, checks) if check]
        )

    def __str__(self):
        return f"{self.__class__.__name__.lower()}({self.expression.__str__()})"

    def __repr__(self):
        return f"{self.__class__.__name__}({self.expression!s})"

    def __eq__(self, other):
        return isinstance(other, Where) and other.expression == self.expression

    def __hash__(self):
        return hash((self.expression))


class Select(FHIRPathFunction):
    """
    Representation of the FHIRPath [`select()`](http://hl7.org/fhirpath/N1/#selectprojection-expression-collection) function.

    Attributes:
        projection (FHIRPathNode): Expression to evaluate for each collection item.
    """

    def __init__(self, projection: FHIRPathNode):
        self.projection = projection

    def evaluate(
        self,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> FHIRPathCollection:
        """
        Evaluates the projection expression for each item in the input collection. The result of each
        evaluation is added to the output collection. If the evaluation results in a collection with
        multiple items, all items are added to the output collection (collections resulting from
        evaluation of projection are flattened). This means that if the evaluation for an element
        results in the empty collection (`[]`), no element is added to the result, and that if the
        input collection is empty (`[]`), the result is empty as well.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection): The output collection.
        """
        return FHIRPathCollection(
            [
                projected_item
                for index, item in enumerate(collection._items)
                for projected_item in self.projection.evaluate(
                    FHIRPathCollection.wrap(item),
                    environment.with_context(item, index),
                )._items
            ]
        )

    def __str__(self):
        return f"{self.__class__.__name__.lower()}({self.projection.__str__()})"

    def __repr__(self):
        return f"{self.__class__.__name__}({self.projection.__repr__()})"

    def __eq__(self, other):
        return isinstance(other, Select) and other.projection == self.projection

    def __hash__(self):
        return hash((self.projection))


class Repeat(FHIRPathFunction):
    """
    Representation of the FHIRPath [`repeat()`](http://hl7.org/fhirpath/N1/#repeatprojection-expression-collection) function.

    Attributes:
        projection (FHIRPathNode): Expression to evaluate for each collection item.
    """

    def __init__(self, projection: FHIRPathNode):
        self.projection = projection

    def evaluate(
        self,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> FHIRPathCollection:
        """
        A version of select that will repeat the projection and add it to the output collection, as
        long as the projection yields new items (as determined by the = (Equals) (=) operator).
        Items the output already holds are neither added again nor projected again, so the
        repetition ends on cycles such as `repeat($this)`.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection): The output collection.
        """
        from fhircraft.fhir.path.engine.existence import _items_equal

        output: list[FHIRPathCollectionItem] = []

        def is_new(item: FHIRPathCollectionItem) -> bool:
            # Items whose equality is unknown (dates of different precision) count as new.
            return not any(
                _items_equal(item, seen, collection, environment) for seen in output
            )

        def project_recursively(input_items: list[FHIRPathCollectionItem]) -> None:
            for item in input_items:
                projected = self.projection.evaluate(
                    FHIRPathCollection([item]),
                    environment.with_context(item),
                )
                new_items = []
                for projected_item in projected._items:
                    if is_new(projected_item):
                        output.append(projected_item)
                        new_items.append(projected_item)
                # The projection's results need not have the type of its input,
                # so unknown elements of them are not errors when projected again.
                project_recursively([new.loosened() for new in new_items])

        project_recursively(collection._items)
        return FHIRPathCollection(output)

    def __str__(self):
        return f"{self.__class__.__name__.lower()}({self.projection.__str__()})"

    def __repr__(self):
        return f"{self.__class__.__name__}({self.projection!s})"

    def __eq__(self, other):
        return isinstance(other, Repeat) and other.projection == self.projection

    def __hash__(self):
        return hash((self.projection))


class OfType(FHIRPathFunction):
    """
    Representation of the FHIRPath [`ofType()`](http://hl7.org/fhirpath/N1/#oftypetype-type-specifier-collection) function.

    Attributes:
        type (class): Type class
    """

    def __init__(self, _type: TypeSpecifier):
        self.type = _type

    def evaluate(
        self,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> FHIRPathCollection:
        """
        Returns a collection that contains all items in the input collection that are of the given type
        or a subclass thereof. If the input collection is empty (`[]`), the result is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection): The output collection.
        """
        if not collection:
            return FHIRPathCollection()
        cast = As(This(), self.type)
        items = []
        for item in collection._items:
            items.extend(cast.evaluate(FHIRPathCollection([item]), environment)._items)
        # Even when no item is of the type, the result has the type it names.
        return FHIRPathCollection(
            items, declared_types=cast._declared_types(environment)
        )

    def __str__(self):
        return f"ofType({self.type})"

    def __repr__(self):
        return f"{self.__class__.__name__}({self.type!s})"

    def __eq__(self, other):
        return isinstance(other, OfType) and other.type == self.type

    def __hash__(self):
        return hash((self.type))


class Sort(FHIRPathFunction):
    """
    Representation of the FHIRPath [`sort()`](https://build.fhir.org/ig/HL7/FHIRPath/en/#sortkeyselector-expression-collection) function.

    A key selector prefixed with the `-` polarity operator (`sort(-family)`) sorts in
    descending order; any other key selector sorts in ascending order. Items with an
    empty key sort before the others in both orders, as the official FHIRPath test cases expect.

    Attributes:
        key_selectors (tuple[FHIRPathNode, ...]): The key selectors as written, polarity included.
    """

    def __init__(self, *key_selectors: FHIRPathNode):
        self.key_selectors = key_selectors

    @property
    def _keys(self) -> list[tuple[FHIRPathNode, bool]]:
        """The key expressions with whether each sorts in descending order."""
        if not self.key_selectors:
            return [(This(), False)]
        return [
            (
                (selector.operand, True)
                if isinstance(selector, Polarity) and selector.operator == "-"
                else (selector, False)
            )
            for selector in self.key_selectors
        ]

    @staticmethod
    def _compare_values(left: Any, right: Any) -> int:
        left, right = ComparisonOperator._ordering_operands(left, right)
        try:
            return (left > right) - (left < right)
        except TypePrecisionError:
            # Values of different precision without an order keep their input order.
            return 0
        except FHIRPathIncompatibleUnitsError as error:
            raise FHIRPathTypeError(
                f"Cannot sort quantities with incompatible units: {error}"
            ) from error

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the input collection sorted by the key selectors. Each key selector is evaluated
        on each item (as `$this`) and must yield an empty or singleton collection; items are ordered
        by the first key, and items with equal keys by the next one. An empty key sorts before any
        other value, whatever the order of its key selector. Without key selectors the items are
        sorted by their own values. Items whose keys are all equal keep their input order. If the
        input collection is empty, the result is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If a key selector yields more than one item.
            FHIRPathTypeError: If keys of different items cannot be ordered against each other.
        """
        keys = self._keys

        def key_values(item: FHIRPathCollectionItem) -> list[Any]:
            values = []
            for expression, _ in keys:
                result = expression.evaluate(
                    FHIRPathCollection([item]), environment.with_context(item)
                ).with_values()
                if len(result) > 1:
                    raise FHIRPathRuntimeError(
                        f"Key selector {expression} of sort() must evaluate to an empty "
                        f"or singleton collection, but returned {len(result)} items."
                    )
                values.append(result._items[0].typed_value if result else None)
            return values

        def compare(left: tuple[list[Any], Any], right: tuple[list[Any], Any]) -> int:
            for (_, descending), left_value, right_value in zip(
                keys, left[0], right[0]
            ):
                if left_value is None or right_value is None:
                    # An empty key sorts first, in descending order too.
                    order = (left_value is not None) - (right_value is not None)
                    if order:
                        return order
                    continue
                order = self._compare_values(left_value, right_value)
                if order:
                    return -order if descending else order
            return 0

        keyed = [(key_values(item), item) for item in collection._items]
        keyed.sort(key=cmp_to_key(compare))
        return FHIRPathCollection([item for _, item in keyed])

    def __str__(self):
        return f"sort({', '.join(str(selector) for selector in self.key_selectors)})"

    def __repr__(self):
        return f"{self.__class__.__name__}({', '.join(repr(selector) for selector in self.key_selectors)})"

    def __eq__(self, other):
        return isinstance(other, Sort) and other.key_selectors == self.key_selectors

    def __hash__(self):
        return hash(self.key_selectors)
