from fhircraft.fhir.path.collection import FHIRPathCollection
from collections import namedtuple

from unittest.mock import patch
import pytest

from fhircraft.exceptions import (
    FHIRPathIncompatibleUnitsError,
    FHIRPathRuntimeError,
    FHIRPathTypeError,
    FHIRPathWarning,
)
from fhircraft.fhir.path.engine.additional import GetValue
from fhircraft.fhir.path.engine.core import *
from fhircraft.fhir.path.engine.environment import EnvironmentVariable
import fhircraft.fhir.path.engine.literals as System
from decimal import Decimal as PythonDecimal
from fhircraft.fhir.path.engine.literals import Date, DateTime, Quantity, Time
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.resources.datatypes.R4.complex import (
    Quantity as R4_Quantity,
    Age as R4_Age,
)
from fhircraft.fhir.resources.datatypes.R4.primitive import (
    String as FHIRString,
    Integer as FHIRInteger,
    Decimal as FHIRDecimal,
)
from fhircraft.fhir.path.engine.math import *

env = FHIRPathEnvironment.empty()


# -------------
# Addition
# -------------

addition_cases = (
    (2, 2, 4),
    (2.2, 2.2, 4.4),
    (1.2, 0.6, 1.8),
    ("AB", "C", "ABC"),
    (Quantity(2, "mg"), Quantity(2, "mg"), Quantity(4, "mg")),
    (
        R4_Quantity(value=2, code="g", system="http://unitsofmeasure.org"),
        R4_Quantity(value=500, code="mg", system="http://unitsofmeasure.org"),
        Quantity(value=2.5, unit="g"),
    ),
    (
        R4_Age(value=4, code="a", system="http://unitsofmeasure.org"),
        R4_Age(value=2, code="a", system="http://unitsofmeasure.org"),
        Quantity(value=6, unit="a"),
    ),
    # FHIR primitive class instances
    (FHIRInteger(value=2), FHIRInteger(value=2), 4),
    (FHIRString(value="AB"), FHIRString(value="C"), "ABC"),
    (FHIRDecimal(value=2.2), FHIRDecimal(value=2.2), 4.4),
)


@pytest.mark.parametrize("left, right, expected", addition_cases)
def test_addition_returns_correct_value(left, right, expected):
    resource = namedtuple("Resource", ["left", "right"])(left=left, right=right)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Addition(
        Element("left"),
        Element("right"),
    ).evaluate(FHIRPathCollection(collection), env)
    assert result == [expected]


def test_addition__empty_left_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Addition(EmptyCollection(), Literal(2)).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_addition__empty_right_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Addition(Literal(2), EmptyCollection()).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_addition__incompatible_units_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Addition(Literal(Quantity(1, "h")), Literal(Quantity(1, "m"))).evaluate(
        collection, env
    )
    assert result == FHIRPathCollection()


@pytest.mark.parametrize("operator", [Addition, Subtraction, Multiplication, Division])
@pytest.mark.parametrize(
    "left",
    [
        PythonDecimal("1E+999999999"),
        PythonDecimal("1E-999999999"),
        FHIRDecimal(value="1e999999999"),
    ],
)
def test_arithmetic__out_of_range_decimal_returns_empty_collection(operator, left):
    result = operator(Literal(left), Literal(2)).evaluate(FHIRPathCollection(), env)
    assert result == FHIRPathCollection()


@pytest.mark.parametrize("operator", [Addition, Subtraction, Multiplication, Division])
def test_arithmetic__infinite_quantity_amount_returns_empty_collection(operator):
    result = operator(
        Literal(Quantity(float("inf"), "kg")), Literal(Quantity(2, "kg"))
    ).evaluate(FHIRPathCollection(), env)
    assert result == FHIRPathCollection()


def test_addition_string_representation():
    expression = Addition(Element("left"), Element("right"))
    assert str(expression) == "left + right"


@pytest.mark.parametrize(
    "value, quantity, expected",
    [
        (Date("@2020-02-29"), Quantity(1, "year"), Date("@2021-02-28")),
        (Date("@2020-01-31"), Quantity(1, "month"), Date("@2020-02-29")),
        (Date("@2020-12-31"), Quantity(1, "wk"), Date("@2021-01-07")),
        (Date("@2020-01-01"), Quantity(1, "days"), Date("@2020-01-02")),
        (
            Date("@2020-01-01"),
            R4_Quantity(
                value=1, unit="day", code="d", system="http://unitsofmeasure.org"
            ),
            Date("@2020-01-02"),
        ),
        (Date("@2020"), Quantity(-1, "month"), Date("@2020")),
        (
            DateTime("@2020-01-31T23:30:00Z"),
            Quantity(1, "month"),
            DateTime("@2020-02-29T23:30:00Z"),
        ),
        (
            DateTime("@2020-12-31T23:30:00Z"),
            Quantity(1, "hour"),
            DateTime("@2021-01-01T00:30:00Z"),
        ),
        (
            DateTime("@2020-01-01T"),
            Quantity(24, "hour"),
            DateTime("@2020-01-02T"),
        ),
        (
            DateTime("@2020-01-01T12:00Z"),
            Quantity(1, "min"),
            DateTime("@2020-01-01T12:01Z"),
        ),
        (
            DateTime("@2020-01-01T12:00:00Z"),
            Quantity(1, "s"),
            DateTime("@2020-01-01T12:00:01Z"),
        ),
        (
            DateTime("@2020-01-01T00:00:00Z"),
            Quantity(1500, "ms"),
            DateTime("@2020-01-01T00:00:01.5Z"),
        ),
        (Time("@T23:30:00"), Quantity(1, "hour"), Time("@T00:30:00")),
        (Time("@T12"), Quantity(-30, "minute"), Time("@T12")),
    ],
)
def test_date_time_addition(value, quantity, expected):
    result = Addition(Literal(value), Literal(quantity)).evaluate(
        FHIRPathCollection(), env
    )
    assert result == [expected]


