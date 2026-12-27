from datetime import date, datetime, time
from decimal import Decimal

import pytest

from fhircraft.exceptions import FHIRPathRuntimeError
from fhircraft.fhir.path.collection import FHIRPathCollection
from fhircraft.fhir.path.engine.conversion import (
    ConvertsToBoolean,
    ConvertsToDate,
    ConvertsToDateTime,
    ConvertsToDecimal,
    ConvertsToInteger,
    ConvertsToLong,
    ConvertsToQuantity,
    ConvertsToString,
    ConvertsToTime,
    Iif,
    ToBoolean,
    ToDate,
    ToDateTime,
    ToDecimal,
    ToInteger,
    ToLong,
    ToQuantity,
    ToString,
    ToTime,
)
from fhircraft.fhir.path.engine.core import Element, FHIRPathCollectionItem, Literal
from fhircraft.fhir.path.engine.environment import ContextualIndex, ContextualThis
from fhircraft.fhir.path.engine.existence import Empty, Exists
from fhircraft.fhir.path.engine.literals import (
    Boolean,
    Date,
    DateTime,
    Integer,
    Long,
    Quantity,
    String,
    Time,
)
from fhircraft.fhir.path.engine.literals import Decimal as FHIRPathDecimal
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.resources.datatypes.R4.complex import Age as R4_Age
from fhircraft.fhir.resources.datatypes.R4.complex import Quantity as R4_Quantity
from fhircraft.fhir.resources.datatypes.R4.primitive import Boolean as FHIRBoolean
from fhircraft.fhir.resources.datatypes.R4.primitive import Code as FHIRCode
from fhircraft.fhir.resources.datatypes.R4.primitive import Date as FHIRDate
from fhircraft.fhir.resources.datatypes.R4.primitive import DateTime as FHIRDateTime
from fhircraft.fhir.resources.datatypes.R4.primitive import Decimal as FHIRDecimal
from fhircraft.fhir.resources.datatypes.R4.primitive import Integer as FHIRInteger
from fhircraft.fhir.resources.datatypes.R4.primitive import String as FHIRString
from fhircraft.fhir.resources.datatypes.R4.primitive import Time as FHIRTime

UCUM = "http://unitsofmeasure.org"


@pytest.fixture
def env():
    return FHIRPathEnvironment.empty()


def _collection(*values):
    return FHIRPathCollection([FHIRPathCollectionItem(value=value) for value in values])


def _apply(function, value, env):
    return function.evaluate(_collection(value), env)


# ---------------------------
# Shared conversion behaviour
# ---------------------------

ALL_FUNCTIONS = (
    ToBoolean,
    ConvertsToBoolean,
    ToInteger,
    ConvertsToInteger,
    ToLong,
    ConvertsToLong,
    ToDecimal,
    ConvertsToDecimal,
    ToDate,
    ConvertsToDate,
    ToDateTime,
    ConvertsToDateTime,
    ToQuantity,
    ConvertsToQuantity,
    ToString,
    ConvertsToString,
    ToTime,
    ConvertsToTime,
)


@pytest.mark.parametrize("function", ALL_FUNCTIONS)
def test_conversion_functions__return_empty_for_empty_input(function, env):
    assert function().evaluate(FHIRPathCollection(), env) == []


@pytest.mark.parametrize("function", ALL_FUNCTIONS)
def test_conversion_functions__raise_for_multiple_items(function, env):
    with pytest.raises(FHIRPathRuntimeError):
        function().evaluate(_collection(1, 2), env)


@pytest.mark.parametrize(
    "function, expected",
    (
        (ToBoolean(), "toBoolean()"),
        (ConvertsToLong(), "convertsToLong()"),
        (ToQuantity("m"), "toQuantity('m')"),
        (ConvertsToQuantity(), "convertsToQuantity()"),
        (ToDate("dd-MM-yyyy"), "toDate('dd-MM-yyyy')"),
        (ConvertsToDateTime(), "convertsToDateTime()"),
    ),
)
def test_conversion_functions__string_representation(function, expected):
    assert str(function) == expected


