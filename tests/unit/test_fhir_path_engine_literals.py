from datetime import timedelta, timezone, datetime, date, time
from inspect import isabstract
import operator
import subprocess
import sys
from decimal import Decimal as PythonDecimal

import pytest

from fhircraft.exceptions import FHIRPathIncompatibleUnitsError, FHIRPathRuntimeError
from fhircraft.fhir.path.engine.literals import *

from fhircraft.fhir.resources.datatypes.R4.complex.quantity import (
    Quantity as R4_Quantity,
)
from fhircraft.fhir.resources.datatypes.R4B.complex.quantity import (
    Quantity as R4B_Quantity,
)
from fhircraft.fhir.resources.datatypes.R5.complex.quantity import (
    Quantity as R5_Quantity,
)


@pytest.mark.parametrize(
    "literal, value",
    [
        (Boolean(True), True),
        (String("text"), "text"),
        (Integer(12), 12),
        (Long(12), 12),
        (Decimal("12.5"), __import__("decimal").Decimal("12.5")),
    ],
)
def test_fhirpath_scalar_literal__to_python(literal, value):
    assert isinstance(literal, FHIRPathLiteral)
    assert literal.to_python() == value
    assert type(literal.to_python()) is type(value)


def test_fhirpath_literal__abstract():
    assert isabstract(FHIRPathLiteral)


@pytest.mark.parametrize(
    "value, expected",
    [("", 0), ("FHIRPath", 8), ("café", 4)],
)
def test_fhirpath_string_length(value, expected):
    assert len(String(value)) == expected


def test_fhirpath_string_operations():
    value = String("FHIRPath")
    assert value + String(" test") == "FHIRPath test"
    assert value[0] == "F"
    assert value[4:] == "Path"
    assert "Path" in value
    assert value.lower() == "fhirpath"
    assert String("abc") < String("def")


@pytest.mark.parametrize("literal_type", [Integer, Long, Decimal])
def test_fhirpath_numeric_operations(literal_type):
    left = literal_type(6)
    right = literal_type(2)

    assert left + right == 8
    assert left - right == 4
    assert left * right == 12
    assert left / right == 3
    assert left // right == 3
    assert left % right == 0
    assert -left == -6
    assert left > right
    assert left == literal_type(6)
    assert bool(literal_type(0)) is False
    with pytest.raises(ZeroDivisionError):
        operator.truediv(left, literal_type(0))


@pytest.mark.parametrize("value", [True, False])
def test_fhirpath_boolean_equality_and_string(value):
    literal = Boolean(value)
    assert literal == Boolean(value)
    assert literal != Boolean(not value)
    assert literal == value
    assert value == literal
    assert literal != (not value)
    assert literal == int(value)
    assert hash(literal) == hash(value)
    assert {literal, value} == {value}
    assert bool(literal) is value
    assert str(literal) == ("true" if value else "false")


def test_fhirpath_false_boolean_is_falsy():
    assert not Boolean(False)


@pytest.mark.parametrize(
    "literal",
    [
        Boolean(True),
        Integer(1),
        Long(1),
        Decimal(1.0),
        Quantity(1, "m"),
        Date("@2024-01-01"),
        Time("@T12:15"),
        DateTime("@2024-01-01T12:15"),
    ],
)
def test_fhirpath_non_string_literal_has_no_length(literal):
    with pytest.raises(TypeError):
        len(literal)


