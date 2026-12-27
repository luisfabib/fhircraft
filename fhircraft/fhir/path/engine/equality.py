"""The equality module contains the object representations of the equality FHIRPath operators."""

__all__ = [
    "Equals",
    "Equivalent",
    "NotEquals",
    "NotEquivalent",
]

import re
from collections.abc import Mapping
from datetime import date, time
from decimal import Decimal as PythonDecimal, localcontext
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
from fhircraft.fhir.path.engine.literals import (
    Boolean,
    FHIRPathLiteral,
    Quantity,
    TypePrecisionError,
)
from fhircraft.fhir.path.collection import is_valueless_primitive
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.path.utils import _evaluate_left_right_expressions


def _is_quantity_json(item: FHIRPathCollectionItem) -> bool:
    """Whether the item is a raw FHIR Quantity (JSON), as known from where it was read."""
    if not isinstance(item.value, Mapping) or item.accessor is None:
        return False
    model = item.accessor.mapping_model(item.value)
    return getattr(model, "_type", None) == "Quantity"


def _operand_values(collection: FHIRPathCollection) -> list[tuple[Any, bool]]:
    """The values of an operand, each with whether it is a raw FHIR Quantity.

    The type of a mapping is known only from its location, so it is taken from
    the collection item before the value is compared.
    """
    return [(item.value, _is_quantity_json(item)) for item in collection._items]


def _is_literal_value(value: Any, is_quantity_json: bool = False) -> bool:
    from fhircraft.fhir.resources.base import FHIRBaseModel, FHIRPrimitiveModel

    return is_quantity_json or isinstance(
        value,
        (FHIRPathLiteral, FHIRPrimitiveModel, bool, int, float, PythonDecimal, str, date, time),
    ) or (
        isinstance(value, FHIRBaseModel)
        and getattr(type(value), "_type", None) == "Quantity"
    )


def _prepare_values(
    left: tuple[Any, bool], right: tuple[Any, bool]
) -> tuple[Any, Any] | None:
    """Bring two operand values (from `_operand_values`) to comparable values.

    Returns `None` when the values are of different types and so are unequal.
    """
    (left, left_is_quantity_json), (right, right_is_quantity_json) = left, right
    left_is_literal = _is_literal_value(left, left_is_quantity_json)
    right_is_literal = _is_literal_value(right, right_is_quantity_json)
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


def _equals_values(left: tuple[Any, bool], right: tuple[Any, bool]) -> bool:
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
        left, right = _evaluate_left_right_expressions(
            self.left, self.right, collection, environment
        )
        # If either left or right is empty (or a missing value, such as a FHIR primitive
        # without a value), return empty collection.
        if any(
            len(side) == 0
            or (len(side) == 1 and (side[0] is None or is_valueless_primitive(side[0])))
            for side in (left, right)
        ):
            return FHIRPathCollection()
        left_values = _operand_values(left)
        right_values = _operand_values(right)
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
            for left_index, left in enumerate(_operand_values(left_collection)):
                for right_index, right in enumerate(_operand_values(right_collection)):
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

    def _is_equivalent(self, left: tuple[Any, bool], right: tuple[Any, bool]) -> bool:
        """
        Check if two operand values are equivalent according to FHIRPath rules.

        Args:
            left: The left value to compare, from `_operand_values`
            right: The right value to compare, from `_operand_values`

        Returns:
            bool: True if the values are equivalent, False otherwise
        """
        # Handle None values
        if left[0] is None and right[0] is None:
            return True
        if left[0] is None or right[0] is None:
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
                # Counted from the digits, without trailing zeros: `normalize()`
                # would overflow on `1E+999999999`.
                _, digits, exponent = val.as_tuple()
                if not isinstance(exponent, int) or not any(digits):
                    return 0
                trailing_zeros = len(digits) - len(
                    "".join(map(str, digits)).rstrip("0")
                )
                return max(0, -(exponent + trailing_zeros))

            def round_to(val: PythonDecimal, places: int) -> PythonDecimal:
                _, digits, exponent = val.as_tuple()
                # Rounding keeps a value without digits beyond `places` as it is; so
                # `1E+999999999` is never expanded to its billion integer digits.
                if not isinstance(exponent, int) or exponent >= -places:
                    return val
                with localcontext() as context:
                    context.prec = max(context.prec, len(digits) + 1)
                    return round(val, places)

            left_decimal = to_decimal(left)
            right_decimal = to_decimal(right)
            precision = min(decimal_places(left_decimal), decimal_places(right_decimal))
            # Round both to the least precise
            return round_to(left_decimal, precision) == round_to(right_decimal, precision)

        # Quantity equivalence: calendar durations match their UCUM durations
        elif isinstance(left, Quantity) and isinstance(right, Quantity):
            return left.is_equivalent_to(right)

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
