import pytest

from fhircraft.fhir.path.collection import FHIRPathCollection
from fhircraft.fhir.path.engine.additional import Resolve
from fhircraft.fhir.path.engine.core import (
    Element,
    EmptyCollection,
    FHIRPathCollectionItem,
    Invocation,
    Literal,
)
from fhircraft.fhir.path.engine.environment import EnvironmentVariable
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.exceptions import FHIRPathException
from fhircraft.fhir.path.engine.literals import Date, Decimal, Integer, Quantity, String, Time, DateTime
from fhircraft.fhir.path.engine.utility import *
import datetime
from decimal import Decimal as PythonDecimal
import logging

env = FHIRPathEnvironment.empty()

# -------------
# Trace
# -------------


def test_trace__logs_collection_and_returns_input(caplog):
    caplog.set_level(logging.INFO)
    collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item2"),
    ]
    result = Trace("TestTrace").evaluate(FHIRPathCollection(collection), env)
    assert result == collection


def test_trace__string_representation():
    expression = Trace("TestTrace", Element("field"))
    assert str(expression) == "trace('TestTrace', field)"


def test_trace__logs_collection_with_fhirpath(caplog):
    caplog.set_level(logging.INFO)
    collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item2"),
    ]
    result = Trace(EnvironmentVariable("%name")).evaluate(
        FHIRPathCollection(collection),
        FHIRPathEnvironment.from_environmental(name="DynamicTrace"),
    )
    assert result == collection


# -------------
# Today
# -------------


def test_today__returns_current_date():
    result = Today().evaluate(FHIRPathCollection([]), env)
    assert isinstance(result[0], Date)
    assert result[0] == Date(value_date=datetime.datetime.now().date())


def test_today__string_representation():
    expression = Today()
    assert str(expression) == "today()"


# -------------
# Now
# -------------


def test_now_returns_datetime_with_timezone_offset():
    result = Now().evaluate(FHIRPathCollection([]), env)
    assert isinstance(result[0], DateTime)
    assert result[0].hour_shift is not None
    assert result[0].minute_shift is not None


def test_now__string_representation():
    expression = Now()
    assert str(expression) == "now()"


# -------------
# TimeOfDay
# -------------


def test_timeofday__returns_current_time():
    result = TimeOfDay().evaluate(FHIRPathCollection([]), env)
    assert isinstance(result[0], Time)


def test_timeofday__string_representation():
    expression = TimeOfDay()
    assert str(expression) == "timeOfDay()"


# -------------
# DefineVariable
# -------------


def test_definevariable__creates_variable_with_input_singleton_collection():
    collection = FHIRPathCollection.wrap("A")
    env = FHIRPathEnvironment()
    result = DefineVariable("varName").evaluate(collection, env)
    assert env.get("%varName") == ["A"]
    assert result == collection


def test_definevariable__creates_variable_with_input_collection():
    collection = FHIRPathCollection.wrap(["A", "B"])
    env = FHIRPathEnvironment()
    result = DefineVariable("varName").evaluate(collection, env)
    assert env.get("%varName") == ["A", "B"]
    assert result == collection


def test_definevariable__creates_variable_with_projection():
    collection = FHIRPathCollection.wrap("A")
    env = FHIRPathEnvironment()
    projection = Literal("B")
    result = DefineVariable("varName", projection).evaluate(collection, env)
    assert env.get("%varName") == ["B"]
    assert result == collection


def test_definevariable__string_representation():
    expression = DefineVariable("varName")
    assert str(expression) == "defineVariable('varName')"


# -------------
# LowBoundary
# -------------


def test_lowboundary__returns_empty_for_empty_collection():
    collection = []
    result = LowBoundary().evaluate(FHIRPathCollection(collection), env)
    assert result == []


