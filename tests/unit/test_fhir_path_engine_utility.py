import pytest

from fhircraft.fhir.path.collection import FHIRPathCollection
from fhircraft.fhir.path.engine.core import (
    Element,
    EmptyCollection,
    FHIRPathCollectionItem,
    Literal,
)
from fhircraft.fhir.path.engine.environment import EnvironmentVariable
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.path.engine.literals import Date, Time, DateTime
from fhircraft.fhir.path.engine.utility import *
import datetime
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
        ("@2014", None, "@2014-01-01T00:00:00.000"),
        ("@2014", 6, "@2014-01"),
        ("@2014-03", None, "@2014-03-01T00:00:00.000"),
        ("@2014-03-15", None, "@2014-03-15T00:00:00.000"),
        ("@2014-03-15T12:34:56", None, "@2014-03-15T12:34:56.000"),
        ("@2014-03-15T12:34:56.789", None, "@2014-03-15T12:34:56.789"),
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
        ("@2014", None, "@2014-12-31T23:59:59.999"),
        ("@2014", 6, "@2014-12"),
        ("@2014-03", None, "@2014-03-31T23:59:59.999"),
        ("@2014-03-15", None, "@2014-03-15T23:59:59.999"),
        ("@2014-03-15T12:34:56", None, "@2014-03-15T12:34:56.999"),
        ("@2014-03-15T12:34:56.789", None, "@2014-03-15T12:34:56.789"),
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