# ---------------------------
# iif()
# ---------------------------


def test_iif__returns_true_result_when_criterion_is_true(env):
    result = Iif(Exists(), Literal("yes"), Literal("no")).evaluate(_collection(1), env)
    assert result == ["yes"]


def test_iif__returns_otherwise_result_when_criterion_is_false(env):
    result = Iif(Exists(), Literal("yes"), Literal("no")).evaluate(FHIRPathCollection(), env)
    assert result == ["no"]


def test_iif__returns_otherwise_result_when_criterion_is_empty(env):
    result = Iif(Element("missing"), Literal("yes"), Literal("no")).evaluate(
        _collection({}), env
    )
    assert result == ["no"]


def test_iif__returns_empty_without_otherwise_result(env):
    result = Iif(Exists(), Literal("yes")).evaluate(FHIRPathCollection(), env)
    assert result == []


def test_iif__evaluates_criterion_for_empty_input(env):
    result = Iif(Empty(), Literal("yes")).evaluate(FHIRPathCollection(), env)
    assert result == ["yes"]


@pytest.mark.parametrize("criterion", (Literal(Integer(1)), Literal(Integer(0)), Literal(String("hi"))))
def test_iif__treats_single_non_boolean_criterion_as_true(criterion, env):
    result = Iif(criterion, Literal("yes"), Literal("no")).evaluate(FHIRPathCollection(), env)
    assert result == ["yes"]


def test_iif__evaluates_only_the_chosen_result(env):
    class Failing(Empty):
        def evaluate(self, collection, environment):
            raise AssertionError("must not be evaluated")

    result = Iif(Literal(Boolean(True)), Literal("yes"), Failing()).evaluate(
        FHIRPathCollection(), env
    )
    assert result == ["yes"]


def test_iif__sets_this_to_the_input_item(env):
    result = Iif(Literal(Boolean(True)), ContextualThis()).evaluate(_collection("item"), env)
    assert result == ["item"]


def test_iif__keeps_the_outer_index(env):
    env.set_contextual("$index", 3)
    result = Iif(Literal(Boolean(True)), ContextualIndex()).evaluate(_collection("item"), env)
    assert result == [3]


def test_iif__raises_for_multiple_items(env):
    with pytest.raises(FHIRPathRuntimeError):
        Iif(Literal(Boolean(True)), Literal("yes")).evaluate(_collection(1, 2), env)


def test_iif__raises_for_multiple_criterion_items(env):
    with pytest.raises(FHIRPathRuntimeError):
        Iif(Element("items"), Literal("yes")).evaluate(_collection({"items": [1, 2]}), env)


def test_iif__string_representation():
    expression = Iif(Element("left"), Element("right"), Element("other"))
    assert str(expression) == "iif(left, right, other)"


# ---------------------------
# toBoolean() / convertsToBoolean()
# ---------------------------

BOOLEAN_CONVERSIONS = (
    *((text, True) for text in ("true", "t", "yes", "y", "1", "1.0", "TRUE", "Yes", "T")),
    *((text, False) for text in ("false", "f", "no", "n", "0", "0.0", "False", "NO")),
    (True, True),
    (False, False),
    (1, True),
    (0, False),
    (Decimal("1.0"), True),
    (Decimal("0.00"), False),
    (1.0, True),
    (FHIRString(value="yes"), True),
    (FHIRBoolean(value=False), False),
    (FHIRInteger(value=1), True),
)
NOT_BOOLEAN = ("hello", "", 2, -1, Decimal("0.5"), Date("@2020"), Quantity(1, "1"))


@pytest.mark.parametrize("value, expected", BOOLEAN_CONVERSIONS)
def test_toBoolean__converts_valid_values(value, expected, env):
    assert _apply(ToBoolean(), value, env) == [expected]