@pytest.mark.parametrize(
    "value,precision,expected",
    [
        (1.587, None, 1.58650000),
        (1.587, 6, 1.586500),
        (1.587, 2, 1.58),
        (1.587, 0, 1),
        (-1.587, None, -1.58750000),
        (-1.587, 6, -1.587500),
        (-1.587, 2, -1.59),
        (-1.587, 0, -2),
        (Decimal("0.0034"), 1, Decimal("0.0")),
        (Decimal("-0.0034"), 1, Decimal("-0.0")),
        (Decimal("-9.96"), 1, Decimal("-10.0")),
        (Integer(10), 0, Decimal("9")),
        (Integer(100), 2, Decimal("99.50")),
        (Decimal("12.500"), 4, Decimal("12.4995")),
        (Decimal("9.5E+2"), 0, Decimal("945")),
        (Decimal("0.0"), None, Decimal("-0.50000000")),
    ],
)
def test_lowboundary__returns_correct_decimal_boundary(value, precision, expected):
    collection = FHIRPathCollection.wrap(value)
    if precision is None:
        result = LowBoundary().evaluate(collection, env)
    else:
        result = LowBoundary(precision).evaluate(collection, env)
    assert result[0] == expected


def test_lowboundary__returns_empty_collection_for_excessive_decimal_precision():
    collection = FHIRPathCollection.wrap(1.587)
    result = LowBoundary(50).evaluate(collection, env)
    assert result == []


@pytest.mark.parametrize(
    "value,precision,expected",
    [
        ("@2014", None, "@2014-01-01T00:00:00.000+14:00"),
        ("@2014", 6, "@2014-01"),
        ("@2014-03", None, "@2014-03-01T00:00:00.000+14:00"),
        ("@2014-03-15", None, "@2014-03-15T00:00:00.000+14:00"),
        ("@2014-03-15T12:34:56", None, "@2014-03-15T12:34:56.000+14:00"),
        ("@2014-03-15T12:34:56.789", None, "@2014-03-15T12:34:56.789+14:00"),
    ],
)
def test_lowboundary__returns_correct_datetime_boundary(value, precision, expected):
    collection = FHIRPathCollection.wrap(DateTime(value))
    if precision is None:
        result = LowBoundary().evaluate(collection, env)
    else:
        result = LowBoundary(precision).evaluate(collection, env)
    assert result[0] == DateTime(expected)


def test_lowboundary__returns_empty_collection_for_excessive_datetime_precision():
    collection = FHIRPathCollection.wrap(DateTime("@2014-03-15T12:34:56"))
    result = LowBoundary(20).evaluate(collection, env)
    assert result == []


@pytest.mark.parametrize(
    "value,precision,expected",
    [
        ("@T12:34", None, "@T12:34:00.000"),
        ("@T12:34:56", None, "@T12:34:56.000"),
        ("@T12:34:56.789", None, "@T12:34:56.789"),
    ],
)
def test_lowboundary__returns_correct_time_boundary(value, precision, expected):
    collection = FHIRPathCollection.wrap(Time(value))
    if precision is None:
        result = LowBoundary().evaluate(collection, env)
    else:
        result = LowBoundary(precision).evaluate(collection, env)
    assert result[0] == Time(expected)


def test_lowboundary__returns_empty_collection_for_excessive_time_precision():
    collection = FHIRPathCollection.wrap(Time("@T12:34:56"))
    result = LowBoundary(20).evaluate(collection, env)
    assert result == []


def test_lowboundary__string_representation():
    expression = LowBoundary()
    assert str(expression) == "lowBoundary()"
    expression_with_precision = LowBoundary(2)
    assert str(expression_with_precision) == "lowBoundary(2)"


# -------------
# HighBoundary
# -------------


def test_highboundary__returns_empty_for_empty_collection():
    collection = []
    result = HighBoundary().evaluate(FHIRPathCollection(collection), env)
    assert result == []


@pytest.mark.parametrize(
    "value,precision,expected",
    [
        (1.587, None, 1.58750000),
        (1.587, 6, 1.587500),
        (1.587, 2, 1.59),
        (1.587, 0, 2),
        (-1.587, None, -1.58650000),
        (-1.587, 6, -1.586500),
        (-1.587, 2, -1.58),
        (-1.587, 0, -1),
        (Decimal("0.0034"), 1, Decimal("0.0")),
        (Decimal("9.95"), 1, Decimal("10.0")),
        (Decimal("0.996"), 1, Decimal("1.0")),
        (Integer(9), 0, Decimal("10")),
        (Decimal("12.500"), 4, Decimal("12.5005")),
        (Decimal("-9.5E+2"), 0, Decimal("-945")),
        (Decimal("0"), 0, Decimal("1")),
    ],
)
def test_highboundary__returns_correct_decimal_boundary(value, precision, expected):
    collection = FHIRPathCollection.wrap(value)
    if precision is None:
        result = HighBoundary().evaluate(collection, env)
    else:
        result = HighBoundary(precision).evaluate(collection, env)
    assert result[0] == expected


