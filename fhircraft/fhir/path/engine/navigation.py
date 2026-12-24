"""The tree navigation module contains the object representations of the tree-navigation category FHIRPath functions."""

__all__ = [
    "Children",
    "Descendants",
]

from pydantic import BaseModel

from fhircraft.fhir.path.engine.core import (
    Element,
    FHIRPathCollection,
    FHIRPathFunction,
)
from fhircraft.fhir.path.engine.filtering import Repeat
from fhircraft.fhir.path.environment import FHIRPathEnvironment


class Children(FHIRPathFunction):
    """
    Representation of the FHIRPath [`children()`](https://hl7.org/fhirpath/N1/#children-collection) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns a collection with all immediate child nodes of all items in the input collection.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        children_collection = []
        for value in collection:
            if isinstance(value, BaseModel):
                fields = type(value).model_fields
            elif isinstance(value, dict):
                fields = list(value.keys())
            else:
                fields = []
            for field in fields:
                children_collection.extend(
                    Element(field).evaluate(
                        FHIRPathCollection([value]),
                        environment,
                    )._items
                )
        # Children have no common type: unknown elements of them are not errors.
        return FHIRPathCollection(item.loosened() for item in children_collection)


class Descendants(FHIRPathFunction):
    """
    Representation of the FHIRPath [`descendants()`](https://hl7.org/fhirpath/N1/#descendants-collection) function.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns a collection with all descendant nodes of all items in the input collection. The result does not include
        the nodes in the input collection themselves.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Note:
            This function is a shorthand for `repeat(children())`.
        """
        return Repeat(Children()).evaluate(collection, environment)