@pytest.mark.parametrize("value", NOT_BOOLEAN)
def test_toBoolean__returns_empty_for_other_values(value, env):
    assert _apply(ToBoolean(), value, env) == []


@pytest.mark.parametrize("value", [value for value, _ in BOOLEAN_CONVERSIONS])
def test_convertsToBoolean__returns_true_for_valid_values(value, env):
    assert _apply(ConvertsToBoolean(), value, env) == [True]


@pytest.mark.parametrize("value", NOT_BOOLEAN)
def test_convertsToBoolean__returns_false_for_other_values(value, env):
    assert _apply(ConvertsToBoolean(), value, env) == [False]


# ---------------------------
# toInteger() / convertsToInteger()
# ---------------------------

INTEGER_CONVERSIONS = (
    ("14", 14),
    ("+14", 14),
    ("-14", -14),
    (14, 14),
    (Long(42), 42),
    (True, 1),
    (False, 0),
    ("2147483647", 2147483647),
    (FHIRString(value="-3"), -3),
    (FHIRInteger(value=14), 14),
    (FHIRBoolean(value=True), 1),
)
NOT_INTEGER = ("1.0", "1.1", "st", "1e3", " 1", "2147483648", Long(2**40), 1.0, Decimal("2"))


@pytest.mark.parametrize("value, expected", INTEGER_CONVERSIONS)
def test_toInteger__converts_valid_values(value, expected, env):
    result = _apply(ToInteger(), value, env)
    assert result == [expected]
    assert type(result[0]) is Integer


@pytest.mark.parametrize("value", NOT_INTEGER)
def test_toInteger__returns_empty_for_other_values(value, env):
    assert _apply(ToInteger(), value, env) == []


@pytest.mark.parametrize("value", [value for value, _ in INTEGER_CONVERSIONS])
def test_convertsToInteger__returns_true_for_valid_values(value, env):
    assert _apply(ConvertsToInteger(), value, env) == [True]


@pytest.mark.parametrize("value", NOT_INTEGER)
def test_convertsToInteger__returns_false_for_other_values(value, env):
    assert _apply(ConvertsToInteger(), value, env) == [False]


# ---------------------------
# toLong() / convertsToLong()
# ---------------------------

LONG_CONVERSIONS = (
    ("123", 123),
    ("-9223372036854775808", -(2**63)),
    (42, 42),
    (Long(2**40), 2**40),
    (True, 1),
)
NOT_LONG = ("abc", "1.0", "9223372036854775808", Decimal("1"))


@pytest.mark.parametrize("value, expected", LONG_CONVERSIONS)
def test_toLong__converts_valid_values(value, expected, env):
    result = _apply(ToLong(), value, env)
    assert result == [expected]
    assert type(result[0]) is Long


@pytest.mark.parametrize("value", NOT_LONG)
def test_toLong__returns_empty_for_other_values(value, env):
    assert _apply(ToLong(), value, env) == []


@pytest.mark.parametrize("value", [value for value, _ in LONG_CONVERSIONS])
def test_convertsToLong__returns_true_for_valid_values(value, env):
    assert _apply(ConvertsToLong(), value, env) == [True]


@pytest.mark.parametrize("value", NOT_LONG)
def test_convertsToLong__returns_false_for_other_values(value, env):
    assert _apply(ConvertsToLong(), value, env) == [False]


# ---------------------------
# toDecimal() / convertsToDecimal()
# ---------------------------

DECIMAL_CONVERSIONS = (
    ("1.1", "1.1"),
    ("-14.50", "-14.50"),
    ("+14", "14"),
    ("42L", "42"),
    (14, "14"),
    (Long(42), "42"),
    (Decimal("1.0"), "1.0"),
    (14.5, "14.5"),
    (True, "1.0"),
    (False, "0.0"),
    (FHIRDecimal(value=Decimal("14.50")), "14.50"),
    (FHIRString(value="2.5"), "2.5"),
)
NOT_DECIMAL = ("st", "1.a", "1.", ".5", "1e3", Date("@2020"), Quantity(1, "mg"))