@pytest.mark.parametrize(
    "literal, expected",
    [
        (Quantity(1, "m"), "1 'm'"),
        (Quantity(PythonDecimal("4.50"), "days"), "4.50 days"),
        (Quantity(2, ""), "2 '1'"),
        (Date("@2024"), "2024"),
        (Date("@2024-01-01"), "2024-01-01"),
        (Time("@T12"), "12"),
        (Time("@T12:15"), "12:15"),
        (Time("@T12:15:30.5"), "12:15:30.5"),
        (DateTime("@2024-01"), "2024-01"),
        (DateTime("@2024-01-01T12:15"), "2024-01-01T12:15"),
        (DateTime("@2024-01-01T12:15:00.000Z"), "2024-01-01T12:15:00.000Z"),
        (DateTime("@2024-01-01T12:15:00-03:30"), "2024-01-01T12:15:00-03:30"),
        (DateTime("@2015-02-04T10Z"), "2015-02-04T10Z"),
        (DateTime(value_datetime=datetime(2024, 1, 1, 12, 15, 1, 250000)), "2024-01-01T12:15:01.250"),
        (Decimal("0.00000001"), "0.00000001"),
    ],
)
def test_fhirpath_structured_literal_string_conversion(literal, expected):
    assert str(literal) == expected


@pytest.mark.parametrize(
    "literal, amount, added, subtracted",
    [
        (
            Date("@2024-01-01"),
            Quantity(1, "day"),
            Date("@2024-01-02"),
            Date("@2023-12-31"),
        ),
        (
            Time("@T12:15"),
            Quantity(1, "hour"),
            Time("@T13:15"),
            Time("@T11:15"),
        ),
        (
            DateTime("@2024-01-01T12:15"),
            Quantity(1, "hour"),
            DateTime("@2024-01-01T13:15"),
            DateTime("@2024-01-01T11:15"),
        ),
    ],
)
def test_fhirpath_temporal_literal_quantity_arithmetic(
    literal, amount, added, subtracted
):
    assert literal + amount == added
    assert literal - amount == subtracted


@pytest.mark.parametrize(
    "literal",
    [
        Quantity(value=1, unit="m"),
        Date("@2024-01-01"),
        Time("@T12:15"),
        DateTime("@2024-01-01T12:15"),
    ],
)
def test_fhirpath_structured_literal__inherits_base(literal):
    assert isinstance(literal, FHIRPathLiteral)
    assert literal.to_python() is literal


def test_fhirpath_quantity__init():
    value = Quantity(value=1, unit="m")
    assert isinstance(value, Quantity)
    assert isinstance(value, FHIRPathLiteral)
    assert value.to_python() is value


@pytest.mark.parametrize(
    "value",
    [
        Quantity(value=1, unit="m"),
        R4_Quantity(value=1, unit="m"),
        R4B_Quantity(value=1, unit="m"),
        R5_Quantity(value=1, unit="m"),
        1,
        1.0,
    ],
)
def test_fhirpath_quantity__parse_quantity(value):
    parsed_value = Quantity.parse_quantity(value)
    assert isinstance(parsed_value, Quantity)


@pytest.mark.parametrize(
    "left, right, expected",
    [
        (Quantity(value=1, unit="m"), Quantity(value=1, unit="m"), True),
        (Quantity(value=1, unit="m"), Quantity(value=1, unit="s"), False),
    ],
)
def test_fhirpath_quantity__is_compatible_with(left, right, expected):
    assert left.is_compatible_with(right) == expected


@pytest.mark.parametrize(
    "left, right, expected",
    [
        (Quantity(value=1, unit="m"), Quantity(value=1, unit="m"), True),
        (Quantity(value=1, unit="m"), Quantity(value=100, unit="cm"), True),
        (Quantity(value=1, unit="km"), Quantity(value=100000, unit="cm"), True),
        (
            Quantity(value=10, unit="{mutations}"),
            Quantity(value=1, unit="da{mutations}"),
            True,
        ),
        (Quantity(value=10, unit="mm[Hg]"), Quantity(value=10, unit="mm[Hg]"), True),
        (Quantity(value=10, unit="[arb'U]"), Quantity(value=10, unit="[arb'U]"), True),
    ],
)
def test_fhirpath_quantity__eq(left, right, expected):
    assert (left == right) == expected


