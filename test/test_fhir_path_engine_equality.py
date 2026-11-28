from fhircraft.fhir.path.collection import FHIRPathCollection
from collections import namedtuple

import pytest

from fhircraft.fhir.path.engine.additional import GetValue
from fhircraft.fhir.path.engine.core import *
from fhircraft.fhir.path.engine.equality import *
from fhircraft.fhir.path.engine.literals import *
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.resources.datatypes.R4.primitive import (
    String as FHIRString,
    Integer as FHIRInteger,
    Boolean as FHIRBoolean,
    Decimal as FHIRDecimal,
)

env = FHIRPathEnvironment.empty()

# -------------
# Equals
# -------------

equals_boolean_logic_cases = (
    ("ABC", "ABC", True),
    ("ABC", "DEF", False),
    ("ABC", "abc", False),
    ("ABC", "def", False),
    (123, 123, True),
    (123, 456, False),
    (1.23, 1.23, True),
    (1.23, 4.56, False),
    (True, True, True),
    (False, False, True),
    (False, True, False),
    (Date("@2012"), Date("@2012"), True),
    (Date("@2012"), Date("@2013"), False),
    (Date("@2012-01"), Date("@2012"), []),
    (DateTime("@2012-01-01T10:30"), DateTime("@2012-01-01T10:30"), True),
    (DateTime("@2012-01-01T10:30"), DateTime("@2012-01-01T10:31"), False),
    (DateTime("@2012-01-01T10:30:12.312"), DateTime("@2012-01-01T10:30"), []),
    ("1 year", "1 year", True),
    ("1 cm", "1 m", False),
    ("ABC", None, []),
    (None, "ABC", []),
    # FHIR primitive class instances
    (FHIRString(value="ABC"), FHIRString(value="ABC"), True),
    (FHIRString(value="ABC"), FHIRString(value="DEF"), False),
    (FHIRInteger(value=123), FHIRInteger(value=123), True),
    (FHIRInteger(value=123), FHIRInteger(value=456), False),
    (FHIRDecimal(value=1.23), FHIRDecimal(value=1.23), True),
    (FHIRBoolean(value=True), FHIRBoolean(value=True), True),
    (FHIRBoolean(value=False), FHIRBoolean(value=True), False),
)


@pytest.mark.parametrize("left, right, expected", equals_boolean_logic_cases)
def test_equals_returns_correct_boolean(left, right, expected):
    result = Equals(
        FHIRPathCollection(
            [FHIRPathCollectionItem(value=left)] if left is not None else []
        ),
        FHIRPathCollection(
            [FHIRPathCollectionItem(value=right)] if right is not None else []
        ),
    ).evaluate(FHIRPathCollection([]), env)
    if isinstance(expected, bool):
        expected = [FHIRPathCollectionItem(value=expected)]
    assert result == expected


def test_equals_string_representation():
    expression = Equals(Element("left"), Element("right"))
    assert str(expression) == "left = right"


@pytest.mark.parametrize("left, right, expected", equals_boolean_logic_cases)
def test_notequals_returns_correct_boolean(left, right, expected):
    result = NotEquals(
        FHIRPathCollection(
            [FHIRPathCollectionItem(value=left)] if left is not None else []
        ),
        FHIRPathCollection(
            [FHIRPathCollectionItem(value=right)] if right is not None else []
        ),
    ).evaluate(FHIRPathCollection([]), env)
    if isinstance(expected, bool):
        expected = [FHIRPathCollectionItem(value=not expected)]

    assert result == expected


def test_notequals_string_representation():
    expression = NotEquals(Element("left"), Element("right"))
    assert str(expression) == "left != right"


# -------------
# Equivalent
# -------------

equivalent_boolean_logic_cases = (
    ("ABC", "ABC", True),
    ("ABC", "DEF", False),
    ("ABC", "abc", True),
    ("ABC def", "abc def", True),
    ("ABC   def", "abc def", True),
    ("ABC       def", "abc  def", True),
    ("ABC", "def", False),
    (123, 123, True),
    (123, 456, False),
    (1.23, 1.23, True),
    (1.23, 1.23123, True),
    (1.23, 4.56, False),
    (1.23, 1.25123, False),
    (True, True, True),
    (False, False, True),
    (False, True, False),
    (Date("@2012"), Date("@2012"), True),
    (Date("@2012"), Date("@2013"), False),
    (Date("@2012-01"), Date("@2012"), False),
    (DateTime("@2012-01-01T10:30"), DateTime("@2012-01-01T10:30"), True),
    (DateTime("@2012-01-01T10:30"), DateTime("@2012-01-01T10:31"), False),
    (DateTime("@2012-01-01T10:30:31"), DateTime("@2012-01-01T10:30"), False),
    (DateTime("@2012-01-01T10:30:31.0"), DateTime("@2012-01-01T10:30:31"), True),
    (DateTime("@2012-01-01T10:30:31.1"), DateTime("@2012-01-01T10:30:31"), False),
    ("1 year", "1 year", True),
    ("1 cm", "1 m", False),
    ("ABC", None, False),
    (None, "ABC", False),
    (None, None, True),
    (dict(a=1, b=2), dict(b=2, a=1), True),
    (dict(a=1, b=2, id="123"), dict(b=2, a=1, id="456"), True),
    (dict(a=1, b=2, c=3), dict(b=2, a=1, id="456"), False),
    # FHIR primitive class instances (equivalent is case-insensitive for strings)
    (FHIRString(value="ABC"), FHIRString(value="abc"), True),
    (FHIRString(value="ABC"), FHIRString(value="DEF"), False),
    (FHIRInteger(value=123), FHIRInteger(value=123), True),
    (FHIRDecimal(value=1.23), FHIRDecimal(value=1.23), True),
    (FHIRBoolean(value=True), FHIRBoolean(value=True), True),
    (FHIRBoolean(value=False), FHIRBoolean(value=True), False),
)


@pytest.mark.parametrize("left, right, expected", equivalent_boolean_logic_cases)
def test_equivalent_returns_correct_boolean(left, right, expected):
    result = Equivalent(
        FHIRPathCollection(
            [FHIRPathCollectionItem(value=left)] if left is not None else []
        ),
        FHIRPathCollection(
            [FHIRPathCollectionItem(value=right)] if right is not None else []
        ),
    ).evaluate(FHIRPathCollection([]), env)
    assert result == [expected]


def test_equivalent_string_representation():
    expression = Equivalent(Element("left"), Element("right"))
    assert str(expression) == "left ~ right"


@pytest.mark.parametrize("left, right, expected", equivalent_boolean_logic_cases)
def test_notequivalent_returns_correct_boolean(left, right, expected):
    result = NotEquivalent(
        FHIRPathCollection(
            [FHIRPathCollectionItem(value=left)] if left is not None else []
        ),
        FHIRPathCollection(
            [FHIRPathCollectionItem(value=right)] if right is not None else []
        ),
    ).evaluate(FHIRPathCollection([]), env)
    assert result != [FHIRPathCollectionItem(value=expected)]


def test_notequivalent_string_representation():
    expression = NotEquivalent(Element("left"), Element("right"))
    assert str(expression) == "left !~ right"