@pytest.mark.parametrize("value, expected", DECIMAL_CONVERSIONS)
def test_toDecimal__converts_valid_values_keeping_precision(value, expected, env):
    result = _apply(ToDecimal(), value, env)
    assert isinstance(result[0], FHIRPathDecimal)
    assert str(result[0]) == expected


@pytest.mark.parametrize("value", NOT_DECIMAL)
def test_toDecimal__returns_empty_for_other_values(value, env):
    assert _apply(ToDecimal(), value, env) == []


def test_toDecimal__returns_empty_beyond_decimal_range(env):
    assert _apply(ToDecimal(), Decimal("1E+999999999"), env) == []


@pytest.mark.parametrize("value", [value for value, _ in DECIMAL_CONVERSIONS])
def test_convertsToDecimal__returns_true_for_valid_values(value, env):
    assert _apply(ConvertsToDecimal(), value, env) == [True]


@pytest.mark.parametrize("value", NOT_DECIMAL)
def test_convertsToDecimal__returns_false_for_other_values(value, env):
    assert _apply(ConvertsToDecimal(), value, env) == [False]


# ---------------------------
# toDate() / convertsToDate()
# ---------------------------

DATE_CONVERSIONS = (
    ("2014", "2014"),
    ("2014-02", "2014-02"),
    ("2014-02-01", "2014-02-01"),
    (Date("@2014-02-01"), "2014-02-01"),
    (DateTime("@2024-01-15T23:30:00-05:00"), "2024-01-15"),
    (DateTime("@2024-01"), "2024-01"),
    (date(2014, 2, 1), "2014-02-01"),
    (datetime(2014, 2, 1, 23, 0), "2014-02-01"),
    (FHIRDate(value="2014-02-01"), "2014-02-01"),
    (FHIRDateTime(value="2014-02-01T00:00:00.000Z"), "2014-02-01"),
    (FHIRString(value="2014-02"), "2014-02"),
)
NOT_DATE = (
    "invalid",
    "2014-02-01T10:00",
    "2014-13",
    "2015-02-29",
    "14-02-01",
    Time("@T10:00"),
    20140201,
)


@pytest.mark.parametrize("value, expected", DATE_CONVERSIONS)
def test_toDate__converts_valid_values(value, expected, env):
    result = _apply(ToDate(), value, env)
    assert isinstance(result[0], Date)
    assert str(result[0]) == expected


@pytest.mark.parametrize("value", NOT_DATE)
def test_toDate__returns_empty_for_other_values(value, env):
    assert _apply(ToDate(), value, env) == []


@pytest.mark.parametrize(
    "value, template, expected",
    (
        ("150124", "ddMMyy", "2024-01-15"),
        ("15-01-2024", "dd-MM-yyyy", "2024-01-15"),
        ("12-27", "MM-yy", "2027-12"),
        ("12-75", "MM-yy", "1975-12"),
        ("5/3/2024", "d/M/yyyy", "2024-03-05"),
        ("June 5, 2024", "MMMM d, yyyy", "2024-06-05"),
        ("05 jun 2024", "dd MMM yyyy", "2024-06-05"),
        ("2024-01-15 10:30", "yyyy-MM-dd HH:mm", "2024-01-15"),
    ),
)
def test_toDate__parses_strings_with_a_format(value, template, expected, env):
    result = _apply(ToDate(template), value, env)
    assert str(result[0]) == expected


@pytest.mark.parametrize(
    "value, template",
    (("2024-01-15", "dd-MM-yyyy"), ("31-02-2024", "dd-MM-yyyy"), ("15-2024", "dd-yyyy")),
)
def test_toDate__returns_empty_for_strings_not_matching_the_format(value, template, env):
    assert _apply(ToDate(template), value, env) == []