@pytest.mark.parametrize(
    "left, right, expected",
    [
        (Quantity(value=2, unit="m"), Quantity(value=1, unit="m"), True),
        (Quantity(value=2, unit="m"), Quantity(value=100, unit="cm"), True),
        (Quantity(value=1, unit="km"), Quantity(value=1, unit="m"), True),
    ],
)
def test_fhirpath_quantity__gt(left, right, expected):
    assert (left > right) == expected


@pytest.mark.parametrize(
    "left, right, expected",
    [
        (Quantity(value=1, unit="m"), Quantity(value=2, unit="m"), True),
        (Quantity(value=1, unit="m"), Quantity(value=200, unit="cm"), True),
        (Quantity(value=1, unit="m"), Quantity(value=1, unit="km"), True),
    ],
)
def test_fhirpath_quantity__lt(left, right, expected):
    assert (left < right) == expected


@pytest.mark.parametrize(
    "left, right, expected",
    [
        (Quantity(value=2, unit="m"), Quantity(value=1, unit="m"), True),
        (Quantity(value=1, unit="km"), Quantity(value=1, unit="m"), True),
    ],
)
def test_fhirpath_quantity__ge(left, right, expected):
    assert (left >= right) == expected


@pytest.mark.parametrize(
    "left, right, expected",
    [
        (Quantity(value=1, unit="m"), Quantity(value=2, unit="m"), True),
        (Quantity(value=1, unit="m"), Quantity(value=200, unit="cm"), True),
        (Quantity(value=1, unit="m"), Quantity(value=1, unit="km"), True),
    ],
)
def test_fhirpath_quantity__le(left, right, expected):
    assert (left <= right) == expected


@pytest.mark.parametrize(
    "left, right, expected",
    [
        (
            Quantity(value=2, unit="m"),
            Quantity(value=2, unit="m"),
            Quantity(value=4, unit="m"),
        ),
        (
            Quantity(value=2, unit="m"),
            Quantity(value=2, unit="cm"),
            Quantity(value=2.02, unit="m"),
        ),
        (
            Quantity(value=1, unit="g"),
            Quantity(value=1, unit="kg"),
            Quantity(value=1001, unit="g"),
        ),
        (
            Quantity(value=1, unit="{mutations}"),
            Quantity(value=1, unit="k{mutations}"),
            Quantity(value=1001, unit="{mutations}"),
        ),
    ],
)
def test_fhirpath_quantity__add(left, right, expected):
    assert (left + right) == expected


@pytest.mark.parametrize(
    "left, right, expected",
    [
        (
            Quantity(value=2, unit="m"),
            Quantity(value=2, unit="m"),
            Quantity(value=0, unit="m"),
        ),
        (
            Quantity(value=2, unit="m"),
            Quantity(value=20, unit="cm"),
            Quantity(value=1.8, unit="m"),
        ),
        (
            Quantity(value=1, unit="kg"),
            Quantity(value=500, unit="g"),
            Quantity(value=0.5, unit="kg"),
        ),
        (
            Quantity(value=10, unit="k{mutations}"),
            Quantity(value=100, unit="da{mutations}"),
            Quantity(value=9, unit="k{mutations}"),
        ),
    ],
)
def test_fhirpath_quantity__sub(left, right, expected):
    assert (left - right) == expected


@pytest.mark.parametrize(
    "left, right, expected",
    [
        (
            Quantity(value=3, unit="m"),
            Quantity(value=2, unit="s"),
            Quantity(value=6, unit="m*s"),
        ),
        (
            Quantity(value=3, unit="m"),
            Quantity(value=2, unit="m"),
            Quantity(value=6, unit="m2"),
        ),
        (
            Quantity(value=3, unit="m2"),
            Quantity(value=2, unit="m"),
            Quantity(value=6, unit="m3"),
        ),
        (
            Quantity(value=2, unit="{mutations}"),
            Quantity(value=10, unit="{mutations}"),
            Quantity(value=20, unit="{mutations}"),
        ),
    ],
)
def test_fhirpath_quantity__prod(left, right, expected):
    assert (left * right) == expected


