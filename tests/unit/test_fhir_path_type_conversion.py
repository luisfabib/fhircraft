from datetime import date, datetime, time
from decimal import Decimal as PythonDecimal

import pytest

from fhircraft.exceptions import FHIRPathTypeError
from fhircraft.fhir.path.conversion import to_fhirpath_literal
from fhircraft.fhir.path.engine.core import Element
from fhircraft.fhir.path.engine.literals import (
    Boolean,
    Date,
    DateTime,
    Decimal,
    FHIRPathLiteral,
    Integer,
    Long,
    Quantity,
    String,
    Time,
)
from fhircraft.fhir.resources.datatypes.R4.complex.quantity import (
    Quantity as FHIRQuantity,
)
from fhircraft.fhir.resources.datatypes.R4.primitive import (
    Boolean as FHIRBoolean,
    Date as FHIRDate,
    Integer as FHIRInteger,
    String as FHIRString,
    Url as FHIRUrl,
)
from fhircraft.fhir.resources.datatypes.R5.primitive import (
    Integer64 as FHIRInteger64,
)

node = Element("field")


@pytest.mark.parametrize(
    "value, expected_type, expected",
    [
        (False, Boolean, False),
        (True, Boolean, True),
        (0, Integer, 0),
        (3, Integer, 3),
        (1.25, Decimal, 1.25),
        (PythonDecimal("2.5"), Decimal, 2.5),
        ("text", String, "text"),
        (date(2024, 2, 3), Date, Date("@2024-02-03")),
        (datetime(2024, 2, 3, 12, 30), DateTime, DateTime("@2024-02-03T12:30:00")),
        (time(12, 30), Time, Time("@T12:30:00")),
        (FHIRString(value="text"), String, "text"),
        (FHIRUrl(value="http://example.org"), String, "http://example.org"),
        (FHIRBoolean(value=False), Boolean, False),
        (FHIRInteger(value=4), Integer, 4),
        (FHIRInteger64(value=4), Long, 4),
        (FHIRDate(value="2024-02"), Date, Date("@2024-02")),
        (
            FHIRQuantity(value=0, system="http://unitsofmeasure.org", code="m"),
            Quantity,
            Quantity(0, "m"),
        ),
    ],
)
def test_to_fhirpath_literal(value, expected_type, expected):
    result = to_fhirpath_literal(value)
    assert type(result) is expected_type
    assert result.to_python() == expected


@pytest.mark.parametrize(
    "literal",
    [
        Boolean(False),
        String("text"),
        Integer(1),
        Long(1),
        Decimal(1.0),
        Quantity(1, "m"),
        Date("@2024"),
        DateTime("@2024-02-03T12:30"),
        Time("@T12:30"),
    ],
)
def test_to_fhirpath_literal_preserves_existing_literal(literal):
    assert to_fhirpath_literal(literal) is literal


@pytest.mark.parametrize(
    "value",
    [
        None,
        [],
        {},
        object(),
        FHIRString.model_construct(value=None),
        FHIRQuantity(value=1, unit="m"),
        {"value": 1, "unit": "m"},
        {"value": None, "system": "http://unitsofmeasure.org", "code": "m"},
        {"value": True, "system": "http://unitsofmeasure.org", "code": "m"},
    ],
)
def test_to_fhirpath_literal_rejects_unsupported_values(value):
    with pytest.raises(FHIRPathTypeError):
        to_fhirpath_literal(value)


@pytest.mark.parametrize(
    "value, unit",
    [
        (FHIRQuantity(value=1, unit="m"), "m"),
        ({"value": 1, "unit": "m"}, "m"),
        (FHIRQuantity(value=1), None),
        ({"value": 1}, None),
        ({"value": 1, "unit": "m", "code": "m", "system": "http://snomed.info/sct"}, "m"),
    ],
)
def test_to_fhirpath_literal__allow_unit_text_converts_quantity_without_ucum_code(
    value, unit
):
    literal = to_fhirpath_literal(value, allow_unit_text=True)
    assert isinstance(literal, Quantity)
    assert (literal.value, literal.unit, literal.coded) == (1, unit, False)


def test_to_fhirpath_literal__allow_unit_text_keeps_ucum_code_as_unit():
    raw = {"value": 1, "unit": "milligram", "system": "http://unitsofmeasure.org", "code": "mg"}
    literal = to_fhirpath_literal(raw, allow_unit_text=True)
    assert (literal.unit, literal.coded) == ("mg", True)


@pytest.mark.parametrize(
    "value",
    [
        {"value": None, "unit": "m"},
        {"value": True, "unit": "m"},
        {"value": 1, "unit": "m", "currency": "EUR"},
    ],
)
def test_to_fhirpath_literal__allow_unit_text_rejects_non_quantities(value):
    with pytest.raises(FHIRPathTypeError):
        to_fhirpath_literal(value, allow_unit_text=True)


def test_to_fhirpath_literal__converts_raw_fhir_quantity():
    raw = {"value": 2.5, "unit": "mg", "system": "http://unitsofmeasure.org", "code": "mg"}
    assert to_fhirpath_literal(raw) == Quantity(2.5, "mg")


def test_to_fhirpath_literal__fhir_quantity_decimal_amount_becomes_float():
    quantity = FHIRQuantity(value="1e999999999", system="http://unitsofmeasure.org", code="kg")
    literal = to_fhirpath_literal(quantity)
    assert isinstance(literal.value, float)
    assert literal == Quantity(float("inf"), "kg")


