"""The comparison module contains the object representations of the comparison FHIRPath operators."""

__all__ = [
    "GreaterThan",
    "LessThan",
    "LessEqualThan",
    "GreaterEqualThan",
]

from abc import ABC
from operator import ge, gt, le, lt

from fhircraft.fhir.path.conversion import to_common_fhirpath_type
from typing import Any

from fhircraft.exceptions import FHIRPathIncompatibleUnitsError, FHIRPathTypeError
from fhircraft.fhir.path.engine.core import (
    FHIRPathCollection,
    FHIRPathOperator,
)
from fhircraft.fhir.path.engine.literals import (
    Date,
    DateTime,
    Decimal,
    Integer,
    Long,
    Quantity,
    String,
    Time,
    TypePrecisionError,
)
from fhircraft.fhir.path.environment import FHIRPathEnvironment

OrderingLiteral = String | Integer | Long | Decimal | Quantity | Date | DateTime | Time
ORDERING_TYPES = (String, Integer, Long, Decimal, Quantity, Date, DateTime, Time)


class ComparisonOperator(FHIRPathOperator, ABC):
    """
    Compare singleton operands after converting them to a common FHIRPath type.

    Unsupported or incompatible operand types raise FHIRPathTypeError.
    """

    @staticmethod
    def _ordering_operands(
        left: Any, right: Any
    ) -> tuple[OrderingLiteral, OrderingLiteral]:
        left, right = to_common_fhirpath_type(left, right, allow_unit_text=True)
        if not isinstance(left, ORDERING_TYPES) or not isinstance(right, ORDERING_TYPES):
            raise FHIRPathTypeError(
                f"FHIRPath {type(left).__name__} values do not support ordering."
            )
        return left, right


class GreaterThan(ComparisonOperator):
    """
    A representation of the FHIRPath [`>`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = ">"

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        The greater than operator (>) returns true if the first operand is strictly greater than the second.
        The operands must be of the same type, or convertible to the same type using an implicit conversion.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If either expression evaluates to a non-singleton collection.
        """
        # Evaluate the left and right operands within the given context.
        left, right = self._evaluate_left_and_right(collection, environment)
        # If either operand evaluates to an empty collection, return an empty collection.
        if left is None or right is None:
            return FHIRPathCollection()
        left, right = self._ordering_operands(left, right)
        # Attempt to compare the operands, handling incompatible units gracefully.
        try:
            return FHIRPathCollection.wrap(gt(left, right))
        except (FHIRPathIncompatibleUnitsError, TypePrecisionError):
            return FHIRPathCollection()


class LessThan(ComparisonOperator):
    """
    A representation of the FHIRPath [`<`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = "<"

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        The less than operator (<) returns true if the first operand is strictly less than the second.
        The operands must be of the same type, or convertible to the same type using implicit conversion.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If either expression evaluates to a non-singleton collection.
        """
        # Evaluate the left and right operands within the given context.
        left, right = self._evaluate_left_and_right(collection, environment)
        # If either operand evaluates to an empty collection, return an empty collection.
        if left is None or right is None:
            return FHIRPathCollection()
        left, right = self._ordering_operands(left, right)
        # Attempt to compare the operands, handling incompatible units gracefully.
        try:
            return FHIRPathCollection.wrap(lt(left, right))
        except (FHIRPathIncompatibleUnitsError, TypePrecisionError):
            return FHIRPathCollection()

    def __str__(self):
        return f"{self.left} < {self.right}"


class LessEqualThan(ComparisonOperator):
    """
    A representation of the FHIRPath [`<=`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = "<="

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        The less or equal operator (<=) returns true if the first operand is less than or equal to the second.
        The operands must be of the same type, or convertible to the same type using implicit conversion.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If either expression evaluates to a non-singleton collection.
        """
        # Evaluate the left and right operands within the given context.
        left, right = self._evaluate_left_and_right(collection, environment)
        # If either operand evaluates to an empty collection, return an empty collection.
        if left is None or right is None:
            return FHIRPathCollection()
        left, right = self._ordering_operands(left, right)
        # Attempt to compare the operands, handling incompatible units gracefully.
        try:
            return FHIRPathCollection.wrap(le(left, right))
        except (FHIRPathIncompatibleUnitsError, TypePrecisionError):
            return FHIRPathCollection()


class GreaterEqualThan(ComparisonOperator):
    """
    A representation of the FHIRPath [`>=`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = ">="

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        The greater or equal operator (>=) returns true if the first operand is greater than or equal to the second.
        The operands must be of the same type, or convertible to the same type using implicit conversion.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.

        Raises:
            FHIRPathRuntimeError: If either expression evaluates to a non-singleton collection.
        """
        # Evaluate the left and right operands within the given context.
        left, right = self._evaluate_left_and_right(collection, environment)
        # If either operand evaluates to an empty collection, return an empty collection.
        if left is None or right is None:
            return FHIRPathCollection()
        left, right = self._ordering_operands(left, right)
        # Attempt to compare the operands, handling incompatible units gracefully.
        try:
            return FHIRPathCollection.wrap(ge(left, right))
        except (FHIRPathIncompatibleUnitsError, TypePrecisionError):
            return FHIRPathCollection()