@pytest.mark.parametrize(
    "value, quantity, expected",
    [
        (Date("@2014"), Quantity(24, "months"), Date("@2012")),
        (
            Date("@2019-03-01"),
            Quantity(24, "months"),
            Date("@2017-03-01"),
        ),
        (Date("@2014"), Quantity(1, "month"), Date("@2014")),
        (Date("@2026-02"), Quantity(1, "day"), Date("@2026-02")),
        (Date("@2021-02-28"), Quantity(1, "year"), Date("@2020-02-28")),
        (Date("@2021-03-31"), Quantity(1, "month"), Date("@2021-02-28")),
        (Date("@2021-01-01"), Quantity(1, "wk"), Date("@2020-12-25")),
        (Date("@2021-01-02"), Quantity(1, "d"), Date("@2021-01-01")),
        (
            DateTime("@2020-02-29T23:30:00Z"),
            Quantity(1, "month"),
            DateTime("@2020-01-29T23:30:00Z"),
        ),
        (
            DateTime("@2021-01-01T00:30:00Z"),
            Quantity(1, "hour"),
            DateTime("@2020-12-31T23:30:00Z"),
        ),
        (
            DateTime("@2020-01-02T"),
            Quantity(24, "hours"),
            DateTime("@2020-01-01T"),
        ),
        (
            DateTime("@2020-01-01T12:01Z"),
            Quantity(1, "min"),
            DateTime("@2020-01-01T12:00Z"),
        ),
        (
            DateTime("@2020-01-01T12:00:01Z"),
            Quantity(1, "s"),
            DateTime("@2020-01-01T12:00:00Z"),
        ),
        (
            DateTime("@2020-01-01T00:00:01.5Z"),
            Quantity(1500, "ms"),
            DateTime("@2020-01-01T00:00:00Z"),
        ),
        (Time("@T00:30:00"), Quantity(1, "hour"), Time("@T23:30:00")),
        (Time("@T01:00:00"), Quantity(2, "hours"), Time("@T23:00:00")),
        (
            Time("@T12:00:00"),
            Quantity(1500, "ms"),
            Time("@T11:59:58.5"),
        ),
    ],
)
def test_date_time_subtraction(value, quantity, expected):
    result = Subtraction(Literal(value), Literal(quantity)).evaluate(
        FHIRPathCollection(), env
    )
    assert result == [expected]


def test_date_time_arithmetic_warns_when_fraction_is_ignored():
    with pytest.warns(FHIRPathWarning, match="fractional portion"):
        assert Date("@2020-01-01") + Quantity(1.5, "day") == Date("@2020-01-02")


@pytest.mark.parametrize(
    "value, quantity, expected",
    [
        (
            DateTime("@1973-12-25T00:00:00.000+10:00"),
            Quantity(PythonDecimal("0.1"), "s"),
            DateTime("@1973-12-25T00:00:00.100+10:00"),
        ),
        (
            DateTime("@1973-12-25T00:00:00.000+10:00"),
            Quantity(PythonDecimal("1.5"), "ms"),
            DateTime("@1973-12-25T00:00:00.0015+10:00"),
        ),
        (Time("@T10:00:00"), Quantity(PythonDecimal("0.5"), "s"), Time("@T10:00:00.5")),
    ],
)
def test_date_time_arithmetic__decimal_seconds_are_added(value, quantity, expected):
    result = Addition(Literal(value), Literal(quantity)).evaluate(
        FHIRPathCollection(), env
    )
    assert result == [expected]


@pytest.mark.parametrize("operator", [Addition, Subtraction])
@pytest.mark.parametrize(
    "value, quantity",
    [
        (Date("@2020-01-01"), Quantity(float("inf"), "d")),
        (Date("@2020-01-01"), Quantity(100000, "years")),
        (DateTime("@2020-01-01T00:00:00"), Quantity(10**12, "seconds")),
    ],
)
def test_date_time_arithmetic__beyond_date_range_returns_empty_collection(
    operator, value, quantity
):
    result = operator(Literal(value), Literal(quantity)).evaluate(
        FHIRPathCollection(), env
    )
    assert result == FHIRPathCollection()


@pytest.mark.parametrize(
    "value, quantity",
    [
        (Date("@2020-01-01"), Quantity(1, "hour")),
        (Time("@T12:00"), Quantity(1, "day")),
        (DateTime("@2020-01-01T"), Quantity(1, "a")),
        (DateTime("@2020-01-01T"), Quantity(1, "mo")),
    ],
)
def test_date_time_arithmetic_rejects_unsupported_units(value, quantity):
    with pytest.raises(FHIRPathIncompatibleUnitsError):
        _ = value + quantity


# -------------
# Subtraction
# -------------