def test_to_fhirpath_literal__raw_quantity_decimal_amount_becomes_float():
    raw = {"value": PythonDecimal("2.50"), "system": "http://unitsofmeasure.org", "code": "mg"}
    literal = to_fhirpath_literal(raw)
    assert isinstance(literal.value, float)
    assert literal == Quantity(2.5, "mg")


@pytest.mark.parametrize(
    "value, allowed_types, expected",
    [
        ("text", (String,), String("text")),
        (True, (Boolean,), Boolean(True)),
        (4, (Decimal,), Decimal(4)),
        (4, (Quantity,), Quantity(4, "1")),
        (4.5, (Quantity,), Quantity(4.5, "1")),
        (FHIRString(value="2024-02-03"), (DateTime,), DateTime("@2024-02-03T")),
        ("2024-02-03", (DateTime,), DateTime("@2024-02-03T")),
        (datetime(2024, 2, 3), (DateTime,), DateTime("@2024-02-03T00:00:00")),
        (date(2024, 2, 3), (DateTime,), DateTime("@2024-02-03T")),
        (PythonDecimal("4.25"), (Decimal,), Decimal(4.25)),
        (FHIRString(value="text"), (String,), String("text")),
        (FHIRBoolean(value=True), (Boolean,), Boolean(True)),
        (FHIRInteger(value=4), (Decimal,), Decimal(4)),
        (FHIRInteger64(value=4), (Long,), Long(4)),
        (FHIRInteger64(value=4), (Decimal,), Decimal(4)),
        (FHIRInteger64(value=4), (Quantity,), Quantity(4, "1")),
        (FHIRDate(value="2024-02-03"), (DateTime,), DateTime("@2024-02-03T")),
        (
            FHIRQuantity(
                value=4,
                system="http://unitsofmeasure.org",
                code="m",
                unit="meter",
            ),
            (Quantity,),
            Quantity(4, "m"),
        ),
    ],
)
def test_validate_parameter_converts_supported_values(value, allowed_types, expected):
    result = node.validate_parameter(value, allowed_types)

    assert isinstance(result, allowed_types)
    assert result == expected


@pytest.mark.parametrize(
    "value, allowed_types",
    [
        (Integer(1), (Boolean,)),
        (Decimal(1.0), (Integer,)),
        (String("1"), (Integer,)),
        (date(2024, 2, 3), (Time,)),
        (FHIRDate(value="2024-02-03"), (Time,)),
        (
            FHIRQuantity(
                value=4,
                system="http://example.org/units",
                code="m",
                unit="meter",
            ),
            (Quantity,),
        ),
        (FHIRInteger64(value=4), (Integer,)),
    ],
)
def test_validate_parameter_rejects_unsupported_conversions(value, allowed_types):
    with pytest.raises(FHIRPathTypeError):
        node.validate_parameter(value, allowed_types)


def test_validate_parameter_returns_allowed_literal_unchanged():
    literal = Integer(5)

    assert node.validate_parameter(literal, (Integer,)) is literal
    assert isinstance(literal, FHIRPathLiteral)


def test_date_to_datetime_conversion_preserves_day_precision():
    converted = node.validate_parameter(date(2024, 2, 3), (DateTime,))

    assert isinstance(converted, DateTime)
    assert (converted.year, converted.month, converted.day) == (2024, 2, 3)
    assert converted.hour is None


@pytest.mark.parametrize(
    "value, target, expected_parts",
    [
        ("2024", Date, (2024, None, None)),
        ("2024-02", Date, (2024, 2, None)),
        ("@2024-02-29", Date, (2024, 2, 29)),
        (
            "2024-02-29T12:34:56.5+01:30",
            DateTime,
            (2024, 2, 29, 12, 34, 56.5, 1, 30),
        ),
        ("2024-02T12:34", DateTime, (2024, 2, None, 12, 34, None, None, None)),
        ("12:34:56.5Z", Time, (12, 34, 56.5, 0, 0)),
        ("@T12:34", Time, (12, 34, None, None, None)),
    ],
)
def test_validate_parameter_parses_temporal_strings(value, target, expected_parts):
    result = node.validate_parameter(value, (target,))
    if target is Date:
        fields = ("year", "month", "day")
    elif target is DateTime:
        fields = (
            "year", "month", "day", "hour", "minute", "second", "hour_shift", "minute_shift"
        )
    else:
        fields = ("hour", "minute", "second", "hour_shift", "minute_shift")
    assert tuple(getattr(result, field) for field in fields) == expected_parts


@pytest.mark.parametrize(
    "value, target",
    [
        ("2024-02-30", Date),
        ("2024-13", Date),
        ("2024-02-03garbage", Date),
        ("2024-02-03T25:00", DateTime),
        ("2024-02-03T12:34+15:00", DateTime),
        ("12:60", Time),
        ("12:34junk", Time),
        ("not a date", DateTime),
    ],
)
def test_validate_parameter_rejects_invalid_temporal_strings(value, target):
    with pytest.raises(FHIRPathTypeError):
        node.validate_parameter(value, (target,))


def test_validate_parameter_tries_other_temporal_targets():
    result = node.validate_parameter("2024-02-03T12:34", (Date, DateTime))
    assert isinstance(result, DateTime)
    assert (result.day, result.hour, result.minute) == (3, 12, 34)


def test_validate_parameter_keeps_string_when_allowed():
    assert type(node.validate_parameter("2024-02-03", (Date, String))) is String


def test_validate_parameter_requires_nonempty_allowed_types():
    with pytest.raises(TypeError, match="non-empty tuple"):
        node.validate_parameter(1, ())
