"""Implicit conversions for FHIRPath literal parameters."""

from datetime import date, datetime, time
from decimal import Decimal as PythonDecimal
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
    return DateTime(valuestring=valuestring)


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
}

FHIR_TYPE_TO_LITERAL_TYPE: dict[str, type[FHIRPathLiteral]] = {
    "boolean": Boolean,
    "string": String,
    "uri": String,
    "code": String,
    "oid": String,
    "id": String,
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


def _literal_from_python(value: Any) -> FHIRPathLiteral:
    if isinstance(value, FHIRPathLiteral):
        return value
    if isinstance(value, bool):
        return Boolean(value)
    if isinstance(value, int):
        return Integer(value)
    if isinstance(value, (float, PythonDecimal)):
        return FHIRPathDecimal(value)
    if isinstance(value, str):
        return String(value)
    if isinstance(value, datetime):
        return DateTime(value_datetime=value)
    if isinstance(value, date):
        return Date(value_date=value)
    if isinstance(value, time):
        return Time(value_time=value)
    raise FHIRPathTypeError(
        f"Cannot implicitly convert Python value of type {type(value).__name__} "
        "to a FHIRPath literal."
    )


def _literal_from_fhir_model(value: Any) -> FHIRPathLiteral:
    from fhircraft.fhir.resources.base import FHIRBaseModel, FHIRPrimitiveModel

    if not isinstance(value, FHIRBaseModel):
        raise TypeError("Expected a FHIRBaseModel.")

    fhir_type = getattr(type(value), "_type", None)
    if not isinstance(fhir_type, str):
        raise FHIRPathTypeError("FHIR model has no recognized FHIR type.")
    if fhir_type == "Quantity":
        code = _primitive_value(getattr(value, "code", None))
        system = _primitive_value(getattr(value, "system", None))
        amount = _primitive_value(getattr(value, "value", None))
        if (
            not code
            or system not in FHIR_QUANTITY_SYSTEMS
            or amount is None
            or isinstance(amount, bool)
            or not isinstance(amount, (int, float))
        ):
            raise FHIRPathTypeError(
                "FHIR Quantity conversion requires a value, a code, and a "
                "UCUM or FHIRPath calendar-units system."
            )
        return Quantity(amount, code)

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

    for target_type in allowed_types:
        converter = FHIRPATH_IMPLICIT_CONVERSIONS.get((type(value), target_type))
        if converter is not None:
            return converter(value)

    allowed_names = ", ".join(t.__name__ for t in allowed_types)
    raise FHIRPathTypeError(
        f"Cannot implicitly convert FHIRPath {type(value).__name__} to any of "
        f"the allowed types: {allowed_names}."
    )


def validate_fhirpath_parameter(
    value: Any,
    allowed_types: tuple[type[FHIRPathLiteral], ...],
) -> FHIRPathLiteral:
    """Convert and validate a parameter against its allowed FHIRPath literal types."""
    if not isinstance(allowed_types, tuple) or not allowed_types:
        raise TypeError("allowed_types must be a non-empty tuple of literal classes.")
    if any(
        not isinstance(literal_type, type)
        or not issubclass(literal_type, FHIRPathLiteral)
        for literal_type in allowed_types
    ):
        raise TypeError("allowed_types must contain only FHIRPathLiteral classes.")

    from fhircraft.fhir.resources.base import FHIRBaseModel

    literal = (
        _literal_from_fhir_model(value)
        if isinstance(value, FHIRBaseModel)
        else _literal_from_python(value)
    )
    return _convert_to_allowed_type(literal, allowed_types)