subtraction_cases = (
    (5, 2, 3),
    (3.2, 2.2, 1),
    (1.8, 1.2, 0.6),
    (Quantity(5, "mg"), Quantity(2, "mg"), Quantity(3, "mg")),
    (
        R4_Quantity(value=2, code="g", system="http://unitsofmeasure.org"),
        R4_Quantity(value=500, code="mg", system="http://unitsofmeasure.org"),
        Quantity(value=1.5, unit="g"),
    ),
    (
        R4_Age(value=4, code="a", system="http://unitsofmeasure.org"),
        R4_Age(value=2, code="a", system="http://unitsofmeasure.org"),
        Quantity(value=2, unit="a"),
    ),
    # FHIR primitive class instances
    (FHIRInteger(value=5), FHIRInteger(value=2), 3),
    (FHIRDecimal(value=3.2), FHIRDecimal(value=2.2), 1.0),
)


@pytest.mark.parametrize("left, right, expected", subtraction_cases)
def test_subtraction__returns_correct_value(left, right, expected):
    collection = FHIRPathCollection()
    result = Subtraction(Literal(left), Literal(right)).evaluate(collection, env)
    assert result == [expected]


def test_subtraction__empty_left_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Subtraction(EmptyCollection(), Literal(2)).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_subtraction__empty_right_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Subtraction(Literal(2), EmptyCollection()).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_subtraction__string_representation():
    expression = Subtraction(Element("left"), Element("right"))
    assert str(expression) == "left - right"


# -------------
# Multiplication
# -------------

multiplication_cases = (
    (2, 2, 4),
    (2.2, 2, 4.4),
    (1.8, 2, 3.6),
    (Quantity(2, "mg"), Quantity(2, "mg"), Quantity(4, "mg*mg")),
    (Quantity(2, "mg"), Quantity(2, "L"), Quantity(4, "mg*L")),
    (
        R4_Quantity(value=2, code="g", system="http://unitsofmeasure.org"),
        R4_Quantity(value=500, code="mg", system="http://unitsofmeasure.org"),
        Quantity(value=1000, unit="g*mg"),
    ),
    (
        R4_Age(value=4, code="a", system="http://unitsofmeasure.org"),
        R4_Age(value=2, code="a", system="http://unitsofmeasure.org"),
        Quantity(value=8, unit="a*a"),
    ),
    # FHIR primitive class instances
    (FHIRInteger(value=2), FHIRInteger(value=2), 4),
    (FHIRDecimal(value=2.2), FHIRDecimal(value=2.0), 4.4),
)


@pytest.mark.parametrize("left, right, expected", multiplication_cases)
def test_multiplication__returns_correct_value(left, right, expected):
    collection = FHIRPathCollection()
    result = Multiplication(Literal(left), Literal(right)).evaluate(collection, env)
    assert result == [expected]


def test_multiplication__empty_left_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Multiplication(EmptyCollection(), Literal(2)).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_multiplication__empty_right_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Multiplication(Literal(2), EmptyCollection()).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_subtraction__incompatible_units_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Subtraction(Literal(Quantity(1, "h")), Literal(Quantity(1, "m"))).evaluate(
        collection, env
    )
    assert result == FHIRPathCollection()


def test_subtraction__strings_raise_type_error():
    with pytest.raises(FHIRPathTypeError):
        Subtraction(Literal("a"), Literal("b")).evaluate(FHIRPathCollection(), env)


@pytest.mark.parametrize("operator", [Addition, Subtraction])
@pytest.mark.parametrize(
    "left, right",
    [
        (Date("@1974-12-25"), 7),
        (DateTime("@1974-12-25T10:00"), PythonDecimal("7.5")),
        (Time("@T10:00"), 7),
        (7, Date("@1974-12-25")),
        (Date("@1974-12-25"), Date("@1974-12-25")),
    ],
)
def test_additive_operator_evaluate__date_time_without_quantity_raises_type_error(
    operator, left, right
):
    with pytest.raises(FHIRPathTypeError):
        operator(Literal(left), Literal(right)).evaluate(FHIRPathCollection(), env)


@pytest.mark.parametrize(
    "left, right",
    [("a", 1), (1, "a"), ("a", Date("@1974-12-25")), (Date("@1974-12-25"), "a")],
)
def test_addition_evaluate__string_and_non_string_raise_type_error(left, right):
    with pytest.raises(FHIRPathTypeError):
        Addition(Literal(left), Literal(right)).evaluate(FHIRPathCollection(), env)


@pytest.mark.parametrize("operator", [Addition, Subtraction])
@pytest.mark.parametrize(
    "value", [Date("@1974-12-25"), DateTime("@1974-12-25T10:00"), Time("@T10:00")]
)
def test_date_time_arithmetic__quantity_without_time_unit_raises(operator, value):
    with pytest.raises(FHIRPathIncompatibleUnitsError):
        operator(Literal(value), Literal(Quantity(1, "cm"))).evaluate(
            FHIRPathCollection(), env
        )


def test_multiplication__string_representation():
    expression = Multiplication(Element("left"), Element("right"))
    assert str(expression) == "left * right"


# -------------
# Division
# -------------