def test_fhirpath_quantity__prod_formats_powers_as_ucum():
    assert (Quantity(value=3, unit="m") * Quantity(value=2, unit="m")).unit == "m2"
    assert (Quantity(value=3, unit="m2") * Quantity(value=2, unit="m")).unit == "m3"


@pytest.mark.parametrize(
    "unit, equivalent_unit",
    [
        ("m2", "m*m"),
        ("m-2", "1/m2"),
        ("m2/s", "m*m/s"),
    ],
)
def test_fhirpath_quantity__parses_ucum_postfix_powers(unit, equivalent_unit):
    assert Quantity(value=1, unit=unit).is_compatible_with(
        Quantity(value=1, unit=equivalent_unit)
    )


@pytest.mark.parametrize(
    "left, right, expected",
    [
        (
            Quantity(value=6, unit="m"),
            Quantity(value=2, unit="s"),
            Quantity(value=3, unit="m/s"),
        ),
        (
            Quantity(value=2, unit="{mutations}"),
            Quantity(value=10, unit="k{mutations}"),
            Quantity(value=0.2, unit="{mutations}/k{mutations}"),
        ),
    ],
)
def test_fhirpath_quantity__div(left, right, expected):
    assert (left / right) == expected


@pytest.mark.parametrize(
    "left, right, expected",
    [
        (
            Quantity(value=6, unit="m"),
            Quantity(value=2, unit="m"),
            Quantity(value=3, unit="1"),
        ),
    ],
)
def test_fhirpath_quantity__div_same_unit(left, right, expected):
    assert (left / right) == expected


def test_fhirpath_quantity__abs():
    assert abs(Quantity(value=-3, unit="m")) == Quantity(value=3, unit="m")


def test_fhirpath_quantity__incompatible_units_raises_exception():
    with pytest.raises(FHIRPathIncompatibleUnitsError):
        assert Quantity(value=3, unit="m") + Quantity(value=2, unit="s")


def test_fhirpath_type_date_string_init():
    value = Date(valuestring="@2015-05-01")
    assert isinstance(value, Date)
    assert value.year == 2015
    assert value.month == 5
    assert value.day == 1


def test_fhirpath_type_date_date_init():
    value = Date(value_date=date(2015, 5, 1))
    assert isinstance(value, Date)
    assert value.year == 2015
    assert value.month == 5
    assert value.day == 1


def test_fhirpath_type_date_datetime_init():
    value = Date(value_date=datetime(2015, 5, 1))
    assert isinstance(value, Date)
    assert value.year == 2015
    assert value.month == 5
    assert value.day == 1


def test_fhirpath_type_date_eq():
    assert Date("@2015-05-01") == Date("@2015-05-01")
    assert Date("@2015-05") == Date("@2015-05")
    assert Date("@2015") == Date("@2015")


def test_fhirpath_type_date_gt():
    assert Date("@2015-06-01") > Date("@2015-05-01")
    assert Date("@2015-06") > Date("@2015-05")
    assert Date("@2016") > Date("@2015")


def test_fhirpath_type_date_lt():
    assert Date("@2015-04-01") < Date("@2015-05-01")
    assert Date("@2015-04") < Date("@2015-05")
    assert Date("@2014") < Date("@2015")


def test_fhirpath_type_date_ge():
    assert Date("@2015-05-01") >= Date("@2015-05-01")


def test_fhirpath_type_date_le():
    assert Date("@2015-05-01") <= Date("@2015-05-01")


def test_fhirpath_type_date_different_precision():
    with pytest.raises(TypePrecisionError, match="different levels of precision"):
        fails = Date("@2015-05") <= Date("@2015-05-01")
    with pytest.raises(TypePrecisionError, match="different levels of precision"):
        fails = Date("@2015") <= Date("@2015-05")
    with pytest.raises(TypePrecisionError, match="different levels of precision"):
        fails = Date("@2015-05") <= Date("@2015")


