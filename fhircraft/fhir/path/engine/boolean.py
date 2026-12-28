"""
For all boolean operators, the collections passed as operands are first evaluated as Booleans.
The operators then use three-valued logic to propagate empty operands.
"""

__all__ = [
    "And",
    "Or",
    "Xor",
    "Implies",
    "Not",
]

from abc import ABC
from typing import Any

from fhircraft.fhir.path.engine.core import (
    FHIRPathNode,
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathFunction,
    FHIRPathOperator,
)
from fhircraft.exceptions import FHIRPathRuntimeError, FHIRPathTypeError
from fhircraft.fhir.path.environment import FHIRPathEnvironment
import fhircraft.fhir.path.engine.literals as System


class FHIRPathLogicalOperator(FHIRPathOperator, ABC):
    """
    Abstract base class for all FHIRPath logical operators.
    """

    def _as_boolean(self, value: Any) -> bool:
        """*value* evaluated as a Boolean by [singleton evaluation](https://hl7.org/fhirpath/N1/#singleton-evaluation-of-collections):
        a single item that is not a Boolean is `True` (`true and 'foo'` is `true`)."""
        try:
            return self.validate_parameter(value, (System.Boolean,)).to_python()
        except FHIRPathTypeError:
            return True

    def _evaluate_left_and_right_as_booleans(
        self,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> tuple[bool | None, bool | None]:
        left_boolean, right_boolean = super()._evaluate_left_and_right(
            collection, environment
        )
        if left_boolean is not None:
            left_boolean = self._as_boolean(left_boolean)
        if right_boolean is not None:
            right_boolean = self._as_boolean(right_boolean)
        return left_boolean, right_boolean


class And(FHIRPathLogicalOperator):
    """
    A representation of the FHIRPath [`and`](https://hl7.org/fhirpath/N1/#and) boolean logic operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = "and"

    def evaluate(
        self,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> FHIRPathCollection:
        """
        Returns `True` if both operands evaluate to `True`, `False` if either operand evaluates to `False`, and the empty collection (`[]`) otherwise.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        left_boolean, right_boolean = self._evaluate_left_and_right_as_booleans(
            collection, environment
        )
        if left_boolean is None:
            if right_boolean is True:
                return FHIRPathCollection()
            elif right_boolean is False:
                return FHIRPathCollection.wrap(False)
            elif right_boolean is None:
                return FHIRPathCollection()
        elif right_boolean is None:
            if left_boolean is True:
                return FHIRPathCollection()
            elif left_boolean is False:
                return FHIRPathCollection.wrap(False)
            elif left_boolean is None:
                return FHIRPathCollection()
        return FHIRPathCollection.wrap(left_boolean and right_boolean)


class Or(FHIRPathLogicalOperator):
    """
    A representation of the FHIRPath [`or`](https://hl7.org/fhirpath/N1/#or) boolean logic operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = "or"

    def evaluate(
        self,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> FHIRPathCollection:
        """
        Returns `False` if both operands evaluate to `False`, `True` if either operand evaluates to `True`, and empty (`[]`) otherwise.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        left_boolean, right_boolean = self._evaluate_left_and_right_as_booleans(
            collection, environment
        )
        if left_boolean is None:
            if right_boolean is True:
                return FHIRPathCollection.wrap(True)
            else:
                return FHIRPathCollection()
        elif right_boolean is None:
            if left_boolean is True:
                return FHIRPathCollection.wrap(True)
            else:
                return FHIRPathCollection()
        return FHIRPathCollection.wrap(left_boolean or right_boolean)


class Xor(FHIRPathLogicalOperator):
    """
    A representation of the FHIRPath [`xor`](https://hl7.org/fhirpath/N1/#xor) boolean logic operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = "xor"

    def evaluate(
        self,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> FHIRPathCollection:
        """
        Returns `True` if exactly one of the operands evaluates to `True`, `False` if either both operands evaluate to `True` or both operands evaluate to `False`, and the empty collection (`[]`) otherwise.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        left_boolean, right_boolean = self._evaluate_left_and_right_as_booleans(
            collection, environment
        )
        if left_boolean is None or right_boolean is None:
            return FHIRPathCollection()
        return FHIRPathCollection.wrap(left_boolean ^ right_boolean)


class Implies(FHIRPathLogicalOperator):
    """
    A representation of the FHIRPath [`implies`](https://hl7.org/fhirpath/N1/#implies) boolean logic operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = "implies"

    def evaluate(
        self,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> FHIRPathCollection:
        """
        If the left operand evaluates to `True`, this operator returns the boolean evaluation of the right operand. If the
        left operand evaluates to `False`, this operator returns `True`. Otherwise, this operator returns `True` if the right
        operand evaluates to `True`, and the empty collection (`[]`) otherwise.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        left_boolean, right_boolean = self._evaluate_left_and_right_as_booleans(
            collection, environment
        )
        if left_boolean is None:
            if right_boolean is True:
                return FHIRPathCollection.wrap(True)
            elif right_boolean is False:
                return FHIRPathCollection()
            elif right_boolean is None:
                return FHIRPathCollection()
        elif right_boolean is None:
            if left_boolean is True:
                return FHIRPathCollection()
            elif left_boolean is False:
                return FHIRPathCollection.wrap(True)
            elif left_boolean is None:
                return FHIRPathCollection()
        elif left_boolean is True:
            if right_boolean is True:
                return FHIRPathCollection.wrap(True)
            elif right_boolean is False:
                return FHIRPathCollection.wrap(False)
        elif right_boolean is True:
            if left_boolean is True:
                return FHIRPathCollection.wrap(True)
            elif left_boolean is False:
                return FHIRPathCollection.wrap(True)
        elif right_boolean is False and left_boolean is False:
            return FHIRPathCollection.wrap(True)
        return FHIRPathCollection()


class Not(FHIRPathFunction):
    """
    A representation of the FHIRPath [`not`](https://hl7.org/fhirpath/N1/#not) boolean logic function.
    """

    def evaluate(
        self,
        collection: FHIRPathCollection,
        environment: FHIRPathEnvironment,
    ) -> FHIRPathCollection:
        """
        Returns `True` if the input collection evaluates to `False`, and `False` if it evaluates to `True`. Otherwise, the result is empty (`[]`).

        The input is evaluated as a Boolean by [singleton evaluation](https://hl7.org/fhirpath/N1/#singleton-evaluation-of-collections):
        a single item that is not a Boolean evaluates to `True`, whatever its value (so `(0).not()` is `False`).

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        from fhircraft.fhir.resources.base import FHIRPrimitiveModel

        if len(collection) > 1:
            raise FHIRPathRuntimeError(
                "Cannot assert Not() for a collection that has more than one item."
            )
        elif len(collection) == 0:
            return FHIRPathCollection()
        else:
            value = collection[0]
            if isinstance(value, FHIRPrimitiveModel):
                value = value.value
            boolean = value if isinstance(value, bool) else True
            return FHIRPathCollection([FHIRPathCollectionItem.wrap(not boolean)])
