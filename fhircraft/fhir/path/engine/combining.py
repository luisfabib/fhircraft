"""The filtering module contains the object representations of the combining-category FHIRPath functions."""

__all__ = [
    "Union",
    "Combine",
]

from fhircraft.fhir.path.engine.core import (
    FHIRPathNode,
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathFunction,
)
from fhircraft.fhir.path.environment import FHIRPathEnvironment


class Union(FHIRPathFunction):
    """
    A representation of the FHIRPath [`union()`](https://hl7.org/fhirpath/N1/#unionother-collection) function.

    Attributes:
        other_collection (FHIRPathCollection): The other collection to combine with.
    """

    def __init__(self, other_collection: FHIRPathNode | FHIRPathCollection):
        self.other_collection = other_collection

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Merge the collections in input order, eliminating duplicates using FHIRPath equality.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        from fhircraft.fhir.path.engine.equality import Equals

        other_collection = self._evaluate_argument(
            self.other_collection, collection, environment
        )
        unique_items: list[FHIRPathCollectionItem] = []
        for item in collection._items + other_collection._items:
            if not any(
                Equals(
                    FHIRPathCollection([item]), FHIRPathCollection([previous])
                ).evaluate(collection, environment).first()
                is True
                for previous in unique_items
            ):
                unique_items.append(item)
        return FHIRPathCollection(unique_items)


class Combine(FHIRPathFunction):
    """
    A representation of the FHIRPath [`combine()`](https://hl7.org/fhirpath/N1/#combineother-collection-collection) function.

    Attributes:
        other_collection (FHIRPathCollection): The other collection to combine with.
    """

    def __init__(self, other_collection: FHIRPathNode | FHIRPathCollection):
        self.other_collection = other_collection

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Merge the input and other collections into a single collection without eliminating duplicate
        values. Combining an empty collection with a non-empty collection will return the non-empty
        collection.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        joined_collection = collection.copy()
        other_collection = self._evaluate_argument(
            self.other_collection, collection, environment
        )
        joined_collection.extend(other_collection)
        return FHIRPathCollection.wrap(joined_collection)
