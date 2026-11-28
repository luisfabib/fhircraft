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
        Merge the two collections into a single collection, eliminating any duplicate values.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        other_collection = (
            self.other_collection.evaluate(collection, environment)
            if isinstance(self.other_collection, FHIRPathNode)
            else self.other_collection
        )
        return FHIRPathCollection(
            [
                FHIRPathCollectionItem.wrap(item)
                for item in list(
                    set(other_collection._items) | set(collection._items)
                )
            ]
        )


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
        other_collection = (
            self.other_collection.evaluate(collection, environment)
            if isinstance(self.other_collection, FHIRPathNode)
            else self.other_collection
        )
        return FHIRPathCollection(collection._items + other_collection._items)