division_cases = (
    (4, 2, 2),
    (5.5, 2, 2.75),
    (3.6, 2, 1.8),
    (Quantity(4, "mg"), Quantity(2, "mg"), Quantity(2, "")),
    (Quantity(4, "mg"), Quantity(2, "L"), Quantity(2, "mg/L")),
    (
        R4_Quantity(value=8, code="g", system="http://unitsofmeasure.org"),
        R4_Quantity(value=2, code="g", system="http://unitsofmeasure.org"),
        Quantity(value=4, unit=""),
    ),
    (
        R4_Age(value=4, code="a", system="http://unitsofmeasure.org"),
        R4_Age(value=2, code="a", system="http://unitsofmeasure.org"),
        Quantity(value=2, unit=""),
    ),
    # FHIR primitive class instances
    (FHIRInteger(value=4), FHIRInteger(value=2), 2),
    (FHIRDecimal(value=5.5), FHIRDecimal(value=2.0), 2.75),
)


@pytest.mark.parametrize("left, right, expected", division_cases)
def test_division__returns_correct_value(left, right, expected):
    collection = FHIRPathCollection()
    result = Division(Literal(left), Literal(right)).evaluate(collection, env)
    assert result == [expected]


@pytest.mark.parametrize(
    "right",
    [
        0,
        FHIRInteger(value=0),
        FHIRDecimal(value=0),
        Quantity(value=0, unit=""),
    ],
)
def test_division__division_by_zero_returns_empty_collection(right):
    collection = FHIRPathCollection()
    result = Division(Literal(5), Literal(right)).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_division__empty_left_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Division(EmptyCollection(), Literal(2)).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_division__empty_right_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Division(Literal(2), EmptyCollection()).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_division__string_representation():
    expression = Division(Element("left"), Element("right"))
    assert str(expression) == "left / right"


# -------------
# Div
# -------------

div_cases = (
    (5, 2, 2),
    (5.5, 0.7, 7),
    (FHIRInteger(value=5), 2, 2),
    (FHIRDecimal(value=5.5), 0.7, 7),
    (FHIRInteger(value=-5), 2, -2),
    (FHIRDecimal(value=-5.5), 0.7, -7),
)


@pytest.mark.parametrize("left, right, expected", div_cases)
def test_div__returns_correct_value(left, right, expected):
    collection = FHIRPathCollection()
    result = Div(Literal(left), Literal(right)).evaluate(collection, env)
    assert result == [expected]


@pytest.mark.parametrize(
    "right",
    [
        0,
        FHIRInteger(value=0),
        FHIRDecimal(value=0),
        Quantity(value=0, unit=""),
    ],
)
def test_div__division_by_zero_returns_empty_collection(right):
    collection = FHIRPathCollection()
    result = Div(Literal(5), Literal(right)).evaluate(collection, env)
    assert result == FHIRPathCollection()


@pytest.mark.parametrize(
    "left", [PythonDecimal("1E+999999999"), FHIRDecimal(value="1e999999999")]
)
def test_div__out_of_range_decimal_returns_empty_collection(left):
    result = Div(Literal(left), Literal(2)).evaluate(FHIRPathCollection(), env)
    assert result == FHIRPathCollection()


def test_div__fhir_decimal_with_native_float_returns_correct_value():
    left = FHIRDecimal(value=PythonDecimal("-5.5"))
    result = Div(Literal(left), Literal(0.7)).evaluate(FHIRPathCollection(), env)
    assert result == [-7]


def test_div__empty_left_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Div(EmptyCollection(), Literal(2)).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_div__empty_right_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Div(Literal(2), EmptyCollection()).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_div__string_representation():
    expression = Div(Element("left"), Element("right"))
    assert str(expression) == "left div right"


# -------------
# Mod
# -------------

mod_cases = (
    (5, 2, 1),
    (5.5, 0.7, 0.6),
    (FHIRInteger(value=5), FHIRInteger(value=2), 1),
    (FHIRDecimal(value=5.5), FHIRDecimal(value=0.7), 0.6),
)


@pytest.mark.parametrize("left, right, expected", mod_cases)
def test_mod__returns_correct_value(left, right, expected):
    collection = FHIRPathCollection()
    result = Mod(Literal(left), Literal(right)).evaluate(collection, env)
    assert result == [expected]


@pytest.mark.parametrize(
    "right",
    [
        0,
        FHIRInteger(value=0),
        FHIRDecimal(value=0),
        Quantity(value=0, unit=""),
    ],
)
def test_mod__division_by_zero_returns_empty_collection(right):
    collection = FHIRPathCollection()
    result = Mod(Literal(5), Literal(right)).evaluate(collection, env)
    assert result == FHIRPathCollection()


@pytest.mark.parametrize(
    "left", [PythonDecimal("1E+999999999"), FHIRDecimal(value="1e999999999")]
)
def test_mod__out_of_range_decimal_returns_empty_collection(left):
    result = Mod(Literal(left), Literal(2)).evaluate(FHIRPathCollection(), env)
    assert result == FHIRPathCollection()


def test_mod__fhir_decimals_are_exact():
    left, right = FHIRDecimal(value="5.5"), FHIRDecimal(value="0.7")
    result = Mod(Literal(left), Literal(right)).evaluate(FHIRPathCollection(), env)
    assert result == [System.Decimal("0.6")]


def test_mod__empty_left_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Mod(EmptyCollection(), Literal(2)).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_mod__empty_right_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Mod(Literal(2), EmptyCollection()).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_mod__string_representation():
    expression = Mod(Element("left"), Element("right"))
    assert str(expression) == "left mod right"


