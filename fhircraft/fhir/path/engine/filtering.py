"""The filtering module contains the object representations of the filtering-category FHIRPath functions."""

from typing import Any

from fhircraft.fhir.path.engine.core import (
    FHIRPathNode,
    FHIRPathCollection,
    FHIRPathFunction,
    This,
    TypeSpecifier,
)
from fhircraft.fhir.path.engine.types import As
from fhircraft.fhir.path.environment import FHIRPathEnvironment

__all__ = [
    "Where",
    "Select",
    "Repeat",
    "OfType",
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

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection): The output collection.
        """

        def project_recursively(
            input_collection: FHIRPathCollection,
        ) -> FHIRPathCollection:
            output_collection = FHIRPathCollection()
            for item in input_collection._items:
                new_collection = self.projection.evaluate(
                    FHIRPathCollection([item]),
                    environment.with_context(item),
                )
                output_collection.extend(new_collection._items)
                if len(new_collection) > 0:
                    # The projection's results need not have the type of its input,
                    # so unknown elements of them are not errors when projected again.
                    output_collection.extend(
                        project_recursively(
                            FHIRPathCollection(
                                item.loosened() for item in new_collection._items
                            )
                        )._items
                    )
            return output_collection

        return project_recursively(collection)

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
        items = []
        for item in collection._items:
            items.extend(
                As(This(), self.type)
                .evaluate(FHIRPathCollection([item]), environment)
                ._items
            )
        return FHIRPathCollection(items)

    def __str__(self):
        return f"ofType({self.type})"

    def __repr__(self):
        return f"{self.__class__.__name__}({self.type!s})"

    def __eq__(self, other):
        return isinstance(other, OfType) and other.type == self.type

    def __hash__(self):
        return hash((self.type))
