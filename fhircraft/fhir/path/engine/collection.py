"""The comparison module contains the object representations of the collection FHIRPath operators."""

from fhircraft.fhir.path.engine.combining import Union as UnionFunction
from fhircraft.fhir.path.engine.core import (
    FHIRPathNode,
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathOperator,
)
from fhircraft.exceptions import FHIRPathRuntimeError
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.path.utils import _evaluate_left_right_expressions

__all__ = [
    "Union",
    "Contains",
    "In",
]


class Union(FHIRPathOperator):
    """
    A representation of the FHIRPath [`|`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Merge the left and right collections in order, eliminating duplicate values
        using FHIRPath equality.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        # Evaluate both operands as whole collections: an empty operand stays empty
        # (not a `None` item), and the union still removes duplicates from the other.
        left, right = (
            (
                operand.evaluate(collection, environment.copy())
                if isinstance(operand, FHIRPathNode)
                else FHIRPathCollection.wrap(operand)
            )
            for operand in (self.left, self.right)
        )
        return UnionFunction(right).evaluate(left, environment)

    def __str__(self):
        return f"{self.left} | {self.right}"


class In(FHIRPathOperator):
    """
    A representation of the FHIRPath [`in`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        If the left operand is a collection with a single item, this operator returns true if the item is in the
        right operand using equality semantics. If the left-hand side of the operator is empty, the result is empty,
        if the right-hand side is empty, the result is false. If the left operand has multiple items, an exception is thrown.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If the left expression evaluates to a non-singleton collection.
        """
        # Evaluate the left and right operands without enforcing singleton constraint
        left, right = self._evaluate_left_and_right(
            collection, environment, singleton=False
        )
        # If left evaluates to empty, return empty collection
        if left is None:
            return FHIRPathCollection()
        # If right evaluates to empty, return false
        if right is None:
            return FHIRPathCollection.wrap(False)
        # If left evaluates to a collection with multiple items, raise an error
        if isinstance(left, FHIRPathCollection):
            raise FHIRPathRuntimeError(
                "Left expression evaluates to a non-singleton collection."
            )
        return FHIRPathCollection([FHIRPathCollectionItem.wrap(left in right)])

    def __str__(self):
        return f"{self.left} in {self.right}"


class Contains(FHIRPathOperator):
    """
    A representation of the FHIRPath [`contains`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        If the right operand is a collection with a single item, this operator returns true if the item is in the
        left operand using equality semantics. If the right-hand side of the operator is empty, the result is empty,
        if the left-hand side is empty, the result is false. This is the converse operation of `in`.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathException: If the left expression evaluates to a non-singleton collection.
        """
        # Evaluate the left and right operands without enforcing singleton constraint
        left, right = self._evaluate_left_and_right(
            collection, environment, singleton=False
        )
        # If right evaluates to empty, return empty collection
        if right is None:
            return FHIRPathCollection()
        # If left evaluates to empty, return false
        if left is None:
            return FHIRPathCollection.wrap(False)
        # If right evaluates to a collection with multiple items, raise an error
        if isinstance(right, FHIRPathCollection):
            raise FHIRPathRuntimeError(
                "Right expression evaluates to a non-singleton collection."
            )
        return FHIRPathCollection([FHIRPathCollectionItem.wrap(right in left)])

    def __str__(self):
        return f"{self.left} contains {self.right}"
