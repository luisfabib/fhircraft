"""Literal conversions, including target-directed temporal string parsing.

FHIRPath defines String-to-temporal conversion as explicit; this module also
supports it when a temporal type is required by validation or comparison.
"""

import re
from datetime import date, datetime, time
from decimal import Decimal as PythonDecimal
from collections.abc import Mapping
from typing import Any, Callable

from fhircraft.exceptions import FHIRPathTypeError
from fhircraft.fhir.path.engine.literals import (
    Boolean,
    Date,
    DateTime,
    Decimal as FHIRPathDecimal,
    FHIRPathLiteral,
    Integer,
    Long,
    Quantity,
    String,
    Time,
)


def _integer_to_decimal(value: Integer) -> FHIRPathLiteral:
    return FHIRPathDecimal(int(value))


def _integer_to_quantity(value: Integer) -> FHIRPathLiteral:
    return Quantity(int(value), "1")


def _long_to_decimal(value: Long) -> FHIRPathLiteral:
    return FHIRPathDecimal(int(value))


def _long_to_quantity(value: Long) -> FHIRPathLiteral:
    return Quantity(int(value), "1")


def _decimal_to_quantity(value: FHIRPathDecimal) -> FHIRPathLiteral:
    return Quantity(float(value), "1")


def _date_to_datetime(value: Date) -> FHIRPathLiteral:
    valuestring = f"@{value.year}"
    if value.month is not None:
        valuestring += f"-{value.month:02d}"
    if value.day is not None:
        valuestring += f"-{value.day:02d}"
    return DateTime(valuestring=f"{valuestring}T")


_DATE_PATTERN = r"(?P<year>\d{4})(?:-(?P<month>\d{2})(?:-(?P<day>\d{2}))?)?"
_TIME_PATTERN = (
    r"(?P<hour>\d{2})(?::(?P<minute>\d{2})"
    r"(?::(?P<second>\d{2})(?:\.\d+)?)?"
    r"(?P<zone>Z|[+-]\d{2}:\d{2})?)?"
)


_TEMPORAL_TYPES = (Date, DateTime, Time)


def _temporal_text_match(
    value: String, target: type[Date] | type[DateTime] | type[Time]
) -> tuple[str, re.Match[str] | None]:
    text = str(value).removeprefix("@")
    if target is Date:
        pattern = _DATE_PATTERN
    elif target is DateTime:
        pattern = rf"{_DATE_PATTERN}(?:T(?:{_TIME_PATTERN})?)?"
    else:
        text = text.removeprefix("T")
        pattern = _TIME_PATTERN
    return text, re.fullmatch(pattern, text)


def has_temporal_format(value: FHIRPathLiteral, target: type[FHIRPathLiteral]) -> bool:
    """Whether *value* can be converted to the temporal *target* type by its format alone.

    Non-String values and non-temporal targets are always reported as convertible.
    A String with the format of *target* may still fail to convert when its
    components are out of range (e.g. `'2024-02-30'` to Date).
    """
    if not isinstance(value, String) or target not in _TEMPORAL_TYPES:
        return True
    return _temporal_text_match(value, target)[1] is not None  # type: ignore[arg-type]


def _string_to_temporal(
    value: String, target: type[Date] | type[DateTime] | type[Time]
) -> FHIRPathLiteral:
    text, match = _temporal_text_match(value, target)
    if match is None:
        raise FHIRPathTypeError(
            f"Cannot convert String {value!r} to {target.__name__}."
        )
    parts = match.groupdict()
    try:
        if target is not Time:
            date(
                int(parts["year"]),
                int(parts.get("month") or 1),
                int(parts.get("day") or 1),
            )
        if parts.get("hour") is not None:
            time(
                int(parts["hour"]),
                int(parts.get("minute") or 0),
                int(parts.get("second") or 0),
            )
        zone = parts.get("zone")
        if zone and zone != "Z":
            hours, minutes = (int(part) for part in zone[1:].split(":"))
            if hours > 14 or minutes > 59 or (hours == 14 and minutes):
                raise ValueError("Invalid timezone offset")
    except ValueError as exc:
        raise FHIRPathTypeError(
            f"Cannot convert String {value!r} to {target.__name__}."
        ) from exc

    if target is Date:
        return Date(valuestring=f"@{text}")
    if target is DateTime:
        return DateTime(valuestring=f"@{text}" if "T" in text else f"@{text}T")
    return Time(valuestring=f"@T{text}")