# -------------
# Abs
# -------------

abs_cases = (
    (5, 5),
    (5.5, 5.5),
    (Quantity(5, "mg"), Quantity(5, "mg")),
    (Quantity(5.5, "mg"), Quantity(5.5, "mg")),
    (FHIRInteger(value=5), 5),
    (FHIRDecimal(value=5.5), 5.5),
    (-5, 5),
    (-5.5, 5.5),
    (Quantity(-5, "mg"), Quantity(5, "mg")),
    (Quantity(-5.5, "mg"), Quantity(5.5, "mg")),
    (FHIRInteger(value=-5), 5),
    (FHIRDecimal(value=-5.5), 5.5),
)


@pytest.mark.parametrize("value, expected", abs_cases)
def test_abs_returns_correct_value(value, expected):
    resource = namedtuple("Resource", ["value"])(value=value)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Invocation(Element("value"), Abs()).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result[0] == expected


def test_abs__empty_input_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Abs().evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_abs_string_representation():
    expression = Invocation(Element("value"), Abs())
    assert str(expression) == "value.abs()"


# -------------
# Ceiling
# -------------

ceiling_cases = (
    (5, 5),
    (5.5, 6),
    (Quantity(5, "mg"), Quantity(5, "mg")),
    (Quantity(5.5, "mg"), Quantity(6, "mg")),
    (FHIRInteger(value=5), 5),
    (FHIRDecimal(value=5.5), 6),
    (-5, -5),
    (-5.5, -5),
    (Quantity(-5, "mg"), Quantity(-5, "mg")),
    (Quantity(-5.5, "mg"), Quantity(-5, "mg")),
    (FHIRInteger(value=-5), -5),
    (FHIRDecimal(value=-5.5), -5),
)


@pytest.mark.parametrize("value, expected", ceiling_cases)
def test_ceiling_returns_correct_value(value, expected):
    resource = namedtuple("Resource", ["value"])(value=value)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Invocation(Element("value"), Ceiling()).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result[0] == expected


def test_ceiling__empty_input_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Ceiling().evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_ceiling_string_representation():
    expression = Invocation(Element("value"), Ceiling())
    assert str(expression) == "value.ceiling()"


# -------------
# Exp
# -------------

exp_cases = (
    (5, 148.41316),
    (5.5, 244.69193),
    (FHIRInteger(value=5), 148.41316),
    (FHIRDecimal(value=5.5), 244.69193),
    (Quantity(5, "mg"), Quantity(148.41316, "mg")),
    (Quantity(5.5, "mg"), Quantity(244.69193, "mg")),
    (-5, 0.00673795),
    (-5.5, 0.00408677),
    (FHIRInteger(value=-5), 0.00673795),
    (FHIRDecimal(value=-5.5), 0.00408677),
    (Quantity(-5, "mg"), Quantity(0.00673795, "mg")),
    (Quantity(-5.5, "mg"), Quantity(0.00408677, "mg")),
)


@pytest.mark.parametrize("value, expected", exp_cases)
def test_exp_returns_correct_value(value, expected):
    resource = namedtuple("Resource", ["value"])(value=value)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Invocation(Element("value"), Exp()).evaluate(
        FHIRPathCollection(collection), env
    )
    if isinstance(expected, Quantity):
        assert result[0].value == pytest.approx(expected.value, rel=1e-5)
        assert result[0].unit == expected.unit
    else:
        assert result[0] == pytest.approx(expected, rel=1e-5)


def test_exp__empty_input_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Exp().evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_exp_string_representation():
    expression = Invocation(Element("value"), Exp())
    assert str(expression) == "value.exp()"


# -------------
# Floor
# -------------

floor_cases = (
    (5, 5),
    (5.5, 5),
    (FHIRInteger(value=5), 5),
    (FHIRDecimal(value=5.5), 5),
    (Quantity(5, "mg"), Quantity(5, "mg")),
    (Quantity(5.5, "mg"), Quantity(5, "mg")),
    (-5, -5),
    (-5.5, -6),
    (FHIRInteger(value=-5), -5),
    (FHIRDecimal(value=-5.5), -6),
    (Quantity(-5, "mg"), Quantity(-5, "mg")),
    (Quantity(-5.5, "mg"), Quantity(-6, "mg")),
)


@pytest.mark.parametrize("value, expected", floor_cases)
def test_floor_returns_correct_value(value, expected):
    resource = namedtuple("Resource", ["value"])(value=value)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Invocation(Element("value"), Floor()).evaluate(
        FHIRPathCollection(collection), env
    )
    if isinstance(expected, Quantity):
        assert result[0].value == pytest.approx(expected.value, rel=1e-5)
        assert result[0].unit == expected.unit
    else:
        assert result[0] == pytest.approx(expected, rel=1e-5)


def test_floor__empty_input_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Floor().evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_floor_string_representation():
    expression = Invocation(Element("value"), Floor())
    assert str(expression) == "value.floor()"


# -------------
# Ln
# -------------

ln_cases = (
    (5, 1.60943791),
    (5.5, 1.70474809),
    (Quantity(5, "mg"), Quantity(1.60943791, "mg")),
    (Quantity(5.5, "mg"), Quantity(1.70474809, "mg")),
    (FHIRInteger(value=5), 1.60943791),
    (FHIRDecimal(value=5.5), 1.70474809),
)