def test_toDate__ignores_the_format_for_non_string_inputs(env):
    result = _apply(ToDate("dd-MM-yyyy"), Date("@2024-01-15"), env)
    assert str(result[0]) == "2024-01-15"


def test_toDate__raises_for_unsupported_format_code(env):
    with pytest.raises(FHIRPathRuntimeError):
        _apply(ToDate("yyyy z"), "2024 PST", env)


@pytest.mark.parametrize("value", [value for value, _ in DATE_CONVERSIONS])
def test_convertsToDate__returns_true_for_valid_values(value, env):
    assert _apply(ConvertsToDate(), value, env) == [True]


@pytest.mark.parametrize("value", NOT_DATE)
def test_convertsToDate__returns_false_for_other_values(value, env):
    assert _apply(ConvertsToDate(), value, env) == [False]


def test_convertsToDate__uses_the_format(env):
    assert _apply(ConvertsToDate("dd-MM-yyyy"), "15-01-2024", env) == [True]


# ---------------------------
# toDateTime() / convertsToDateTime()
# ---------------------------

DATETIME_CONVERSIONS = (
    ("2015", "2015"),
    ("2015-02-04", "2015-02-04"),
    ("2015-02-04T14", "2015-02-04T14"),
    ("2012-01-01T10:00", "2012-01-01T10:00"),
    ("2015-02-04T14:34:28", "2015-02-04T14:34:28"),
    ("2015-02-04T14:34:28.123", "2015-02-04T14:34:28.123"),
    ("2015-02-04T14:34:28Z", "2015-02-04T14:34:28Z"),
    ("2015-02-04T14:34:28+10:00", "2015-02-04T14:34:28+10:00"),
    ("2015-02-04T14:34:28-05:30", "2015-02-04T14:34:28-05:30"),
    (Date("@2014-02-01"), "2014-02-01"),
    (DateTime("@2012-02-01T00:00:00.000Z"), "2012-02-01T00:00:00.000Z"),
    (date(2014, 2, 1), "2014-02-01"),
    (datetime(2014, 2, 1, 10, 30), "2014-02-01T10:30:00"),
    (FHIRDate(value="2014-02-01"), "2014-02-01"),
    (FHIRDateTime(value="2014-02-01T00:00:00.000Z"), "2014-02-01T00:00:00.000Z"),
)
NOT_DATETIME = (
    "invalid",
    "2014-02-01T:12:25",
    "2015-02-04T25:00",
    "2015-02-04T14:34:28+15:00",
    "2015T10:00",
    Time("@T10:00"),
)


@pytest.mark.parametrize("value, expected", DATETIME_CONVERSIONS)
def test_toDateTime__converts_valid_values(value, expected, env):
    result = _apply(ToDateTime(), value, env)
    assert isinstance(result[0], DateTime)
    assert str(result[0]) == expected


def test_toDateTime__leaves_time_of_dates_empty(env):
    result = _apply(ToDateTime(), Date("@2014-02-01"), env)[0]
    assert (result.hour, result.minute, result.second) == (None, None, None)


@pytest.mark.parametrize("value", NOT_DATETIME)
def test_toDateTime__returns_empty_for_other_values(value, env):
    assert _apply(ToDateTime(), value, env) == []


