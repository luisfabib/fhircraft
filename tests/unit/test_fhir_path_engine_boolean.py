from fhircraft.fhir.path.collection import FHIRPathCollection
from collections import namedtuple

import pytest

from fhircraft.fhir.path.engine.additional import GetValue
from fhircraft.fhir.path.engine.boolean import *
from fhircraft.fhir.path.engine.core import *
from fhircraft.fhir.path.engine.literals import Boolean as FHIRPathBoolean
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.resources.datatypes.R4.primitive import Boolean

env = FHIRPathEnvironment()


@pytest.mark.parametrize("value", [False, True])
def test_boolean_literal_evaluates_to_native_boolean(value):
    result = Literal(FHIRPathBoolean(value)).evaluate(FHIRPathCollection(), env)
    assert result == [value]
    assert result[0] is value


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("true xor false", [True]),
        ("false and {}", [False]),
        ("true or {}", [True]),
        ("false implies {}", [True]),
        ("true ~ true", [True]),
        ("false.not()", [True]),
        ("(0).not() = false", [True]),
    ],
)
def test_parsed_boolean_expressions(expression, expected):
    from fhircraft.fhir.path.parser import FHIRPathParser

    parsed = FHIRPathParser().parse(expression)
    assert parsed.evaluate(FHIRPathCollection(), env) == expected


# -------------
# And
# -------------

and_boolean_logic_cases = (
    (True, True, True),
    (True, False, False),
    (True, None, []),
    (False, True, False),
    (False, False, False),
    (False, None, False),
    (None, True, []),
    (None, False, False),
    (None, None, []),
    (Boolean(value=True), True, True),
    (True, Boolean(value=False), False),
    (Boolean(value=True), Boolean(value=False), False),
)


@pytest.mark.parametrize("left, right, expected", and_boolean_logic_cases)
def test_and__returns_correct_logic_boolean(left, right, expected):
    result = And(
        Literal(left) if left is not None else EmptyCollection(),
        Literal(right) if right is not None else EmptyCollection(),
    ).evaluate(FHIRPathCollection([]), env)
    result = result[0] if len(result) == 1 else result
    assert result == expected


@pytest.mark.parametrize(
    "operator, left, right, expected",
    [
        (And, True, "foo", True),
        (And, "foo", False, False),
        (Or, False, 1, True),
        (Xor, True, "foo", False),
        (Implies, "foo", False, False),
    ],
)
def test_logical_operator__evaluates_non_boolean_singleton_as_true(
    operator, left, right, expected
):
    result = operator(Literal(left), Literal(right)).evaluate(
        FHIRPathCollection([]), env
    )
    assert result == [expected]


def test_and__string_representation():
    expression = And(Element("left"), Element("right"))
    assert str(expression) == "left and right"


# -------------
# Or
# -------------

or_boolean_logic_cases = (
    (True, True, True),
    (True, False, True),
    (True, None, True),
    (False, True, True),
    (False, False, False),
    (False, None, []),
    (None, True, True),
    (None, False, []),
    (None, None, []),
    (Boolean(value=True), True, True),
    (True, Boolean(value=False), True),
    (Boolean(value=True), Boolean(value=False), True),
)


@pytest.mark.parametrize("left, right, expected", or_boolean_logic_cases)
def test_or__returns_correct_logic_boolean(left, right, expected):
    result = Or(
        Literal(left) if left is not None else EmptyCollection(),
        Literal(right) if right is not None else EmptyCollection(),
    ).evaluate(FHIRPathCollection([]), env)
    result = result[0] if len(result) == 1 else result
    assert result == expected


def test_or__string_representation():
    expression = Or(Element("left"), Element("right"))
    assert str(expression) == "left or right"


# -------------
# Xor
# -------------

xor_boolean_logic_cases = (
    (True, True, False),
    (True, False, True),
    (True, None, []),
    (False, True, True),
    (False, False, False),
    (False, None, []),
    (None, True, []),
    (None, False, []),
    (None, None, []),
    (Boolean(value=True), True, False),
    (True, Boolean(value=False), True),
    (Boolean(value=True), Boolean(value=False), True),
)


@pytest.mark.parametrize("left, right, expected", xor_boolean_logic_cases)
def test_xor_returns_correct_logic_boolean(left, right, expected):
    result = Xor(
        Literal(left) if left is not None else EmptyCollection(),
        Literal(right) if right is not None else EmptyCollection(),
    ).evaluate(FHIRPathCollection([]), env)
    result = result[0] if len(result) == 1 else result
    assert result == expected


def test_xor__string_representation():
    expression = Xor(Element("left"), Element("right"))
    assert str(expression) == "left xor right"


# -------------
# Implies
# -------------

implies_boolean_logic_cases = (
    (True, True, True),
    (True, False, False),
    (True, None, []),
    (False, True, True),
    (False, False, True),
    (False, None, True),
    (None, True, True),
    (None, False, []),
    (None, None, []),
    (Boolean(value=True), True, True),
    (True, Boolean(value=False), False),
    (Boolean(value=True), Boolean(value=False), False),
)


@pytest.mark.parametrize("left, right, expected", implies_boolean_logic_cases)
def test_implies__returns_correct_logic_boolean(left, right, expected):
    result = Implies(
        Literal(left) if left is not None else EmptyCollection(),
        Literal(right) if right is not None else EmptyCollection(),
    ).evaluate(FHIRPathCollection([]), env)
    result = result[0] if len(result) == 1 else result
    assert result == expected


def test_implies__string_representation():
    expression = Implies(Element("left"), Element("right"))
    assert str(expression) == "left implies right"


# -------------
# Not
# -------------

not_boolean_logic_cases = (
    (True, False),
    (False, True),
    (Boolean(value=True), False),
    (Boolean(value=False), True),
)


@pytest.mark.parametrize("value, expected", not_boolean_logic_cases)
def test_not__returns_correct_logic_boolean(value, expected):
    result = Not().evaluate(
        FHIRPathCollection([FHIRPathCollectionItem(value=value)]), env
    )
    result = result[0] if len(result) == 1 else result
    assert result == expected


@pytest.mark.parametrize("value", [0, 1, "", "a", 0.0])
def test_not__single_non_boolean_item_evaluates_as_true(value):
    result = Not().evaluate(FHIRPathCollection([value]), env)
    assert result == [False]


def test_not__empty_returns_empty_collection():
    collection = FHIRPathCollection()
    result = Not().evaluate(collection, env)
    assert result == FHIRPathCollection()


def test_not__string_representation():
    expression = Not()
    assert str(expression) == "not()"
