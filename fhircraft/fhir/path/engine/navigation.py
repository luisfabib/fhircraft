"""The tree navigation module contains the object representations of the tree-navigation category FHIRPath functions."""

__all__ = [
    "Children",
    "Descendants",
]

from pydantic import BaseModel

from fhircraft.fhir.path.accessors import allow_typed_choice_names
from fhircraft.fhir.path.engine.core import (
    Element,
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathFunction,
)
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
            FHIRPathCollection: The output collection, marked as unordered: the specification
                leaves the order of children undefined, so order-dependent functions such as
                `first()` reject it.

        Note:
            The keys of a mapping that are not child elements are skipped: `resourceType` and the
            primitive extensions of JSON (`_birthDate`), which are children of the primitive value
            rather than of the mapping. A type-choice element in a mapping is read by its typed key
            (`deceasedBoolean`), the only key it has there.
        """
        children_collection = []
        for value in collection:
            if isinstance(value, BaseModel):
                fields = list(type(value).model_fields)
            elif isinstance(value, dict):
                fields = [
                    key
                    for key in value
                    if key != "resourceType" and not key.startswith("_")
                ]
            else:
                fields = []
            with allow_typed_choice_names():
                for field in fields:
                    children_collection.extend(
                        Element(field).evaluate(
                            FHIRPathCollection([value]),
                            environment,
                        )._items
                    )
        # Children have no common type: unknown elements of them are not errors.
        return FHIRPathCollection(
            (item.loosened() for item in children_collection), unordered=True
        )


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
            This function is a shorthand for `repeat(children())`, except that nodes equal to
            others in value are kept: every node of the tree is its own descendant, and a tree
            has no cycles for `repeat()` to break. Like that of `children()`, the order of the
            result is undefined, so order-dependent functions such as `first()` reject it.
        """

        def descend(items: list[FHIRPathCollectionItem]) -> list[FHIRPathCollectionItem]:
            descendants = []
            for item in items:
                children = Children().evaluate(
                    FHIRPathCollection([item]), environment
                )._items
                descendants.extend(children)
                descendants.extend(descend(children))
            return descendants

        return FHIRPathCollection(descend(collection._items), unordered=True)