@pytest.mark.parametrize("value, expected", ln_cases)
def test_ln__returns_correct_value(value, expected):
    resource = namedtuple("Resource", ["value"])(value=value)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Invocation(Element("value"), Ln()).evaluate(
        FHIRPathCollection(collection), env
    )
    if isinstance(expected, Quantity):
        assert result[0].value == pytest.approx(expected.value, rel=1e-5)
        assert result[0].unit == expected.unit
    else:
        assert result[0] == pytest.approx(expected, rel=1e-5)


def test_ln__empty_input_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Ln().evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_ln__string_representation():
    expression = Invocation(Element("value"), Ln())
    assert str(expression) == "value.ln()"


# -------------
# Log
# -------------

log_cases = (
    (5, 0.698970004),
    (5.5, 0.740362689),
    (Quantity(5, "mg"), Quantity(0.698970004, "mg")),
    (Quantity(5.5, "mg"), Quantity(0.740362689, "mg")),
    (FHIRInteger(value=5), 0.698970004),
    (FHIRDecimal(value=5.5), 0.740362689),
)


@pytest.mark.parametrize("value, expected", log_cases)
def test_log__returns_correct_value(value, expected):
    collection = FHIRPathCollection([FHIRPathCollectionItem(value)])
    result = Log(10).evaluate(collection, env)
    if isinstance(expected, Quantity):
        assert result[0].value == pytest.approx(expected.value, rel=1e-5)
        assert result[0].unit == expected.unit
    else:
        assert result[0] == pytest.approx(expected, rel=1e-5)


def test_log__empty_input_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Log(10.00).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_log__empty_base_returns_empty_collection():
    collection = FHIRPathCollection([FHIRPathCollectionItem(100)])
    result = Log(EmptyCollection()).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_log__decimal_base_value():
    collection = FHIRPathCollection([FHIRPathCollectionItem(100)])
    result = Log(10.00).evaluate(collection, env)
    assert result[0] == pytest.approx(2, rel=1e-5)


def test_log__string_representation():
    expression = Invocation(Element("value"), Log(10))
    assert str(expression) == "value.log(10)"


def test_log__does_not_define_this():
    value = 2.1654
    resource = namedtuple("Resource", ["value"])(value=value)
    collection = [FHIRPathCollectionItem(value=resource)]
    with patch(
        "fhircraft.fhir.path.engine.strings.Literal.evaluate",
        wraps=Literal(10).evaluate,
    ) as mock_evaluate:
        Invocation(Element("value"), Log(10)).evaluate(
            FHIRPathCollection(collection), env
        )
        mock_evaluate.assert_called()
        used_environment = mock_evaluate.call_args[0][1]
        assert isinstance(used_environment, FHIRPathEnvironment)
        assert "$this" not in used_environment


def test_log__returns_correct_value_with_fhirpath():
    resource = namedtuple("Resource", ["value"])(value=5)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Invocation(Element("value"), Log(EnvironmentVariable("%base"))).evaluate(
        FHIRPathCollection(collection), FHIRPathEnvironment.from_environmental(base=10)
    )
    assert result[0] == pytest.approx(0.698970004, rel=1e-5)


# -------------
# Power
# -------------

power_cases = (
    (5, 25),
    (5.5, 30.25),
    (Quantity(5, "mg"), Quantity(25, "mg")),
    (Quantity(5.5, "mg"), Quantity(30.25, "mg")),
    (FHIRInteger(value=5), 25),
    (FHIRDecimal(value=5.5), 30.25),
    (-5, 25),
    (-5.5, 30.25),
    (Quantity(-5, "mg"), Quantity(25, "mg")),
    (Quantity(-5.5, "mg"), Quantity(30.25, "mg")),
)


@pytest.mark.parametrize("value, expected", power_cases)
def test_power_returns_correct_value(value, expected):
    resource = namedtuple("Resource", ["value"])(value=value)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Invocation(Element("value"), Power(2)).evaluate(
        FHIRPathCollection(collection), env
    )
    if isinstance(expected, Quantity):
        assert result[0].value == pytest.approx(expected.value, rel=1e-5)
        assert result[0].unit == expected.unit
    else:
        assert result[0] == pytest.approx(expected, rel=1e-5)


def test_power___empty_input_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Power(2).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_power___empty_parameters_returns_empty_collection():
    collection = FHIRPathCollection([4])
    result = Power(EmptyCollection()).evaluate(collection, env)
    assert result == FHIRPathCollection()


@pytest.mark.parametrize(
    "value, exponent",
    [(-1, PythonDecimal("0.5")), (PythonDecimal("-1.0"), PythonDecimal("0.5")), (0, -1)],
)
def test_power__unrepresentable_result_returns_empty_collection(value, exponent):
    result = Power(exponent).evaluate(FHIRPathCollection([value]), env)
    assert result == FHIRPathCollection()


def test_power_string_representation():
    expression = Invocation(Element("value"), Power(2))
    assert str(expression) == "value.power(2)"