def test_highboundary__returns_empty_collection_for_excessive_decimal_precision():
    collection = FHIRPathCollection.wrap(1.587)
    result = HighBoundary(50).evaluate(collection, env)
    assert result == []


@pytest.mark.parametrize(
    "value,precision,expected",
    [
        ("@2014", None, "@2014-12-31T23:59:59.999-12:00"),
        ("@2014", 6, "@2014-12"),
        ("@2014-03", None, "@2014-03-31T23:59:59.999-12:00"),
        ("@2014-03-15", None, "@2014-03-15T23:59:59.999-12:00"),
        ("@2014-03-15T12:34:56", None, "@2014-03-15T12:34:56.999-12:00"),
        ("@2014-03-15T12:34:56.789", None, "@2014-03-15T12:34:56.789-12:00"),
    ],
)
def test_highboundary__returns_correct_datetime_boundary(value, precision, expected):
    collection = FHIRPathCollection.wrap(DateTime(value))
    if precision is None:
        result = HighBoundary().evaluate(collection, env)
    else:
        result = HighBoundary(precision).evaluate(collection, env)
    assert result[0] == DateTime(expected)


def test_highboundary__returns_empty_collection_for_excessive_datetime_precision():
    collection = FHIRPathCollection.wrap(DateTime("@2014-03-15T12:34:56"))
    result = HighBoundary(20).evaluate(collection, env)
    assert result == []


@pytest.mark.parametrize(
    "value,precision,expected",
    [
        ("@T12:34", None, "@T12:34:59.999"),
        ("@T12:34:56", None, "@T12:34:56.999"),
        ("@T12:34:56.789", None, "@T12:34:56.789"),
    ],
)
def test_highboundary__returns_correct_time_boundary(value, precision, expected):
    collection = FHIRPathCollection.wrap(Time(value))
    if precision is None:
        result = HighBoundary().evaluate(collection, env)
    else:
        result = HighBoundary(precision).evaluate(collection, env)
    assert result[0] == Time(expected)


def test_highboundary__returns_empty_collection_for_excessive_time_precision():
    collection = FHIRPathCollection.wrap(Time("@T12:34:56"))
    result = HighBoundary(20).evaluate(collection, env)
    assert result == []


def test_highboundary__string_representation():
    expression = HighBoundary()
    assert str(expression) == "highBoundary()"
    expression_with_precision = HighBoundary(2)
    assert str(expression_with_precision) == "highBoundary(2)"


# -------------
# Precision
# -------------


def test_precision__returns_empty_for_empty_collection():
    result = Precision().evaluate(FHIRPathCollection(), env)
    assert result == []


def test_precision__raises_for_multiple_items():
    collection = FHIRPathCollection.wrap([Decimal("1.5"), Decimal("2.5")])
    with pytest.raises(FHIRPathException):
        Precision().evaluate(collection, env)


@pytest.mark.parametrize(
    "value,expected",
    [
        (Decimal("1.58700"), 5),
        (Decimal("1.587"), 3),
        (Decimal("-0.10"), 2),
        (Decimal("12"), 0),
        (Integer(5), 0),
    ],
)
def test_precision__returns_decimal_digits_after_decimal_point(value, expected):
    result = Precision().evaluate(FHIRPathCollection.wrap(value), env)
    assert result == [expected]


@pytest.mark.parametrize(
    "value,expected",
    [
        (Date("@2014"), 4),
        (Date("@2014-01"), 6),
        (Date("@2014-01-05"), 8),
        (DateTime("@2014T"), 4),
        (DateTime("@2014-01-05T"), 8),
        (DateTime("@2014-01-05T10"), 10),
        (DateTime("@2014-01-05T10:30"), 12),
        (DateTime("@2014-01-05T10:30:00"), 14),
        (DateTime("@2014-01-05T10:30:00.0"), 15),
        (DateTime("@2014-01-05T10:30:00.000"), 17),
        (DateTime("@2014-01-05T10:30:00.000Z"), 17),
        (DateTime("@2014-01-05T10:30:00.123456"), 17),
        (Time("@T10"), 2),
        (Time("@T10:30"), 4),
        (Time("@T10:30:00"), 6),
        (Time("@T10:30:00.000"), 9),
    ],
)
def test_precision__returns_temporal_digits_of_precision(value, expected):
    result = Precision().evaluate(FHIRPathCollection.wrap(value), env)
    assert result == [expected]


