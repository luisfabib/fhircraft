from fhircraft.fhir.path.collection import FHIRPathCollection
from collections import namedtuple
from datetime import date
from decimal import Decimal as PythonDecimal

import pytest

from fhircraft.exceptions import FHIRPathTypeError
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
from fhircraft.fhir.resources.datatypes.R4.complex.quantity import (
    Quantity as FHIRQuantity,
)

env = FHIRPathEnvironment.empty()


@pytest.mark.parametrize(
    "left,right",
    [
        (1, Decimal(1)),
        (Long(1), Integer(1)),
        (FHIRInteger(value=1), Decimal(1)),
        (FHIRDecimal(value=1), 1),
        (Quantity(1, "1"), 1),
        (
            FHIRQuantity(value=1, system="http://unitsofmeasure.org", code="m"),
            Quantity(100, "cm"),
        ),
        ("2024-02-03", Date("@2024-02-03")),
        (date(2024, 2, 3), DateTime("@2024-02-03T")),
        ("12:30", Time("@T12:30")),
    ],
)
@pytest.mark.parametrize("op", [Equals, NotEquals, Equivalent, NotEquivalent])
@pytest.mark.parametrize("reverse", [False, True])
def test_equality_operators_convert_operands(left, right, op, reverse):
    if reverse:
        left, right = right, left
    expected = op in (Equals, Equivalent)
    assert op(Literal(left), Literal(right)).evaluate(FHIRPathCollection(), env) == [
        expected
    ]


@pytest.mark.parametrize("op", [Equals, NotEquals, Equivalent, NotEquivalent])
def test_equality_operators_compare_converted_collection_items(op):
    left = FHIRPathCollection([Integer(1), "2024-02-03"])
    right = FHIRPathCollection([Decimal(1), Date("@2024-02-03")])
    expected = op in (Equals, Equivalent)
    assert op(left, right).evaluate(FHIRPathCollection(), env) == [expected]


def test_equivalence_matches_heterogeneous_collections_unordered():
    left = FHIRPathCollection([1, "A"])
    right = FHIRPathCollection(["a", Decimal(1)])
    assert Equivalent(left, right).evaluate(FHIRPathCollection(), env) == [True]


def test_equivalence_skips_invalid_temporal_candidate_when_other_items_match():
    left = FHIRPathCollection([Date("@2024"), "text"])
    right = FHIRPathCollection(["text", Date("@2024")])
    assert Equivalent(left, right).evaluate(FHIRPathCollection(), env) == [True]


def test_equivalence_skips_incompatible_units_when_other_items_match():
    left = FHIRPathCollection([Quantity(1, "m"), Quantity(1, "s")])
    right = FHIRPathCollection([Quantity(1, "s"), Quantity(1, "m")])
    assert Equivalent(left, right).evaluate(FHIRPathCollection(), env) == [True]


def test_equivalence_finds_non_greedy_collection_match():
    left = FHIRPathCollection([1.0, 1.4])
    right = FHIRPathCollection([1.4, 1.2])
    assert Equivalent(left, right).evaluate(FHIRPathCollection(), env) == [True]


@pytest.mark.parametrize("op", [Equals, NotEquals, Equivalent, NotEquivalent])
def test_equality_incompatible_types_do_not_compare_as_python_values(op):
    expected = op in (NotEquals, NotEquivalent)
    assert op(Literal(True), Literal(1)).evaluate(FHIRPathCollection(), env) == [expected]


@pytest.mark.parametrize("op", [Equals, NotEquals])
def test_equality_incompatible_quantity_units_returns_empty(op):
    left, right = Quantity(1, "m"), Quantity(1, "s")
    assert op(Literal(left), Literal(right)).evaluate(FHIRPathCollection(), env) == []


@pytest.mark.parametrize("op", [Equals, NotEquals])
@pytest.mark.parametrize(
    "left, right",
    [
        (Quantity(1, "year"), Quantity(1, "a")),
        (Quantity(1, "a"), Quantity(1, "years")),
        (Quantity(1, "month"), Quantity(1, "mo")),
        (Quantity(1, "week"), Quantity(1, "a")),
    ],
)
def test_equality__calendar_and_ucum_durations_above_weeks_return_empty(op, left, right):
    assert op(Literal(left), Literal(right)).evaluate(FHIRPathCollection(), env) == []