def _string_to_date(value: String) -> FHIRPathLiteral:
    return _string_to_temporal(value, Date)


def _string_to_datetime(value: String) -> FHIRPathLiteral:
    return _string_to_temporal(value, DateTime)


def _string_to_time(value: String) -> FHIRPathLiteral:
    return _string_to_temporal(value, Time)


FHIRPATH_IMPLICIT_CONVERSIONS: dict[
    tuple[type[FHIRPathLiteral], type[FHIRPathLiteral]],
    Callable[[Any], FHIRPathLiteral],
] = {
    (Integer, FHIRPathDecimal): _integer_to_decimal,
    (Integer, Quantity): _integer_to_quantity,
    (Long, FHIRPathDecimal): _long_to_decimal,
    (Long, Quantity): _long_to_quantity,
    (FHIRPathDecimal, Quantity): _decimal_to_quantity,
    (Date, DateTime): _date_to_datetime,
    (String, Date): _string_to_date,
    (String, DateTime): _string_to_datetime,
    (String, Time): _string_to_time,
}

FHIR_TYPE_TO_LITERAL_TYPE: dict[str, type[FHIRPathLiteral]] = {
    "boolean": Boolean,
    "string": String,
    "uri": String,
    "url": String,
    "code": String,
    "oid": String,
    "id": String,
    "canonical": String,
    "uuid": String,
    "markdown": String,
    "base64Binary": String,
    "integer": Integer,
    "unsignedInt": Integer,
    "positiveInt": Integer,
    "integer64": Long,
    "decimal": FHIRPathDecimal,
    "date": Date,
    "dateTime": DateTime,
    "instant": DateTime,
    "time": Time,
    "Quantity": Quantity,
}

FHIR_QUANTITY_SYSTEMS = frozenset(
    {
        "http://unitsofmeasure.org",
        "http://hl7.org/fhirpath/CodeSystem/calendar-units",
    }
)


def _primitive_value(value: Any) -> Any:
    from fhircraft.fhir.resources.base import FHIRPrimitiveModel

    return value.value if isinstance(value, FHIRPrimitiveModel) else value


def _quantity_amount(amount: Any) -> Any:
    """The amount of a FHIRPath Quantity, which holds an int or a float."""
    return float(amount) if isinstance(amount, PythonDecimal) else amount


def _literal_from_python(value: Any, allow_unit_text: bool = False) -> FHIRPathLiteral:
    if isinstance(value, FHIRPathLiteral):
        return value
    if isinstance(value, bool):
        return Boolean(value)
    if isinstance(value, int):
        return Integer(value)
    if isinstance(value, float):
        return FHIRPathDecimal(str(value))
    if isinstance(value, PythonDecimal):
        return FHIRPathDecimal.from_data(value)
    if isinstance(value, str):
        return String(value)
    if isinstance(value, datetime):
        return DateTime(value_datetime=value)
    if isinstance(value, date):
        return Date(value_date=value)
    if isinstance(value, time):
        return Time(value_time=value)
    if isinstance(value, Mapping) and (
        _is_fhir_quantity(value.get("value"), value.get("code"), value.get("system"))
        or (allow_unit_text and _QUANTITY_KEYS.issuperset(value))
    ):
        # A raw FHIR Quantity (JSON), under the same rules as a Quantity model.
        return _quantity_literal(
            value.get("value"),
            value.get("unit"),
            value.get("code"),
            value.get("system"),
            allow_unit_text,
        )
    raise FHIRPathTypeError(
        f"Cannot implicitly convert Python value of type {type(value).__name__} "
        "to a FHIRPath literal."
    )


#: The elements of a FHIR Quantity, by which a raw mapping is recognized as one.
_QUANTITY_KEYS = frozenset(
    {"id", "extension", "value", "comparator", "unit", "system", "code"}
)