def test_power_does_not_define_this():
    value = 2.3152
    resource = namedtuple("Resource", ["value"])(value=value)
    collection = [FHIRPathCollectionItem(value=resource)]
    with patch(
        "fhircraft.fhir.path.engine.strings.Literal.evaluate",
        wraps=Literal(10).evaluate,
    ) as mock_evaluate:
        Invocation(Element("value"), Power(10)).evaluate(
            FHIRPathCollection(collection), env
        )
        mock_evaluate.assert_called()
        used_environment = mock_evaluate.call_args[0][1]
        assert isinstance(used_environment, FHIRPathEnvironment)
        assert "$this" not in used_environment


def test_power_returns_correct_value_with_fhirpath():
    resource = namedtuple("Resource", ["value"])(value=5)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Invocation(
        Element("value"), Power(EnvironmentVariable("%exponent"))
    ).evaluate(
        FHIRPathCollection(collection),
        FHIRPathEnvironment.from_environmental(exponent=2),
    )
    assert result[0] == pytest.approx(25, rel=1e-5)


# -------------
# Round
# -------------

round_cases = (
    (5, 5.0),
    (5.05, 5.0),
    (5.15, 5.2),
    (FHIRInteger(value=5), 5.0),
    (FHIRDecimal(value=5.05), 5.0),
    (FHIRDecimal(value=5.15), 5.2),
    (Quantity(5, "mg"), Quantity(5.0, "mg")),
    (Quantity(5.05, "mg"), Quantity(5.0, "mg")),
    (Quantity(5.15, "mg"), Quantity(5.2, "mg")),
    (-5, -5.0),
    (-5.05, -5.0),
    (-5.15, -5.2),
    (FHIRInteger(value=-5), -5.0),
    (FHIRDecimal(value=-5.05), -5.0),
    (FHIRDecimal(value=-5.15), -5.2),
    (Quantity(-5, "mg"), Quantity(-5.0, "mg")),
    (Quantity(-5.05, "mg"), Quantity(-5.0, "mg")),
    (Quantity(-5.15, "mg"), Quantity(-5.2, "mg")),
)


@pytest.mark.parametrize("value, expected", round_cases)
def test_round__returns_correct_value(value, expected):
    resource = namedtuple("Resource", ["value"])(value=value)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Invocation(Element("value"), Round(1)).evaluate(
        FHIRPathCollection(collection), env
    )
    if isinstance(expected, Quantity):
        assert result[0].value == pytest.approx(expected.value, rel=1e-5)
        assert result[0].unit == expected.unit
    else:
        assert result[0] == pytest.approx(expected, rel=1e-5)


def test_round__without_arguments_defaults_to_one():
    collection = FHIRPathCollection([FHIRPathCollectionItem(value=1)])
    result = Round().evaluate(collection, env)
    assert result[0] == 1


def test_round__returns_empty_collection_when_input_is_empty():
    collection = FHIRPathCollection([])
    result = Round().evaluate(collection, env)
    assert result == FHIRPathCollection([])


def test_round__string_representation():
    expression = Invocation(Element("value"), Round(1))
    assert str(expression) == "value.round(1)"


def test_round__does_not_define_this():
    value = 2.2565
    resource = namedtuple("Resource", ["value"])(value=value)
    collection = [FHIRPathCollectionItem(value=resource)]
    with patch(
        "fhircraft.fhir.path.engine.strings.Literal.evaluate",
        wraps=Literal(10).evaluate,
    ) as mock_evaluate:
        Invocation(Element("value"), Round(10)).evaluate(
            FHIRPathCollection(collection), env
        )
        mock_evaluate.assert_called()
        used_environment = mock_evaluate.call_args[0][1]
        assert isinstance(used_environment, FHIRPathEnvironment)
        assert "$this" not in used_environment


def test_round__fhir_decimal_returns_fhirpath_decimal():
    resource = namedtuple("Resource", ["value"])(value=FHIRDecimal(value="5.15"))
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Invocation(Element("value"), Round(1)).evaluate(
        FHIRPathCollection(collection), env
    )
    assert isinstance(result[0], System.Decimal)
    assert result == [System.Decimal("5.2")]


def test_round__out_of_range_decimal_returns_empty_collection():
    resource = namedtuple("Resource", ["value"])(value=FHIRDecimal(value="1e999999999"))
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Invocation(Element("value"), Round(1)).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == FHIRPathCollection()


@pytest.mark.parametrize("precision", [-1, 29, 2000000000])
def test_round__precision_outside_decimal_precision_returns_empty_collection(precision):
    collection = FHIRPathCollection([FHIRPathCollectionItem(value=System.Decimal("1.5"))])
    result = Round(precision).evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_round__rounds_to_the_greatest_decimal_precision():
    value = System.Decimal("123456789.5")
    collection = FHIRPathCollection([FHIRPathCollectionItem(value=value)])
    result = Round(28).evaluate(collection, env)
    assert str(result[0]) == "123456789." + "5" + "0" * 27


def test_round__returns_correct_value_with_fhirpath():
    resource = namedtuple("Resource", ["value"])(value=5.559)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Invocation(
        Element("value"), Round(EnvironmentVariable("%precision"))
    ).evaluate(
        FHIRPathCollection(collection),
        FHIRPathEnvironment.from_environmental(precision=2),
    )
    assert result[0] == pytest.approx(5.56, rel=1e-5)


# -------------
# Sqrt
# -------------