@pytest.mark.parametrize(
    "value, template, expected",
    (
        ("15/01/2024 23:30", "dd/MM/yyyy HH:mm", "2024-01-15T23:30"),
        ("Jan 5, 2024 3:04 PM", "MMM d, yyyy h:mm a", "2024-01-05T15:04"),
        ("12:15 AM 2024-01-05", "hh:mm a yyyy-MM-dd", "2024-01-05T00:15"),
        (
            "20240115 233000.123 +0500",
            "yyyyMMdd HHmmss.SSS Z",
            "2024-01-15T23:30:00.123+05:00",
        ),
        ("2024-01-15T23:30:00Z", "yyyy-MM-ddTHH:mm:ssZ", "2024-01-15T23:30:00Z"),
        ("2024-01", "yyyy-MM", "2024-01"),
    ),
)
def test_toDateTime__parses_strings_with_a_format(value, template, expected, env):
    result = _apply(ToDateTime(template), value, env)
    assert str(result[0]) == expected


@pytest.mark.parametrize(
    "value, template",
    (("2024 10:30", "yyyy HH:mm"), ("13:00 PM 2024-01-01", "hh:mm a yyyy-MM-dd")),
)
def test_toDateTime__returns_empty_for_strings_not_matching_the_format(
    value, template, env
):
    assert _apply(ToDateTime(template), value, env) == []


@pytest.mark.parametrize("value", [value for value, _ in DATETIME_CONVERSIONS])
def test_convertsToDateTime__returns_true_for_valid_values(value, env):
    assert _apply(ConvertsToDateTime(), value, env) == [True]


@pytest.mark.parametrize("value", NOT_DATETIME)
def test_convertsToDateTime__returns_false_for_other_values(value, env):
    assert _apply(ConvertsToDateTime(), value, env) == [False]


# ---------------------------
# toTime() / convertsToTime()
# ---------------------------

TIME_CONVERSIONS = (
    ("14", "14"),
    ("10:00", "10:00"),
    ("14:34:28", "14:34:28"),
    ("14:34:28.123", "14:34:28.123"),
    (Time("@T12:25"), "12:25"),
    (time(12, 25), "12:25:00"),
    (FHIRTime(value="10:30:00"), "10:30:00"),
    (FHIRString(value="10:30"), "10:30"),
)
NOT_TIME = ("2014", "T10:00", "24:00", "10:60", "10:00:60", "invalid", DateTime("@2014-01-01T10:00"))


@pytest.mark.parametrize("value, expected", TIME_CONVERSIONS)
def test_toTime__converts_valid_values(value, expected, env):
    result = _apply(ToTime(), value, env)
    assert isinstance(result[0], Time)
    assert str(result[0]) == expected


@pytest.mark.parametrize("value", NOT_TIME)
def test_toTime__returns_empty_for_other_values(value, env):
    assert _apply(ToTime(), value, env) == []


@pytest.mark.parametrize("value", [value for value, _ in TIME_CONVERSIONS])
def test_convertsToTime__returns_true_for_valid_values(value, env):
    assert _apply(ConvertsToTime(), value, env) == [True]


@pytest.mark.parametrize("value", NOT_TIME)
def test_convertsToTime__returns_false_for_other_values(value, env):
    assert _apply(ConvertsToTime(), value, env) == [False]


# ---------------------------
# toQuantity() / convertsToQuantity()
# ---------------------------

QUANTITY_CONVERSIONS = (
    ("1", "1 '1'"),
    ("1.0", "1.0 '1'"),
    ("12.5 'mm[Hg]'", "12.5 'mm[Hg]'"),
    ("12.5'mg'", "12.5 'mg'"),
    ("-3 'mg'", "-3 'mg'"),
    ("4 days", "4 days"),
    ("1 week", "1 week"),
    (12, "12 '1'"),
    (Long(12), "12 '1'"),
    (Decimal("12.50"), "12.50 '1'"),
    (True, "1.0 '1'"),
    (False, "0.0 '1'"),
    (Quantity(12.5, "mg"), "12.5 'mg'"),
    (R4_Quantity(value=Decimal("12.5"), code="mg", system=UCUM), "12.5 'mg'"),
    (R4_Age(value=Decimal("12.5"), code="a", system=UCUM), "12.5 'a'"),
    ({"value": Decimal("3"), "code": "kg", "system": UCUM}, "3 'kg'"),
    (FHIRDecimal(value=Decimal("2.5")), "2.5 '1'"),
    (FHIRString(value="5 'mg'"), "5 'mg'"),
)
NOT_QUANTITY = (
    "invalid",
    "1.a",
    "1 wk",
    "12.5 mg",
    "mg",
    Date("@2020"),
    R4_Quantity(value=Decimal("12.5"), unit="mg"),
    {"value": 1},
)