@pytest.mark.parametrize(
    "left, right",
    [
        (Quantity(1, "week"), Quantity(1, "wk")),
        (Quantity(1, "day"), Quantity(1, "d")),
        (Quantity(1, "second"), Quantity(1, "s")),
        (Quantity(1, "year"), Quantity(12, "months")),
    ],
)
def test_equals__calendar_durations_up_to_weeks_equal_ucum_durations(left, right):
    assert Equals(Literal(left), Literal(right)).evaluate(FHIRPathCollection(), env) == [
        True
    ]


@pytest.mark.parametrize("op, expected", [(Equivalent, True), (NotEquivalent, False)])
@pytest.mark.parametrize(
    "left, right",
    [
        (Quantity(1, "year"), Quantity(1, "a")),
        (Quantity(2, "years"), Quantity(2, "a")),
        (Quantity(1, "month"), Quantity(1, "mo")),
    ],
)
def test_equivalent__calendar_durations_match_ucum_durations(op, expected, left, right):
    assert op(Literal(left), Literal(right)).evaluate(FHIRPathCollection(), env) == [
        expected
    ]


@pytest.mark.parametrize("op, expected", [(Equivalent, False), (NotEquivalent, True)])
@pytest.mark.parametrize(
    "left, right",
    [
        (Quantity(1, "m"), Quantity(1, "s")),
        (Quantity(1, "x"), Quantity(1, "year")),
        (Quantity(1, "year"), Quantity(1, "kg")),
        (Quantity(1, "tablets", coded=False), Quantity(1, None, coded=False)),
    ],
)
def test_equivalent__incompatible_quantity_units_are_not_equivalent(
    op, expected, left, right
):
    assert op(Literal(left), Literal(right)).evaluate(FHIRPathCollection(), env) == [
        expected
    ]


@pytest.mark.parametrize(
    "left, right, expected",
    [
        (Quantity(4, "g"), Quantity(4040, "mg"), True),
        (Quantity(4040, "mg"), Quantity(4, "g"), True),
        (Quantity(PythonDecimal("4.1"), "g"), Quantity(4400, "mg"), False),
        (Quantity(PythonDecimal("4.04"), "g"), Quantity(4040, "mg"), True),
        (Quantity(PythonDecimal("4.04"), "g"), Quantity(4050, "mg"), False),
        (Quantity(1, "[in_i]"), Quantity(PythonDecimal("2.54"), "cm"), True),
        (Quantity(PythonDecimal("1.2"), "g"), Quantity(PythonDecimal("1.23"), "g"), True),
    ],
)
def test_equivalent__quantities_are_compared_at_the_least_precise_precision(
    left, right, expected
):
    result = Equivalent(Literal(left), Literal(right)).evaluate(
        FHIRPathCollection(), env
    )
    assert result == [expected]


@pytest.mark.parametrize(
    "left, right, expected",
    [
        (PythonDecimal("1E+999999999"), 1, False),
        (PythonDecimal("1E+999999999"), PythonDecimal("1E+999999999"), True),
        (PythonDecimal("1E-999999999"), 0, True),
    ],
)
def test_equivalent__decimals_with_large_exponents(left, right, expected):
    result = Equivalent(Literal(left), Literal(right)).evaluate(
        FHIRPathCollection(), env
    )
    assert result == [expected]


def test_equals__decimal_beyond_decimal_range_is_compared():
    result = Equals(Literal(PythonDecimal("1E+999999999")), Literal(1)).evaluate(
        FHIRPathCollection(), env
    )
    assert result == [False]


def test_equals__infinite_quantity_amount_in_other_units_returns_empty_collection():
    left = Quantity(float("inf"), "kg")
    result = Equals(Literal(left), Literal(Quantity(1, "g"))).evaluate(
        FHIRPathCollection(), env
    )
    assert result == FHIRPathCollection()


@pytest.mark.parametrize("op", [Equals, NotEquals, Equivalent, NotEquivalent])
def test_equality_rejects_invalid_temporal_string(op):
    with pytest.raises(FHIRPathTypeError):
        op(Literal("2024-02-30"), Literal(Date("@2024-02-29"))).evaluate(
            FHIRPathCollection(), env
        )