def test_fhirpath_type_time_string_init():
    value = Time(valuestring="@T12:15:20.345+02:30")
    assert isinstance(value, Time)
    assert value.hour == 12
    assert value.minute == 15
    assert value.second == 20.345
    assert value.hour_shift == 2
    assert value.minute_shift == 30


def test_fhirpath_type_time_native_init():
    value = Time(
        value_time=time(
            12, 15, 20, 345000, tzinfo=timezone(timedelta(hours=2, minutes=30))
        )
    )
    assert isinstance(value, Time)
    assert value.hour == 12
    assert value.minute == 15
    assert value.second == 20.345
    assert value.hour_shift == 2
    assert value.minute_shift == 30


def test_fhirpath_type_time_utc_init():
    value = Time(value_time=time(12, 15, 20, 345000, tzinfo=timezone.utc))
    assert isinstance(value, Time)
    assert value.hour == 12
    assert value.minute == 15
    assert value.second == 20.345
    assert value.hour_shift == 0
    assert value.minute_shift == 0


def test_fhirpath_type_time_eq():
    assert Time("@T12:15:20.345Z") == Time("@T12:15:20.345+00:00")
    assert Time("@T12:15:20.345+02:30") == Time("@T12:15:20.345+02:30")
    assert Time("@T12:15:20.345+02:30") == Time("@T12:15:20.345+02:30")
    assert Time("@T12:15:20.345") == Time("@T12:15:20.345")
    assert Time("@T12:15:20.34") == Time("@T12:15:20.34")
    assert Time("@T12:15:20.3") == Time("@T12:15:20.3")
    assert Time("@T12:15:20.0") == Time("@T12:15:20")
    assert Time("@T12:15:20") == Time("@T12:15:20")
    assert Time("@T12:15") == Time("@T12:15")
    assert Time("@T12") == Time("@T12")


def test_fhirpath_type_time_gt():
    assert Time("@T12:15:20.545") > Time("@T12:15:20.345")
    assert Time("@T12:15:30") > Time("@T12:15:20")
    assert Time("@T12:25") > Time("@T12:15")
    assert Time("@T13") > Time("@T12")


def test_fhirpath_type_time_lt():
    assert Time("@T12:15:20.345") < Time("@T12:15:20.545")
    assert Time("@T12:15:20") < Time("@T12:15:50")
    assert Time("@T12:15") < Time("@T12:55")
    assert Time("@T12") < Time("@T13")


def test_fhirpath_type_time_ge():
    assert Time("@T12:15:20.345+02:30") >= Time("@T12:15:20.345+02:30")
    assert Time("@T12:15:20.345") >= Time("@T12:15:20.345")
    assert Time("@T12:15:20") >= Time("@T12:15:20")
    assert Time("@T12:15") >= Time("@T12:15")
    assert Time("@T12") >= Time("@T12")


def test_fhirpath_type_time_le():
    assert Time("@T12:15:20.345+02:30") <= Time("@T12:15:20.345+02:30")
    assert Time("@T12:15:20.345") <= Time("@T12:15:20.345")
    assert Time("@T12:15:20") <= Time("@T12:15:20")
    assert Time("@T12:15") <= Time("@T12:15")
    assert Time("@T12") <= Time("@T12")


def test_fhirpath_type_time_different_precision():
    with pytest.raises(TypePrecisionError, match="different levels of precision"):
        assert (Time("@T12:15:20.345") >= Time("@T12:15:20.345+02:30")) == []
    with pytest.raises(TypePrecisionError, match="different levels of precision"):
        assert (Time("@T12:15") >= Time("@T12:15:20")) == []
    with pytest.raises(TypePrecisionError, match="different levels of precision"):
        assert (Time("@T12") >= Time("@T12:15")) == []


def test_fhirpath_type_datetime_string_init():
    value = DateTime("@2015-04-01T12:15:20.7+02:30")
    assert isinstance(value, DateTime)
    assert value.year == 2015
    assert value.month == 4
    assert value.day == 1
    assert value.hour == 12
    assert value.minute == 15
    assert value.second == 20.7
    assert value.hour_shift == 2
    assert value.minute_shift == 30


