"""The equality module contains the object representations of the equality FHIRPath operators."""

__all__ = [
    "Equals",
    "Equivalent",
    "NotEquals",
    "NotEquivalent",
]

import re
from datetime import date, time
from decimal import Decimal as PythonDecimal
from typing import Any, cast

from pydantic import BaseModel

from fhircraft.exceptions import FHIRPathIncompatibleUnitsError, FHIRPathTypeError
from fhircraft.fhir.path.conversion import (
    common_fhirpath_literal_type,
    has_temporal_format,
    to_common_fhirpath_type,
    to_fhirpath_literal,
)
from fhircraft.fhir.path.engine.core import (
    FHIRPathCollection,
    FHIRPathCollectionItem,
    FHIRPathOperator,
)
from fhircraft.fhir.path.engine.literals import Boolean, FHIRPathLiteral, TypePrecisionError
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.path.utils import _evaluate_left_right_expressions


def _is_literal_value(value: Any) -> bool:
    from fhircraft.fhir.resources.base import FHIRBaseModel, FHIRPrimitiveModel

    return isinstance(
        value,
        (FHIRPathLiteral, FHIRPrimitiveModel, bool, int, float, PythonDecimal, str, date, time),
    ) or (
        isinstance(value, FHIRBaseModel)
        and getattr(type(value), "_type", None) == "Quantity"
    )


def _prepare_values(left: Any, right: Any) -> tuple[Any, Any] | None:
    left_is_literal = _is_literal_value(left)
    right_is_literal = _is_literal_value(right)
    if left_is_literal and right_is_literal:
        left_literal = to_fhirpath_literal(left, allow_unit_text=True)
        right_literal = to_fhirpath_literal(right, allow_unit_text=True)
        common_type = common_fhirpath_literal_type(type(left_literal), type(right_literal))
        if common_type is None:
            return None
        # A String without the format of the temporal type it is compared with is a
        # value of another type (e.g. a raw FHIR date compared with a Time): unequal.
        if not (
            has_temporal_format(left_literal, common_type)
            and has_temporal_format(right_literal, common_type)
        ):
            return None
        return to_common_fhirpath_type(left_literal, right_literal)
    if left_is_literal != right_is_literal or type(left) is not type(right):
        return None
    return left, right


def _equals_values(left: Any, right: Any) -> bool:
    values = _prepare_values(left, right)
    return values is not None and values[0] == values[1]


class Equals(FHIRPathOperator):
    """
    A representation of the FHIRPath [`=`](https://hl7.org/fhirpath/N1/#equals) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = "="

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns true if the left collection is equal to the right collection:

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """
        left, right = self._evaluate_left_and_right(
            collection, environment, singleton=False
        )
        # If either left or right is empty, return empty collection.
        if left is None or right is None:
            return FHIRPathCollection()
        left_values = left if isinstance(left, FHIRPathCollection) else [left]
        right_values = right if isinstance(right, FHIRPathCollection) else [right]
        if len(left_values) != len(right_values):
            return FHIRPathCollection.wrap(False)
        unknown = False
        for left_value, right_value in zip(left_values, right_values):
            try:
                if not _equals_values(left_value, right_value):
                    return FHIRPathCollection.wrap(False)
            except (TypePrecisionError, FHIRPathIncompatibleUnitsError):
                unknown = True
        if unknown:
            return FHIRPathCollection()
        return FHIRPathCollection.wrap(True)