@pytest.mark.parametrize(
    "value,expected",
    [
        (DateTime(value_datetime=datetime.datetime(2014, 1, 5, 10, 30)), 14),
        (DateTime(value_datetime=datetime.datetime(2014, 1, 5, 10, 30, 0, 5000)), 17),
        (Time(value_time=datetime.time(10, 30)), 6),
        (Time(value_time=datetime.time(10, 30, 0, 5000)), 9),
    ],
)
def test_precision__counts_python_microseconds_as_milliseconds(value, expected):
    result = Precision().evaluate(FHIRPathCollection.wrap(value), env)
    assert result == [expected]


@pytest.mark.parametrize(
    "boundary,value,expected",
    [
        (LowBoundary(), DateTime("@2014-01-05T10:30"), 17),
        (HighBoundary(), Time("@T10:30"), 9),
        (LowBoundary(14), DateTime("@2014-01-05T10:30:00.123"), 14),
        (HighBoundary(10), DateTime("@2014-01-05T10:30:00.123"), 10),
    ],
)
def test_precision__matches_boundary_precision(boundary, value, expected):
    bound = boundary.evaluate(FHIRPathCollection.wrap(value), env)
    result = Precision().evaluate(bound, env)
    assert result == [expected]


def test_precision__string_representation():
    assert str(Precision()) == "precision()"


# -------------
# Pathname
# -------------


@pytest.fixture
def observation():
    return {
        "resourceType": "Observation",
        "status": "final",
        "code": {"coding": [{"code": "a"}, {"code": "b"}]},
        "contained": [
            {"resourceType": "Patient", "id": "p1", "name": [{"given": ["A", "B"]}]}
        ],
        "subject": {"reference": "#p1"},
    }


@pytest.fixture
def coding_codes():
    return Invocation(Invocation(Element("code"), Element("coding")), Element("code"))


def test_pathname__returns_empty_for_empty_collection():
    result = Pathname().evaluate(FHIRPathCollection(), env)
    assert result == []


def test_pathname__indexes_every_element_by_default(observation, coding_codes):
    result = Invocation(coding_codes, Pathname()).values(observation)
    assert result == [
        "Observation.code[0].coding[0].code[0]",
        "Observation.code[0].coding[1].code[0]",
    ]


def test_pathname__short_indexes_only_list_elements(observation, coding_codes):
    result = Invocation(coding_codes, Pathname(True)).values(observation)
    assert result == [
        "Observation.code.coding[0].code",
        "Observation.code.coding[1].code",
    ]


def test_pathname__accepts_short_as_expression(observation, coding_codes):
    result = Invocation(coding_codes, Pathname(Literal(True))).values(observation)
    assert result[0] == "Observation.code.coding[0].code"


def test_pathname__returns_strings(observation, coding_codes):
    result = Invocation(coding_codes, Pathname()).values(observation)
    assert all(isinstance(path, String) for path in result)


def test_pathname__returns_resource_name_for_input_resource(observation):
    result = Pathname().values(observation)
    assert result == ["Observation"]


def test_pathname__excludes_computed_items():
    items = FHIRPathCollection([FHIRPathCollectionItem(value="computed")])
    assert Pathname().evaluate(items, env) == []


def test_pathname__excludes_items_outside_input_resource(observation):
    other = {"resourceType": "Patient", "name": [{"family": "Doe"}]}
    expression = Invocation(EnvironmentVariable("%other"), Element("name"))
    result = Invocation(expression, Pathname()).values(
        observation, FHIRPathEnvironment.from_environmental(other=other)
    )
    assert result == []


def test_pathname__follows_resolve_into_contained_resources(observation):
    expression = Invocation(
        Invocation(Invocation(Element("subject"), Resolve()), Element("name")),
        Element("given"),
    )
    result = Invocation(expression, Pathname()).values(observation)
    assert result == [
        "Observation.contained[0].name[0].given[0]",
        "Observation.contained[0].name[0].given[1]",
    ]


def test_pathname__string_representation():
    assert str(Pathname()) == "pathname()"


# -------------
# Date/DateTime/Time component extraction
# -------------


