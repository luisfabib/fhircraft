"""The filtering module contains the object representations of the existence-category FHIRPath functions."""

from typing import Callable

from fhircraft.fhir.path.engine.core import (
    FHIRPathNode,
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathFunction,
)
from fhircraft.fhir.path.engine.filtering import Where
from fhircraft.exceptions import FHIRPathException
from fhircraft.fhir.path.environment import FHIRPathEnvironment

__all__ = [
    "Empty",
    "Exists",
    "All",
    "AllTrue",
    "AnyTrue",
    "AllFalse",
    "AnyFalse",
    "SubsetOf",
    "SupersetOf",
    "Count",
    "Distinct",
    "IsDistinct",
]


class Empty(FHIRPathFunction):
    """
    Representation of the FHIRPath [`empty()`](http://hl7.org/fhirpath/N1/#empty-boolean) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns `True` if the input collection is empty (`{}`) and `False` otherwise.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        return FHIRPathCollection.wrap(len(collection) == 0)


class Exists(FHIRPathFunction):
    """
    Representation of the FHIRPath [`exists()`](http://hl7.org/fhirpath/N1/#existscriteria-expression-boolean) function.

    Attributes:
        criteria (FHIRPathNode): Optional criteria to be applied to the collection prior to the determination of the exists
    """

    def __init__(self, criteria: FHIRPathNode | None = None):
        self.criteria = criteria

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns `True` if the collection has any elements, and `False` otherwise.
        This is the opposite of empty(), and as such is a shorthand for empty().not().
        If the input collection is empty (`{}`), the result is `False`.
        The function can also take an optional criteria to be applied to the collection
        prior to the determination of the exists. In this case, the function is
        shorthand for where(criteria).exists().

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        if self.criteria:
            collection = Where(self.criteria).evaluate(collection, environment)
        return FHIRPathCollection.wrap(len(collection) > 0)

    def __str__(self):
        return f'{self.__class__.__name__.lower()}({self.criteria.__str__() if self.criteria else ""})'

    def __repr__(self):
        criteria_str = str(self.criteria) if self.criteria else ""
        return f"{self.__class__.__name__}({criteria_str})"

    def __eq__(self, other):
        return isinstance(other, self.__class__) and self.criteria == other.criteria


class All(FHIRPathFunction):
    """
    Representation of the FHIRPath [`all()`](https://hl7.org/fhirpath/N1/#allcriteria-expression-boolean) function.

    Attributes:
        criteria (FHIRPathNode): Criteria to be applied to the collection prior to the evalution.
    """

    def __init__(self, criteria: FHIRPathNode | FHIRPathCollection):
        self.criteria = criteria

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns `True` if for every element in the input collection, criteria evaluates to `True`.
        Otherwise, the result is `False`. If the input collection is empty (`{}`), the result is `True`.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        if len(collection) == 0:
            return FHIRPathCollection.wrap(True)
        return FHIRPathCollection(
            [
                FHIRPathCollectionItem.wrap(
                    all(
                        [
                            (
                                self.criteria.evaluate(
                                    FHIRPathCollection([item]),
                                    environment=environment.with_context(item, index),
                                ).single()
                                if isinstance(self.criteria, FHIRPathNode)
                                else item.value == self.criteria
                            )
                            for index, item in enumerate(collection._items)
                        ]
                    )
                )
            ]
        )

    def __str__(self):
        return f"{self.__class__.__name__.lower()}({self.criteria.__str__()})"

    def __repr__(self):
        return f"{self.__class__.__name__}({self.criteria!s})"

    def __eq__(self, other):
        return isinstance(other, self.__class__) and self.criteria == other.criteria


def _all_or_any_boolean(
    collection: FHIRPathCollection, op: Callable, boolean: bool
) -> FHIRPathCollection:
    values = []
    if len(collection) == 0:
        if op == any:
            return FHIRPathCollection.wrap(False)
        else:
            return FHIRPathCollection.wrap(True)
    for value in collection:
        if not isinstance(value, bool):
            raise FHIRPathException(
                f"The collection evaluated by allTrue() has a non-boolean value: {value}"
            )
        values.append(value == boolean)
    return FHIRPathCollection.wrap(op(values))


class AllTrue(FHIRPathFunction):
    """
    Representation of the FHIRPath [`allTrue()`](https://hl7.org/fhirpath/N1/#alltrue-boolean) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Takes a collection of Boolean values and returns `True` if all the items are `True`. If any
        items are `False`, the result is `False`. If the input is empty (`{}`), the result is `True`.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        return _all_or_any_boolean(collection, all, True)


class AnyTrue(FHIRPathFunction):
    """
    Representation of the FHIRPath [`anyTrue()`](https://hl7.org/fhirpath/N1/#anytrue-boolean) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Takes a collection of Boolean values and returns `True` if any of the items are `True`.
        If all the items are `False`, or if the input is empty (`{}`), the result is `False`.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        return _all_or_any_boolean(collection, any, True)


class AllFalse(FHIRPathFunction):
    """
    Representation of the FHIRPath [`allFalse()`](https://hl7.org/fhirpath/N1/#allfalse-boolean) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Takes a collection of Boolean values and returns `True` if all the items are `False`.
        If any items are `True`, the result is `False`. If the input is empty (`{}`), the result is `True`.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        return _all_or_any_boolean(collection, all, False)


class AnyFalse(FHIRPathFunction):
    """
    Representation of the FHIRPath [`anyFalse()`](https://hl7.org/fhirpath/N1/#anyfalse-boolean) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Takes a collection of Boolean values and returns `True` if any of the items are `False`. If all
        the items are `True`, or if the input is empty (`{}`), the result is `False`.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        return _all_or_any_boolean(collection, any, False)


class SubsetOf(FHIRPathFunction):
    """
    Representation of the FHIRPath [`subsetOf()`](https://hl7.org/fhirpath/N1/#subsetofother-collection-boolean) function.

    Attributes:
        other (Union[FHIRPathCollection, FHIRPath]): other collection to which to determine whether input is a subset of.
    """

    def __init__(self, other: FHIRPathCollection | FHIRPathNode):
        self.other = other

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns `True` if all items in the input collection are members of the collection passed as the
        other argument.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection

        Note:
            Conceptually, this function is evaluated by testing each element in the input collection for
            membership in the other collection, with a default of `True`. This means that if the input collection
            is empty (`[]`), the result is `True`, otherwise if the other collection is empty, the result is `False`.
        """
        if len(collection) == 0:
            return FHIRPathCollection.wrap(True)
        other_collection = self._evaluate_argument(self.other, collection, environment)
        if len(other_collection) == 0:
            return FHIRPathCollection.wrap(False)
        for item in collection:
            if item not in other_collection:
                return FHIRPathCollection.wrap(False)
        else:
            return FHIRPathCollection.wrap(True)

    def __eq__(self, other):
        return isinstance(other, self.__class__) and self.other == other.other


class SupersetOf(FHIRPathFunction):
    """
    Representation of the FHIRPath [`supersetOf()`](https://hl7.org/fhirpath/N1/#supersetofother-collection-boolean) function.

    Attributes:
        other (Union[FHIRPathCollection, FHIRPath]): Other collection to which to determine whether input is a superset of.
    """

    def __init__(self, other: FHIRPathCollection | FHIRPathNode):
        self.other = other

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns true if all items in the collection passed as the other argument are
        members of the input collection. Membership is determined using the = (Equals) (=) operation.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection

        Note:
            Conceptually, this function is evaluated by testing each element in the other collection for
            membership in the input collection, with a default of `True`. This means that if the other collection
            is empty (`[]`), the result is `True`, otherwise if the other collection is empty, the result is `False`.
        """
        if len(collection) == 0:
            return FHIRPathCollection.wrap(True)
        other_collection = self._evaluate_argument(self.other, collection, environment)
        if len(other_collection) == 0:
            return FHIRPathCollection.wrap(True)
        for item in other_collection:
            if item not in collection:
                return FHIRPathCollection.wrap(False)
        else:
            return FHIRPathCollection.wrap(True)

    def __eq__(self, other):
        return isinstance(other, self.__class__) and self.other == other.other


class Count(FHIRPathFunction):
    """
    Representation of the FHIRPath [`count()`](https://hl7.org/fhirpath/N1/#count-integer) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns the integer count of the number of items in the input collection. Returns 0 when the input collection is empty.


        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        return FHIRPathCollection.wrap(len(collection))


def _items_equal(
    left: FHIRPathCollectionItem,
    right: FHIRPathCollectionItem,
    collection: FHIRPathCollection,
    environment: FHIRPathEnvironment,
) -> bool | None:
    """Compare two items with the FHIRPath `=` operator; `None` when the result is unknown."""
    from fhircraft.fhir.path.engine.equality import Equals

    result = Equals(
        FHIRPathCollection([left]), FHIRPathCollection([right])
    ).evaluate(collection, environment)
    return None if len(result) == 0 else result.first() is True


class Distinct(FHIRPathFunction):
    """
    Representation of the FHIRPath [`distinct()`](https://hl7.org/fhirpath/N1/#distinct-collection) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns a collection containing only the unique items in the input collection,
        determined with the `=` (Equals) operator. Of each repeated value the last
        occurrence is kept. If the input collection is empty (`[]`), or if two of its
        items cannot be compared (e.g. dates of different precision), the result is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        items = collection._items
        unique_items = []
        for index, item in enumerate(items):
            duplicated = False
            for later in items[index + 1 :]:
                equal = _items_equal(item, later, collection, environment)
                if equal is None:
                    return FHIRPathCollection()
                if equal:
                    duplicated = True
                    break
            if not duplicated:
                unique_items.append(item)
        return FHIRPathCollection(unique_items)


class IsDistinct(FHIRPathFunction):
    """
    Representation of the FHIRPath [`isDistinct()`](https://hl7.org/fhirpath/N1/#isdistinct-boolean) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns `True` if all the items in the input collection are distinct, as
        determined with the `=` (Equals) operator. If the input collection is empty
        (`[]`), the result is `True`. If no two items are equal but some cannot be
        compared (e.g. dates of different precision), the result is empty.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        items = collection._items
        unknown = False
        for index, item in enumerate(items):
            for later in items[index + 1 :]:
                equal = _items_equal(item, later, collection, environment)
                if equal:
                    return FHIRPathCollection.wrap(False)
                if equal is None:
                    unknown = True
        if unknown:
            return FHIRPathCollection()
        return FHIRPathCollection.wrap(True)