def test_fhirpath_type_fractional_seconds_preserve_precision():
    assert DateTime("@2015-04-01T12:15:20.05").second == pytest.approx(20.05)
    assert DateTime("@2015-04-01T12:15:20.1234").second == pytest.approx(20.1234)
    assert Time("@T12:15:20.05").second == pytest.approx(20.05)


def test_fhirpath_type_timezone_offsets_preserve_sign_and_precision():
    negative = DateTime("@2015-04-01T12:15-05:30")
    positive = Time("@T12:15+05:30")
    utc = DateTime("@2015-04-01T12:15Z")

    assert negative.to_datetime().utcoffset() == timedelta(hours=-5, minutes=-30)
    assert positive.to_time().utcoffset() == timedelta(hours=5, minutes=30)
    assert utc.to_datetime().utcoffset() == timedelta(0)


def test_fhirpath_type_datetime_native_init():
    value = DateTime(
        value_datetime=datetime(
            2015,
            4,
            1,
            12,
            15,
            20,
            345000,
            tzinfo=timezone(timedelta(hours=2, minutes=30)),
        )
    )
    assert isinstance(value, DateTime)
    assert value.year == 2015
    assert value.month == 4
    assert value.day == 1
    assert value.hour == 12
    assert value.minute == 15
    assert value.second == 20.345
    assert value.hour_shift == 2
    assert value.minute_shift == 30


def test_fhirpath_type_datetime_utc_init():
    value = DateTime(
        value_datetime=datetime(2015, 4, 1, 12, 15, 20, 345000, tzinfo=timezone.utc)
    )
    assert isinstance(value, DateTime)
    assert value.year == 2015
    assert value.month == 4
    assert value.day == 1
    assert value.hour == 12
    assert value.minute == 15
    assert value.second == 20.345
    assert value.hour_shift == 0
    assert value.minute_shift == 0


def test_fhirpath_type_datetime_eq():
    assert DateTime("@2015-04-01T12:15:20.345Z") == DateTime(
        "@2015-04-01T12:15:20.345+00:00"
    )
    assert DateTime("@2015-04-01T12:15:20.345+02:30") == DateTime(
        "@2015-04-01T12:15:20.345+02:30"
    )
    assert DateTime("@2015-04-01T12:15:20.345") == DateTime("@2015-04-01T12:15:20.345")
    assert DateTime("@2015-04-01T12:15:20.12") == DateTime("@2015-04-01T12:15:20.12")
    assert DateTime("@2015-04-01T12:15:20.1") == DateTime("@2015-04-01T12:15:20.1")
    assert DateTime("@2015-04-01T12:15:20.0") == DateTime("@2015-04-01T12:15:20")
    assert DateTime("@2015-04-01T12:15:20") == DateTime("@2015-04-01T12:15:20")
    assert DateTime("@2015-04-01T12:15") == DateTime("@2015-04-01T12:15")
    assert DateTime("@2015-04-01T12") == DateTime("@2015-04-01T12")
    assert DateTime("@2015-04-01T") == DateTime("@2015-04-01T")
    assert DateTime("@2015-04T") == DateTime("@2015-04T")
    assert DateTime("@2015T") == DateTime("@2015T")


def test_fhirpath_type_datetime_gt():
    assert DateTime("@2015-04-01T12:15:20.545") > DateTime("@2015-04-01T12:15:20.345")
    assert DateTime("@2015-04-01T12:15:30") > DateTime("@2015-04-01T12:15:20")
    assert DateTime("@2015-04-01T12:25") > DateTime("@2015-04-01T12:15")
    assert DateTime("@2015-04-01T13") > DateTime("@2015-04-01T12")
    assert DateTime("@2015-04-05T") > DateTime("@2015-04-01T")
    assert DateTime("@2015-05T") > DateTime("@2015-04T")
    assert DateTime("@2016T") > DateTime("@2015T")