@pytest.mark.parametrize(
    "function,value,expected",
    [
        (YearOf(), DateTime("@2014-01-05T10:30:00.000"), 2014),
        (YearOf(), Date("@2014"), 2014),
        (MonthOf(), DateTime("@2014-01-05T10:30:00.000"), 1),
        (MonthOf(), Date("@2014-03"), 3),
        (DayOf(), DateTime("@2014-01-05T10:30:00.000"), 5),
        (DayOf(), Date("@2014-03-07"), 7),
        (HourOf(), DateTime("@2012-01-01T03:30:40.002-07:00"), 3),
        (HourOf(), DateTime("@2012-01-01T16:30:40.002-07:00"), 16),
        (HourOf(), Time("@T10:30"), 10),
        (MinuteOf(), DateTime("@2012-01-01T12:30:40.002-07:00"), 30),
        (MinuteOf(), Time("@T10:45"), 45),
        (SecondOf(), DateTime("@2012-01-01T12:30:40.002-07:00"), 40),
        (SecondOf(), Time("@T10:45:12.9"), 12),
        (MillisecondOf(), DateTime("@2012-01-01T12:30:00.002-07:00"), 2),
        (MillisecondOf(), Time("@T10:30:05.5"), 500),
    ],
)
def test_component_of__returns_integer_component(function, value, expected):
    result = function.evaluate(FHIRPathCollection.wrap(value), env)
    assert result == [expected]
    assert isinstance(result[0], Integer)


@pytest.mark.parametrize(
    "function,value",
    [
        (MonthOf(), Date("@2012")),
        (DayOf(), DateTime("@2012-01T")),
        (HourOf(), DateTime("@2012-01-01T")),
        (MinuteOf(), Time("@T10")),
        (SecondOf(), DateTime("@2012-01-01T10:30")),
        (MillisecondOf(), Time("@T10:30:05")),
        (TimezoneOffsetOf(), DateTime("@2012-01-01T12:30")),
        (TimeOf(), DateTime("@2012-01-01T")),
    ],
)
def test_component_of__returns_empty_for_missing_component(function, value):
    assert function.evaluate(FHIRPathCollection.wrap(value), env) == []


@pytest.mark.parametrize(
    "function,value",
    [
        (YearOf(), Time("@T10:30")),
        (DateOf(), Time("@T10:30")),
        (HourOf(), Integer(1)),
        (TimeOf(), Time("@T10:30")),
        (TimezoneOffsetOf(), Time("@T10:30")),
        (MonthOf(), "not-a-date"),
    ],
)
def test_component_of__returns_empty_for_unsupported_type(function, value):
    assert function.evaluate(FHIRPathCollection.wrap(value), env) == []


@pytest.mark.parametrize(
    "function",
    [YearOf(), HourOf(), MillisecondOf(), TimezoneOffsetOf(), DateOf(), TimeOf()],
)
def test_component_of__returns_empty_for_empty_collection(function):
    assert function.evaluate(FHIRPathCollection(), env) == []


def test_component_of__raises_for_multiple_items():
    collection = FHIRPathCollection.wrap([Date("@2014"), Date("@2015")])
    with pytest.raises(FHIRPathException):
        YearOf().evaluate(collection, env)


def test_component_of__converts_strings_implicitly():
    result = MonthOf().evaluate(FHIRPathCollection.wrap("2014-03-07"), env)
    assert result == [3]


@pytest.mark.parametrize(
    "value,expected",
    [
        (DateTime("@2012-01-01T12:30:00.000-07:00"), PythonDecimal("-7.0")),
        (DateTime("@2012-01-01T12:30:00.000+08:45"), PythonDecimal("8.75")),
        (DateTime("@2012-01-01T12:30:00.000-07:30"), PythonDecimal("-7.5")),
        (DateTime("@2012-01-01T12:30:00Z"), PythonDecimal("0.0")),
    ],
)
def test_timezone_offset_of__returns_offset_in_hours(value, expected):
    result = TimezoneOffsetOf().evaluate(FHIRPathCollection.wrap(value), env)
    assert result == [expected]
    assert isinstance(result[0], Decimal)