def _quantity_literal(
    amount: Any, unit: Any, code: Any, system: Any, allow_unit_text: bool
) -> Quantity:
    """The FHIRPath Quantity of FHIR Quantity parts.

    A Quantity with a UCUM or calendar-units code converts with that code as
    its unit. With `allow_unit_text`, one without such a code converts with its
    unit text (if any) as an uncoded unit, which is only compatible with the
    same unit text or UCUM unit.

    Raises:
        FHIRPathTypeError: If the Quantity has no numeric value, or no UCUM or
            calendar-units code and `allow_unit_text` is false.
    """
    if _is_fhir_quantity(amount, code, system):
        return Quantity(_quantity_amount(amount), code)
    if not allow_unit_text:
        raise FHIRPathTypeError(
            "FHIR Quantity conversion requires a value, a code, and a "
            "UCUM or FHIRPath calendar-units system."
        )
    if amount is None or isinstance(amount, bool) or not isinstance(
        amount, (int, float, PythonDecimal)
    ):
        raise FHIRPathTypeError("FHIR Quantity conversion requires a numeric value.")
    return Quantity(_quantity_amount(amount), unit or None, coded=False)


def _is_fhir_quantity(amount: Any, code: Any, system: Any) -> bool:
    """Whether FHIR Quantity parts convert to a FHIRPath Quantity."""
    return (
        bool(code)
        and system in FHIR_QUANTITY_SYSTEMS
        and amount is not None
        and not isinstance(amount, bool)
        and isinstance(amount, (int, float, PythonDecimal))
    )


def _literal_from_fhir_model(value: Any, allow_unit_text: bool = False) -> FHIRPathLiteral:
    from fhircraft.fhir.resources.base import FHIRBaseModel, FHIRPrimitiveModel

    if not isinstance(value, FHIRBaseModel):
        raise TypeError("Expected a FHIRBaseModel.")

    fhir_type = getattr(type(value), "_type", None)
    if not isinstance(fhir_type, str):
        raise FHIRPathTypeError("FHIR model has no recognized FHIR type.")
    if fhir_type == "Quantity":
        return _quantity_literal(
            _primitive_value(getattr(value, "value", None)),
            _primitive_value(getattr(value, "unit", None)),
            _primitive_value(getattr(value, "code", None)),
            _primitive_value(getattr(value, "system", None)),
            allow_unit_text,
        )

    if not isinstance(value, FHIRPrimitiveModel):
        raise FHIRPathTypeError(
            f"FHIR type {fhir_type!r} is not convertible to a FHIRPath literal."
        )

    literal_type = FHIR_TYPE_TO_LITERAL_TYPE.get(fhir_type)
    if literal_type is None:
        raise FHIRPathTypeError(
            f"FHIR primitive type {fhir_type!r} has no supported FHIRPath literal mapping."
        )

    primitive_value = _primitive_value(value.value)
    if primitive_value is None:
        raise FHIRPathTypeError(
            f"FHIR primitive type {fhir_type!r} has no value to convert."
        )

    if literal_type is Long:
        if isinstance(primitive_value, int) and not isinstance(primitive_value, bool):
            return Long(primitive_value)
        raise FHIRPathTypeError(
            f"FHIR primitive type {fhir_type!r} has an invalid value type."
        )
    if literal_type in (Boolean, String, Integer, FHIRPathDecimal):
        literal = _literal_from_python(primitive_value)
        if type(literal) is not literal_type:
            raise FHIRPathTypeError(
                f"FHIR primitive type {fhir_type!r} has an invalid value type."
            )
        return literal
    if literal_type is Date:
        if isinstance(primitive_value, (date, datetime)):
            return Date(value_date=primitive_value)
        return Date(valuestring=f"@{primitive_value}")
    if literal_type is DateTime:
        if isinstance(primitive_value, datetime):
            return DateTime(value_datetime=primitive_value)
        return DateTime(valuestring=f"@{primitive_value}")
    if literal_type is Time:
        if isinstance(primitive_value, time):
            return Time(value_time=primitive_value)
        return Time(valuestring=f"@T{primitive_value}")

    raise FHIRPathTypeError(
        f"FHIR primitive type {fhir_type!r} has no supported conversion."
    )