def test_fhirpath_type_datetime_lt():
    assert DateTime("@2015-04-01T12:15:20.345") < DateTime("@2015-04-01T12:15:20.545")
    assert DateTime("@2015-04-01T12:15:20") < DateTime("@2015-04-01T12:15:50")
    assert DateTime("@2015-04-01T12:15") < DateTime("@2015-04-01T12:55")
    assert DateTime("@2015-04-01T12") < DateTime("@2015-04-01T13")
    assert DateTime("@2015-04-01T") < DateTime("@2015-04-10T")
    assert DateTime("@2015-03T") < DateTime("@2015-04T")
    assert DateTime("@2014T") < DateTime("@2015T")


def test_fhirpath_type_datetime_ge():
    assert DateTime("@2015-04-01T12:15:20.345+02:30") >= DateTime(
        "@2015-04-01T12:15:20.345+02:30"
    )
    assert DateTime("@2015-04-01T12:15:20.345") >= DateTime("@2015-04-01T12:15:20.345")
    assert DateTime("@2015-04-01T12:15:20") >= DateTime("@2015-04-01T12:15:20")
    assert DateTime("@2015-04-01T12:15") >= DateTime("@2015-04-01T12:15")
    assert DateTime("@2015-04-01T12") >= DateTime("@2015-04-01T12")
    assert DateTime("@2015-04-01T") >= DateTime("@2015-04-01T")
    assert DateTime("@2015-04T") >= DateTime("@2015-04T")
    assert DateTime("@2015T") >= DateTime("@2015T")


def test_fhirpath_type_datetime_le():
    assert DateTime("@2015-04-01T12:15:20.345+02:30") <= DateTime(
        "@2015-04-01T12:15:20.345+02:30"
    )
    assert DateTime("@2015-04-01T12:15:20.345") <= DateTime("@2015-04-01T12:15:20.345")
    assert DateTime("@2015-04-01T12:15:20") <= DateTime("@2015-04-01T12:15:20")
    assert DateTime("@2015-04-01T12:15") <= DateTime("@2015-04-01T12:15")
    assert DateTime("@2015-04-01T12") <= DateTime("@2015-04-01T12")
    assert DateTime("@2015-04-01T") <= DateTime("@2015-04-01T")
    assert DateTime("@2015-04T") <= DateTime("@2015-04T")
    assert DateTime("@2015T") <= DateTime("@2015T")


def test_fhirpath_type_datetime_different_precision():
    with pytest.raises(TypePrecisionError, match="different levels of precision"):
        fails = DateTime("@2015-04-01T12:15:20.345") >= DateTime(
            "@2015-04-01T12:15:20.345+02:30"
        )
    with pytest.raises(TypePrecisionError, match="different levels of precision"):
        fails = DateTime("@2015-04-01T12:15") >= DateTime("@2015-04-01T12:15:20")
    with pytest.raises(TypePrecisionError, match="different levels of precision"):
        fails = DateTime("@2015-04-01T12") >= DateTime("@2015-04-01T12:15")



def test_decimal_new__is_python_decimal_literal():
    value = Decimal("12.50")
    assert isinstance(value, PythonDecimal)
    assert isinstance(value, FHIRPathLiteral)


def test_decimal_to_python__returns_plain_python_decimal():
    assert type(Decimal("12.50").to_python()) is PythonDecimal


@pytest.mark.parametrize(
    "left, right",
    [
        (Decimal("0.1") + Decimal("0.2"), Decimal("0.3")),
        (Decimal("0.1") + 0.2, Decimal("0.3")),
        (0.2 + Decimal("0.1"), Decimal("0.3")),
        (Decimal(0.1), Decimal("0.1")),
    ],
)
def test_decimal_arithmetic__has_no_binary_float_artifacts(left, right):
    assert left == right