@pytest.mark.parametrize("value, expected", QUANTITY_CONVERSIONS)
def test_toQuantity__converts_valid_values(value, expected, env):
    result = _apply(ToQuantity(), value, env)
    assert isinstance(result[0], Quantity)
    assert str(result[0]) == expected


@pytest.mark.parametrize("value", NOT_QUANTITY)
def test_toQuantity__returns_empty_for_other_values(value, env):
    assert _apply(ToQuantity(), value, env) == []


@pytest.mark.parametrize(
    "value, unit, expected",
    (
        (Quantity(52, "cm"), "m", "0.52 'm'"),
        (Quantity(1, "a"), "d", "365.25 'd'"),
        (Quantity(1, "wk"), "d", "7 'd'"),
        ("120.5 'g'", "kg", "0.1205 'kg'"),
        (Quantity(7, "days"), "wk", "1 'wk'"),
        (Quantity(Decimal("182.5"), "days"), "a", "0.5 'a'"),
        (Quantity(1, "year"), "months", "12 months"),
        (Quantity(1, "year"), "days", "365 days"),
        (Quantity(1, "month"), "d", "30 'd'"),
        (Quantity(2, "h"), "minutes", "120 minutes"),
        (Quantity(1, "mg"), "mg", "1 'mg'"),
    ),
)
def test_toQuantity__converts_to_the_given_unit(value, unit, expected, env):
    result = _apply(ToQuantity(unit), value, env)
    assert str(result[0]) == expected


def test_toQuantity__converts_special_ucum_units(env):
    result = _apply(ToQuantity("[degF]"), Quantity(10, "Cel"), env)
    assert result[0].unit == "[degF]"
    assert float(result[0].value) == pytest.approx(50)


def test_toQuantity__converts_ucum_durations_with_ucum_factors(env):
    result = _apply(ToQuantity("a"), Quantity(Decimal("182.5"), "d"), env)
    assert float(result[0].value) == pytest.approx(0.4996577686516085)


@pytest.mark.parametrize(
    "value, unit",
    (
        (45, "m"),
        (Quantity(24, "m"), "kg"),
        (Quantity(1, "year"), "m"),
        (Quantity(Decimal("1E+999999999"), "kg"), "g"),
    ),
)
def test_toQuantity__returns_empty_for_incommensurable_units(value, unit, env):
    assert _apply(ToQuantity(unit), value, env) == []


def test_toQuantity__evaluates_the_unit_argument(env):
    result = _apply(ToQuantity(Literal(String("m"))), Quantity(52, "cm"), env)
    assert str(result[0]) == "0.52 'm'"


@pytest.mark.parametrize("value", [value for value, _ in QUANTITY_CONVERSIONS])
def test_convertsToQuantity__returns_true_for_valid_values(value, env):
    assert _apply(ConvertsToQuantity(), value, env) == [True]


@pytest.mark.parametrize("value", NOT_QUANTITY)
def test_convertsToQuantity__returns_false_for_other_values(value, env):
    assert _apply(ConvertsToQuantity(), value, env) == [False]


@pytest.mark.parametrize(
    "value, unit, expected",
    (
        (Quantity(2, "[in_i]"), "cm", True),
        (Quantity(10, "Cel"), "[degF]", True),
        (Quantity(5, "m"), "kg", False),
        ("12.5 'mL'", "kg", False),
        ("12.5", "kg", False),
    ),
)
def test_convertsToQuantity__uses_the_unit(value, unit, expected, env):
    assert _apply(ConvertsToQuantity(unit), value, env) == [expected]