def _convert_to_allowed_type(
    value: FHIRPathLiteral,
    allowed_types: tuple[type[FHIRPathLiteral], ...],
) -> FHIRPathLiteral:
    if isinstance(value, allowed_types):
        return value

    conversion_error = None
    for target_type in allowed_types:
        converter = FHIRPATH_IMPLICIT_CONVERSIONS.get((type(value), target_type))
        if converter is not None:
            try:
                return converter(value)
            except FHIRPathTypeError as exc:
                conversion_error = exc

    if conversion_error is not None:
        raise conversion_error

    allowed_names = ", ".join(t.__name__ for t in allowed_types)
    raise FHIRPathTypeError(
        f"Cannot implicitly convert FHIRPath {type(value).__name__} to any of "
        f"the allowed types: {allowed_names}."
    )


def to_fhirpath_literal(value: Any, *, allow_unit_text: bool = False) -> FHIRPathLiteral:
    """Convert a Python or FHIR value to its corresponding FHIRPath literal.

    Existing literals are returned unchanged. Unsupported values and FHIR
    primitives without a value raise FHIRPathTypeError.

    Args:
        value: The value to convert.
        allow_unit_text: Also convert a FHIR Quantity (model or JSON) without a
            UCUM or calendar-units code, using its unit text as an uncoded unit.
            The comparison operators allow this, so that such quantities
            compare by their unit text.
    """
    from fhircraft.fhir.resources.base import FHIRBaseModel

    if isinstance(value, FHIRBaseModel):
        return _literal_from_fhir_model(value, allow_unit_text)
    return _literal_from_python(value, allow_unit_text)


def common_fhirpath_literal_type(
    left_type: type[FHIRPathLiteral], right_type: type[FHIRPathLiteral]
) -> type[FHIRPathLiteral] | None:
    """Find a common type without attempting value-dependent conversions."""
    if left_type is right_type:
        return left_type
    if (left_type, right_type) in FHIRPATH_IMPLICIT_CONVERSIONS:
        return right_type
    if (right_type, left_type) in FHIRPATH_IMPLICIT_CONVERSIONS:
        return left_type
    for source_type, target_type in FHIRPATH_IMPLICIT_CONVERSIONS:
        if (
            source_type is left_type
            and (right_type, target_type) in FHIRPATH_IMPLICIT_CONVERSIONS
        ):
            return target_type
    return None


def to_common_fhirpath_type(
    left: Any, right: Any, *, allow_unit_text: bool = False
) -> tuple[FHIRPathLiteral, FHIRPathLiteral]:
    """Cast operands to literals and implicitly convert them to a common type.

    `allow_unit_text` is passed on to `to_fhirpath_literal`.
    """
    left_literal = to_fhirpath_literal(left, allow_unit_text=allow_unit_text)
    right_literal = to_fhirpath_literal(right, allow_unit_text=allow_unit_text)
    left_type, right_type = type(left_literal), type(right_literal)
    common_type = common_fhirpath_literal_type(left_type, right_type)
    if common_type is not None:
        return (
            _convert_to_allowed_type(left_literal, (common_type,)),
            _convert_to_allowed_type(right_literal, (common_type,)),
        )

    raise FHIRPathTypeError(
        f"Cannot implicitly convert FHIRPath {left_type.__name__} and "
        f"{right_type.__name__} to a common type."
    )


def validate_fhirpath_parameter(
    value: Any,
    allowed_types: tuple[type[FHIRPathLiteral], ...],
    *,
    allow_unit_text: bool = False,
) -> FHIRPathLiteral:
    """Convert and validate a parameter against its allowed FHIRPath literal types.

    `allow_unit_text` is passed on to `to_fhirpath_literal`.
    """
    if not isinstance(allowed_types, tuple) or not allowed_types:
        raise TypeError("allowed_types must be a non-empty tuple of literal classes.")
    if any(
        not isinstance(literal_type, type)
        or not issubclass(literal_type, FHIRPathLiteral)
        for literal_type in allowed_types
    ):
        raise TypeError("allowed_types must contain only FHIRPathLiteral classes.")

    return _convert_to_allowed_type(
        to_fhirpath_literal(value, allow_unit_text=allow_unit_text), allowed_types
    )