sqrt_cases = (
    (5, 2.236067977),
    (5.5, 2.345207879),
    (FHIRInteger(value=5), 2.236067977),
    (FHIRDecimal(value=5.5), 2.345207879),
    (Quantity(5, "mg"), Quantity(2.236067977, "mg")),
    (Quantity(5.5, "mg"), Quantity(2.345207879, "mg")),
)


@pytest.mark.parametrize("value, expected", sqrt_cases)
def test_sqrt__returns_correct_value(value, expected):
    resource = namedtuple("Resource", ["value"])(value=value)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Invocation(Element("value"), Sqrt()).evaluate(
        FHIRPathCollection(collection), env
    )
    if isinstance(expected, Quantity):
        assert result[0].value == pytest.approx(expected.value, rel=1e-5)
        assert result[0].unit == expected.unit
    else:
        assert result[0] == pytest.approx(expected, rel=1e-5)


def test_sqrt__negative_value_returns_empty_collection():
    collection = FHIRPathCollection([-1])
    result = Sqrt().evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_sqrt__empty_input_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Sqrt().evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_sqrt__string_representation():
    expression = Invocation(Element("value"), Sqrt())
    assert str(expression) == "value.sqrt()"


# -------------
# Truncate
# -------------

truncate_cases = (
    (5, 5),
    (5.05, 5),
    (FHIRInteger(value=5), 5),
    (FHIRDecimal(value=5.05), 5),
    (Quantity(5, "mg"), Quantity(5, "mg")),
    (Quantity(5.05, "mg"), Quantity(5, "mg")),
    (-5, -5),
    (-5.05, -5),
    (FHIRInteger(value=-5), -5),
    (FHIRDecimal(value=-5.05), -5),
    (Quantity(-5, "mg"), Quantity(-5, "mg")),
    (Quantity(-5.05, "mg"), Quantity(-5, "mg")),
)


@pytest.mark.parametrize("value, expected", truncate_cases)
def test_truncate_returns_correct_value(value, expected):
    resource = namedtuple("Resource", ["value"])(value=value)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Invocation(Element("value"), Truncate()).evaluate(
        FHIRPathCollection(collection), env
    )
    if isinstance(expected, Quantity):
        assert result[0].value == pytest.approx(expected.value, rel=1e-5)
        assert result[0].unit == expected.unit
    else:
        assert result[0] == pytest.approx(expected, rel=1e-5)


def test_truncate__empty_input_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Truncate().evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_truncate_string_representation():
    expression = Invocation(Element("value"), Truncate())
    assert str(expression) == "value.truncate()"



@pytest.fixture
def empty_collection():
    return FHIRPathCollection()


def test_addition_evaluate__decimal_operands_have_no_float_artifacts(empty_collection):
    (result,) = Addition(
        Literal(System.Decimal("0.1")), Literal(System.Decimal("0.2"))
    ).evaluate(empty_collection, env)
    assert isinstance(result, PythonDecimal)
    assert str(result) == "0.3"


def test_division_evaluate__decimal_operands_return_decimal(empty_collection):
    (result,) = Division(Literal(System.Decimal("1.0")), Literal(4)).evaluate(
        empty_collection, env
    )
    assert isinstance(result, PythonDecimal)
    assert result == PythonDecimal("0.25")


def test_div_evaluate__decimal_operand_returns_integer(empty_collection):
    (result,) = Div(Literal(System.Decimal("7.5")), Literal(2)).evaluate(
        empty_collection, env
    )
    assert result == 3 and isinstance(result, int)


def test_multiplication_evaluate__decimal_overflow_is_rejected(empty_collection):
    with pytest.raises(FHIRPathRuntimeError):
        Multiplication(
            Literal(System.Decimal("9000000000000000000000000000")), Literal(10)
        ).evaluate(empty_collection, env)


# -------------
# Polarity
# -------------


@pytest.mark.parametrize(
    "operator,value,expected",
    [
        ("-", System.Integer(5), System.Integer(-5)),
        ("-", System.Long(5), System.Long(-5)),
        ("-", System.Decimal("1.50"), System.Decimal("-1.50")),
        ("-", Quantity(2, "mg"), Quantity(-2, "mg")),
        ("+", System.Integer(5), System.Integer(5)),
    ],
)
def test_polarity__applies_sign_and_keeps_type(operator, value, expected):
    result = Polarity(operator, Literal(value)).evaluate(FHIRPathCollection(), env)
    assert result == [expected]
    assert type(result[0]) is type(expected)


def test_polarity__returns_empty_for_empty_operand():
    assert Polarity("-", EmptyCollection()).evaluate(FHIRPathCollection(), env) == []


def test_polarity__raises_for_multiple_items():
    operand = EnvironmentVariable("%values")
    environment = FHIRPathEnvironment.from_environmental(values=[1, 2])
    with pytest.raises(FHIRPathRuntimeError):
        Polarity("-", operand).evaluate(FHIRPathCollection(), environment)


def test_polarity__raises_for_non_numeric_operand():
    with pytest.raises(FHIRPathTypeError):
        Polarity("-", Literal(System.String("a"))).evaluate(FHIRPathCollection(), env)


@pytest.mark.parametrize(
    "operand,expected",
    [(Element("a"), "-a"), (Addition(Literal(1), Literal(2)), "-(1 + 2)")],
)
def test_polarity__string_representation(operand, expected):
    assert str(Polarity("-", operand)) == expected