class Equivalent(FHIRPathOperator):
    """
    A representation of the FHIRPath [`~`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = "~"

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        Returns true if the collections are the same.

        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection.
        """

        left_collection, right_collection = _evaluate_left_right_expressions(
            self.left, self.right, collection, environment
        )
        if len(left_collection) == 0 and len(right_collection) == 0:
            equivalent = True
        elif len(left_collection) == 0 or len(right_collection) == 0:
            equivalent = False
        elif len(left_collection) != len(right_collection):
            equivalent = False
        else:
            matches: list[list[int]] = [[] for _ in left_collection]
            failed: list[list[int]] = [[] for _ in left_collection]
            conversion_error: FHIRPathTypeError | None = None
            for left_index, left in enumerate(left_collection):
                for right_index, right in enumerate(right_collection):
                    try:
                        if self._is_equivalent(left, right):
                            matches[left_index].append(right_index)
                    except FHIRPathIncompatibleUnitsError:
                        # Quantities with incomparable units are not equivalent.
                        pass
                    except FHIRPathTypeError as exc:
                        failed[left_index].append(right_index)
                        conversion_error = exc

            def can_match(*edge_sets: list[list[int]]) -> bool:
                assigned: dict[int, int] = {}

                def assign(left_index: int, seen: set[int]) -> bool:
                    for edges in edge_sets:
                        for right_index in edges[left_index]:
                            if right_index in seen:
                                continue
                            seen.add(right_index)
                            if right_index not in assigned or assign(assigned[right_index], seen):
                                assigned[right_index] = left_index
                                return True
                    return False

                return all(assign(index, set()) for index in range(len(left_collection)))

            equivalent = can_match(matches)
            if not equivalent and conversion_error is not None and can_match(
                matches, failed
            ):
                raise conversion_error

        return FHIRPathCollection([FHIRPathCollectionItem.wrap(equivalent)])

    def _is_equivalent(self, left: Any, right: Any) -> bool:
        """
        Check if two FHIRPathCollectionItems are equivalent according to FHIRPath rules.

        Args:
            left: The left item to compare
            right: The right item to compare

        Returns:
            bool: True if the items are equivalent, False otherwise
        """
        # Handle None values
        if left is None and right is None:
            return True
        if left is None or right is None:
            return False

        values = _prepare_values(left, right)
        if values is None:
            return False
        left, right = values

        numeric_types = (int, float, PythonDecimal)
        left_is_numeric = isinstance(left, numeric_types) and not isinstance(left, bool)
        right_is_numeric = isinstance(right, numeric_types) and not isinstance(
            right, bool
        )
        # String equivalence: case-insensitive and normalized whitespace
        if isinstance(left, str) and isinstance(right, str):
            left = re.sub(r"\s+", " ", left).strip().lower()
            right = re.sub(r"\s+", " ", right).strip().lower()
            return left == right

        # Numeric equivalence
        elif left_is_numeric and right_is_numeric:
            def to_decimal(val: int | float | PythonDecimal) -> PythonDecimal:
                return PythonDecimal(repr(val) if isinstance(val, float) else val)

            # Get decimal places for each operand
            def decimal_places(val: PythonDecimal) -> int:
                exponent = val.normalize().as_tuple().exponent
                return max(0, -exponent) if isinstance(exponent, int) else 0

            left_decimal = to_decimal(left)
            right_decimal = to_decimal(right)
            precision = min(decimal_places(left_decimal), decimal_places(right_decimal))
            # Round both to the least precise
            return round(left_decimal, precision) == round(right_decimal, precision)

        # Boolean equivalence
        elif isinstance(left, (bool, Boolean)):
            return left == right

        # For complex types and other cases, fall back to regular equality
        else:
            if isinstance(left, BaseModel) and isinstance(right, BaseModel):
                left = left.model_dump(exclude={"id"}, exclude_unset=True)
                right = right.model_dump(exclude={"id"}, exclude_unset=True)
            if isinstance(left, dict) and isinstance(right, dict):
                left = {key: value for key, value in left.items() if key != "id"}
                right = {key: value for key, value in right.items() if key != "id"}
            try:
                return left == right
            except TypePrecisionError:
                return False


class NotEquals(FHIRPathOperator):
    """
    A representation of the FHIRPath [`!=`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = "!="

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        The converse of the equals operator, returning true if equal returns false; false if equal
        returns true; and empty ({ }) if equal returns empty. In other words, A != B is short-hand for (A = B).not().


        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            FHIRPathCollection: The output collection
        """
        if equals := Equals(self.left, self.right).evaluate(collection, environment):
            return FHIRPathCollection.wrap(not equals[0])
        else:
            return FHIRPathCollection()


class NotEquivalent(FHIRPathOperator):
    """
    A representation of the FHIRPath [`!~`](https://hl7.org/fhirpath/N1/#and) operator.

    Attributes:
        left (FHIRPathNode | FHIRPathCollection): Left operand.
        right (FHIRPathNode | FHIRPathCollection): Right operand.
    """

    operator = "!~"

    def evaluate(
        self, collection: FHIRPathCollection, environment: FHIRPathEnvironment
    ) -> FHIRPathCollection:
        """
        The converse of the equivalent operator, returning true if equivalent returns
        false and false is equivalent returns true. In other words, A !~ B is short-hand for (A ~ B).not().


        Args:
            collection (FHIRPathCollection): The input collection.
            environment (FHIRPathEnvironment): The environment context for the evaluation.

        Returns:
            (FHIRPathCollection): The output collection.
        """
        equivalent = Equivalent(self.left, self.right).evaluate(collection, environment)
        if not equivalent:
            return FHIRPathCollection()
        return FHIRPathCollection.wrap(not equivalent[0])
