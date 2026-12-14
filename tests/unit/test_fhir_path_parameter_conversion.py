from datetime import date
from decimal import Decimal as PythonDecimal

import pytest

from fhircraft.exceptions import FHIRPathTypeError
from fhircraft.fhir.path.engine.core import Element
from fhircraft.fhir.path.engine.literals import (
    Boolean,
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
)
from fhircraft.fhir.resources.datatypes.R5.primitive import (
    Integer64 as FHIRInteger64,
)

node = Element("field")


@pytest.mark.parametrize(
    "value, allowed_types, expected",
    [
        ("text", (String,), String("text")),
        (True, (Boolean,), Boolean(True)),
        (4, (Decimal,), Decimal(4)),
        (4, (Quantity,), Quantity(4, "1")),
        (4.5, (Quantity,), Quantity(4.5, "1")),
        (date(2024, 2, 3), (DateTime,), DateTime("@2024-02-03")),
        (PythonDecimal("4.25"), (Decimal,), Decimal(4.25)),
        (FHIRString(value="text"), (String,), String("text")),
        (FHIRBoolean(value=True), (Boolean,), Boolean(True)),
        (FHIRInteger(value=4), (Decimal,), Decimal(4)),
        (FHIRInteger64(value=4), (Long,), Long(4)),
        (FHIRInteger64(value=4), (Decimal,), Decimal(4)),
        (FHIRInteger64(value=4), (Quantity,), Quantity(4, "1")),
        (FHIRDate(value="2024-02-03"), (DateTime,), DateTime("@2024-02-03")),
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


def test_validate_parameter_requires_nonempty_allowed_types():
    with pytest.raises(TypeError, match="non-empty tuple"):
        node.validate_parameter(1, ())