@pytest.mark.parametrize(
    "value,expected",
    [
        (DateTime("@2012-01-01T12:30:00.000-07:00"), Date("@2012-01-01")),
        (DateTime("@2012-01T"), Date("@2012-01")),
        (Date("@2012"), Date("@2012")),
    ],
)
def test_date_of__returns_date_to_input_precision(value, expected):
    result = DateOf().evaluate(FHIRPathCollection.wrap(value), env)
    assert result == [expected]
    assert (result[0].month, result[0].day) == (expected.month, expected.day)


def test_time_of__returns_time_without_timezone():
    value = DateTime("@2012-01-01T12:30:00.000-07:00")
    result = TimeOf().evaluate(FHIRPathCollection.wrap(value), env)
    assert result == [Time("@T12:30:00.000")]
    assert (result[0].hour_shift, result[0].fraction_digits) == (None, 3)


@pytest.mark.parametrize(
    "function,expected",
    [
        (YearOf(), "yearOf()"),
        (MillisecondOf(), "millisecondOf()"),
        (TimezoneOffsetOf(), "timezoneOffsetOf()"),
        (DateOf(), "dateOf()"),
        (TimeOf(), "timeOf()"),
    ],
)
def test_component_of__string_representation(function, expected):
    assert str(function) == expected


# -------------
# LowBoundary / HighBoundary
# -------------


@pytest.mark.parametrize(
    "boundary,value,expected",
    [
        (LowBoundary(), Decimal("1.587"), "1.58650000"),
        (HighBoundary(), Decimal("1.587"), "1.58750000"),
        (LowBoundary(2), Integer(120), "119.50"),
        (HighBoundary(0), Decimal("9.5E+2"), "955"),
    ],
)
def test_boundary__returns_decimal_with_requested_digits(boundary, value, expected):
    result = boundary.evaluate(FHIRPathCollection.wrap(value), env)
    assert isinstance(result[0], Decimal)
    assert str(result[0]) == expected


@pytest.mark.parametrize(
    "boundary,expected",
    [(LowBoundary(2), Decimal("2.05")), (HighBoundary(2), Decimal("2.15"))],
)
def test_boundary__bounds_quantity_value_and_keeps_unit(boundary, expected):
    result = boundary.evaluate(FHIRPathCollection.wrap(Quantity(Decimal("2.1"), "cm")), env)
    assert (result[0].value, result[0].unit) == (expected, "cm")


@pytest.mark.parametrize("boundary", [LowBoundary, HighBoundary])
@pytest.mark.parametrize("precision", [-1, 29, 999999999])
def test_boundary__returns_empty_for_unsupported_decimal_precision(boundary, precision):
    for value in (Decimal("1.5"), Quantity(Decimal("1.5"), "kg")):
        assert boundary(precision).evaluate(FHIRPathCollection.wrap(value), env) == []


@pytest.mark.parametrize("boundary", [LowBoundary, HighBoundary])
@pytest.mark.parametrize("value", [float("inf"), float("-inf")])
def test_boundary__returns_empty_for_huge_decimals(boundary, value):
    assert boundary().evaluate(FHIRPathCollection.wrap(value), env) == []


@pytest.mark.parametrize(
    "boundary,value,expected",
    [
        (LowBoundary(17), "@2014-01-01T08", "@2014-01-01T08:00:00.000+14:00"),
        (HighBoundary(17), "@2014-01-01T08:05", "@2014-01-01T08:05:59.999-12:00"),
        (LowBoundary(17), "@2014-01-01T08:05+08:00", "@2014-01-01T08:05:00.000+08:00"),
        (HighBoundary(17), "@2014-01-01T08:05-05:00", "@2014-01-01T08:05:59.999-05:00"),
    ],
)
def test_boundary__assigns_extreme_timezone_to_datetime_without_one(
    boundary, value, expected
):
    result = boundary.evaluate(FHIRPathCollection.wrap(DateTime(value)), env)
    assert result == [DateTime(expected)]
    assert (result[0].hour_shift, result[0].minute_shift) == (
        DateTime(expected).hour_shift,
        DateTime(expected).minute_shift,
    )


@pytest.mark.parametrize("boundary", [LowBoundary(8), HighBoundary(8)])
def test_boundary__drops_timezone_at_date_precision(boundary):
    value = DateTime("@2014-01-01T08:05+08:00")
    result = boundary.evaluate(FHIRPathCollection.wrap(value), env)
    assert (result[0].hour, result[0].hour_shift, result[0].minute_shift) == (None, None, None)