@pytest.mark.parametrize("op, expected", [(Equals, False), (NotEquals, True)])
@pytest.mark.parametrize(
    "left, right",
    [
        ("1974-12-25", Time("@T12:14")),
        ("12:14", Date("@1974-12-25")),
        ("not a date", DateTime("@1974-12-25T12:14")),
    ],
)
def test_equality__string_without_temporal_format_is_not_equal(op, expected, left, right):
    assert op(Literal(left), Literal(right)).evaluate(FHIRPathCollection(), env) == [
        expected
    ]


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("'2024-02-03' = @2024-02-03", True),
        ("@T12:30 ~ '12:30'", True),
        ("1 != 1 '1'", False),
        ("1 !~ 1.0", False),
        ("(1 | 'ABC') ~ ('abc' | 1.0)", True),
    ],
)
def test_parsed_equality_converts_operands(expression, expected):
    from fhircraft.fhir.path.parser import FHIRPathParser

    assert FHIRPathParser().parse(expression).evaluate(FHIRPathCollection(), env) == [
        expected
    ]


@pytest.fixture
def raw_observation():
    return {
        "resourceType": "Observation",
        "status": "final",
        "code": {"text": "weight"},
        "identifier": [{"system": "http://unitsofmeasure.org", "value": "185"}],
        "valueQuantity": {
            "value": 185,
            "unit": "lbs",
            "system": "http://unitsofmeasure.org",
            "code": "[lb_av]",
        },
    }


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("Observation.value = 185 '[lb_av]'", True),
        ("Observation.value ~ 185 '[lb_av]'", True),
        ("Observation.value != 185 '[lb_av]'", False),
        ("Observation.value !~ 185 '[lb_av]'", False),
        ("Observation.value = 186 '[lb_av]'", False),
        ("Observation.value ~ 185 'kg'", False),
    ],
)
def test_equality__compares_raw_quantity_with_quantity_literal(
    raw_observation, expression, expected
):
    from fhircraft.fhir.path.parser import FHIRPathParser

    release_env = FHIRPathEnvironment.from_environmental(fhirRelease="R4")
    result = FHIRPathParser().parse(expression).evaluate(
        FHIRPathCollection([raw_observation]), release_env
    )
    assert result == [expected]


@pytest.mark.parametrize("op", ["=", "~"])
def test_equality__raw_mapping_of_other_type_is_not_a_quantity(raw_observation, op):
    from fhircraft.fhir.path.parser import FHIRPathParser

    release_env = FHIRPathEnvironment.from_environmental(fhirRelease="R4")
    result = FHIRPathParser().parse(f"Observation.identifier {op} 185 '1'").evaluate(
        FHIRPathCollection([raw_observation]), release_env
    )
    assert result == [False]


def test_equivalence_does_not_mutate_complex_values():
    left = {"id": "a", "value": 1}
    right = {"id": "b", "value": 1}
    assert Equivalent(Literal(left), Literal(right)).evaluate(
        FHIRPathCollection(), env
    ) == [True]
    assert left == {"id": "a", "value": 1}
    assert right == {"id": "b", "value": 1}


def test_equality_false_pair_takes_precedence_over_unknown_precision():
    left = FHIRPathCollection([Date("@2024"), 1])
    right = FHIRPathCollection([Date("@2024-01"), 2])
    assert Equals(left, right).evaluate(FHIRPathCollection(), env) == [False]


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
    result = Equals(Literal(left), Literal(right)).evaluate(FHIRPathCollection(), env)
    expected = [expected] if expected != [] else expected
    assert result == expected


def test_equals_string_representation():
    expression = Equals(Element("left"), Element("right"))
    assert str(expression) == "left = right"


@pytest.mark.parametrize("left, right, expected", equals_boolean_logic_cases)
def test_notequals_returns_correct_boolean(left, right, expected):
    result = NotEquals(Literal(left), Literal(right)).evaluate(
        FHIRPathCollection(), env
    )
    expected = [not expected] if expected != [] else expected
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
    (0.0, 0, True),
    (True, 1, False),
    (1, True, False),
    (4, 4.004, True),
    (1.23, 1.23, True),
    (1.23, 1.23123, True),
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
    result = Equivalent(Literal(left), Literal(right)).evaluate(
        FHIRPathCollection(), env
    )
    expected = [expected] if expected != [] else expected
    assert result == expected


def test_equivalent_string_representation():
    expression = Equivalent(Element("left"), Element("right"))
    assert str(expression) == "left ~ right"


@pytest.mark.parametrize("left, right, expected", equivalent_boolean_logic_cases)
def test_notequivalent_returns_correct_boolean(left, right, expected):
    result = NotEquivalent(Literal(left), Literal(right)).evaluate(
        FHIRPathCollection(), env
    )
    expected = [not expected] if expected != [] else expected
    assert result == expected


def test_notequivalent_string_representation():
    expression = NotEquivalent(Element("left"), Element("right"))
    assert str(expression) == "left !~ right"