# ---------------------------
# toString() / convertsToString()
# ---------------------------

STRING_CONVERSIONS = (
    ("abc", "abc"),
    ("", ""),
    (True, "true"),
    (False, "false"),
    (42, "42"),
    (-1, "-1"),
    (Long(42), "42"),
    (Decimal("3.14"), "3.14"),
    (Decimal("1.0"), "1.0"),
    (Decimal("0.0"), "0.0"),
    (12.345, "12.345"),
    (Decimal("1E+999999999"), "1E+999999999"),
    (Quantity(53, "km"), "53 'km'"),
    (Quantity(1, "wk"), "1 'wk'"),
    (Quantity(4, "days"), "4 days"),
    (Quantity(Decimal("1.50"), "1"), "1.50 '1'"),
    (Date("@2020-01-01"), "2020-01-01"),
    (Date("@2020"), "2020"),
    (DateTime("@2020-01-01T10:00:00.000+10:00"), "2020-01-01T10:00:00.000+10:00"),
    (DateTime("@2025-11-01"), "2025-11-01"),
    (DateTime("@2015-02-04T14"), "2015-02-04T14"),
    (DateTime("@2015-02-04T14:34:28Z"), "2015-02-04T14:34:28Z"),
    (DateTime("@2015-02-04T14:34:28-05:30"), "2015-02-04T14:34:28-05:30"),
    (Time("@T10:30:00.000"), "10:30:00.000"),
    (Time("@T11:45"), "11:45"),
    (date(2020, 1, 1), "2020-01-01"),
    (time(10, 30), "10:30:00"),
    (R4_Quantity(value=Decimal("12.5"), code="mg", system=UCUM), "12.5 'mg'"),
    (
        R4_Quantity(value=Decimal("1E-999999999"), code="kg", system=UCUM),
        "1E-999999999 'kg'",
    ),
    ({"value": Decimal("2"), "code": "week", "system": "http://hl7.org/fhirpath/CodeSystem/calendar-units"}, "2 week"),
    (FHIRString(value="abc"), "abc"),
    (FHIRCode(value="final"), "final"),
    (FHIRInteger(value=2014), "2014"),
    (FHIRDecimal(value=Decimal("12.340")), "12.340"),
    (FHIRBoolean(value=True), "true"),
    (FHIRDate(value="1974-12-25"), "1974-12-25"),
    (FHIRDateTime(value="1974-12-25T14:35:45-05:00"), "1974-12-25T14:35:45-05:00"),
)
NOT_STRING = (
    BaseException,
    {"family": "Chalmers"},
    R4_Quantity(value=Decimal("12.5"), unit="mg"),
)


@pytest.mark.parametrize("value, expected", STRING_CONVERSIONS)
def test_toString__converts_valid_values(value, expected, env):
    result = _apply(ToString(), value, env)
    assert result == [expected]
    assert isinstance(result[0], String)


@pytest.mark.parametrize("value", NOT_STRING)
def test_toString__returns_empty_for_other_values(value, env):
    assert _apply(ToString(), value, env) == []


@pytest.mark.parametrize("value", [value for value, _ in STRING_CONVERSIONS])
def test_convertsToString__returns_true_for_valid_values(value, env):
    assert _apply(ConvertsToString(), value, env) == [True]


@pytest.mark.parametrize("value", NOT_STRING)
def test_convertsToString__returns_false_for_other_values(value, env):
    assert _apply(ConvertsToString(), value, env) == [False]


@pytest.mark.parametrize("function", [ToString(), ConvertsToString()])
def test_toString_convertsToString__return_empty_for_primitive_without_value(
    function, env
):
    value = FHIRString(extension=[{"url": "http://example.org", "valueString": "x"}])
    assert _apply(function, value, env) == []