@pytest.mark.parametrize(
    "result",
    [
        Decimal("1.5") + 1,
        Decimal("1.5") - 1,
        Decimal("1.5") * 2,
        Decimal("1.5") / 2,
        -Decimal("1.5"),
        abs(Decimal("-1.5")),
    ],
)
def test_decimal_arithmetic__returns_fhirpath_decimal(result):
    assert type(result) is Decimal


@pytest.mark.parametrize(
    "operation, other, expected",
    [
        (operator.eq, 1.5, True),
        (operator.eq, 1.6, False),
        (operator.ne, 1.6, True),
        (operator.lt, 2, True),
        (operator.le, 1.5, True),
        (operator.gt, 1, True),
        (operator.ge, 1.5, True),
    ],
)
def test_decimal_comparison__supports_other_numeric_types(operation, other, expected):
    assert operation(Decimal("1.5"), other) is expected


@pytest.mark.parametrize(
    "value, expected",
    [("1E-7", "0.0000001"), ("12.50", "12.50"), ("1.0000000000000000001", "1.0000000000000000001")],
)
def test_decimal_str__is_not_scientific_and_keeps_precision(value, expected):
    assert str(Decimal(value)) == expected


@pytest.mark.parametrize(
    "value",
    ["9999999999999999999999999999", "-9999999999999999999999999999.99999999"],
)
def test_decimal_new__accepts_values_within_range(value):
    assert Decimal(value) == PythonDecimal(value)


@pytest.mark.parametrize(
    "value",
    [
        "10000000000000000000000000000",
        "-10000000000000000000000000000",
        "1e30",
        float("inf"),
        float("-inf"),
        float("nan"),
        "NaN",
        "Infinity",
    ],
)
def test_decimal_new__rejects_values_outside_limits(value):
    with pytest.raises(FHIRPathRuntimeError):
        Decimal(value)


@pytest.mark.parametrize("value", ["abc", "", "1.2.3", True, None, [1]])
def test_decimal_new__rejects_invalid_values(value):
    with pytest.raises(FHIRPathRuntimeError):
        Decimal(value)


def test_decimal_arithmetic__supports_pure_python_decimal_module():
    # Python builds without the C `_decimal` extension fall back to `_pydecimal`
    code = """
import sys
sys.modules["_decimal"] = None
import decimal, operator
from fhircraft.fhir.path.engine.literals import Decimal

assert decimal.Decimal.__module__ == "decimal" and "_pydecimal" in sys.modules
left, right = "-5.5", "1.2"
for name in ("add", "sub", "mul", "truediv", "floordiv", "mod"):
    operation = getattr(operator, name)
    expected = operation(decimal.Decimal(left), decimal.Decimal(right))
    for result in (
        operation(Decimal(left), Decimal(right)),
        operation(Decimal(left), decimal.Decimal(right)),
        operation(decimal.Decimal(left), Decimal(right)),
    ):
        assert type(result) is Decimal and result == expected, (name, result)
for operation in (operator.neg, operator.pos, abs):
    result = operation(Decimal(left))
    assert type(result) is Decimal and result == operation(decimal.Decimal(left))
assert Decimal("1.5") ** 2 == Decimal("2.25")
assert 2 ** Decimal("3") == Decimal("8")
assert divmod(Decimal("5.5"), Decimal("2")) == (Decimal("2"), Decimal("1.5"))
"""
    completed = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True
    )
    assert completed.returncode == 0, completed.stderr


def test_decimal_mul__rejects_overflow_beyond_range():
    with pytest.raises(FHIRPathRuntimeError):
        Decimal("9000000000000000000000000000") * 10


def test_decimal_sub__supports_step_of_1e_minus_8():
    assert Decimal("1.00000001") - Decimal("1") == Decimal("0.00000001")


@pytest.mark.parametrize("left, right", [(Decimal("1.50"), Decimal("1.5")), (Decimal("2"), 2)])
def test_decimal_hash__is_consistent_with_equality(left, right):
    assert hash(left) == hash(right)
