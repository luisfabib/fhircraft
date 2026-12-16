from fhircraft.exceptions import FHIRPathEvaluationError
from fhircraft.fhir.path.collection import FHIRPathCollection
from collections import namedtuple

import pytest

from fhircraft.fhir.path.engine.aggregates import Aggregate
from fhircraft.fhir.path.engine.boolean import *
from fhircraft.fhir.path.engine.core import *
from fhircraft.fhir.path.engine.math import *
from fhircraft.fhir.path.engine.environment import *
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.path import parse_fhirpath

env = FHIRPathEnvironment()

# -------------
# Aggregate
# -------------

aggregate_cases = (
    ([1, 2, 3, 4], 0, 10),
    ([1, 2, 3, 4], 5, 15),
)


@pytest.mark.parametrize("values, init, expected", aggregate_cases)
def test_aggregate_returns_correct_sum(values, init, expected):
    collection = [FHIRPathCollectionItem(value=val) for val in values]
    result = Aggregate(
        Addition(ContextualThis(), ContextualTotal()), Literal(init)
    ).evaluate(FHIRPathCollection(collection), env)
    result = result[0] if len(result) == 1 else result
    assert result == expected


def test_aggregate_string_representation():
    expression = Aggregate(Addition(ContextualThis(), ContextualTotal()), Literal(0))
    assert str(expression) == "aggregate($this + $total, 0)"


def test_aggregate_short_string_representation():
    expression = Aggregate(Addition(ContextualThis(), ContextualTotal()))
    assert str(expression) == "aggregate($this + $total)"


def test_aggregate_uses_zero_initial_value():
    expression = parse_fhirpath("aggregate(iif($total = 0, 100, 200), 0)")
    assert expression.evaluate(FHIRPathCollection([1]), env) == [100]


@pytest.mark.parametrize(
    "initial, expected", [("0", [0]), ("false", [False]), ("''", [""])]
)
def test_aggregate_empty_input_returns_initial_value(initial, expected):
    expression = parse_fhirpath(f"aggregate($total, {initial})")
    assert expression.evaluate(FHIRPathCollection(), env) == expected


def test_aggregate_empty_input_without_initial_value_is_empty():
    assert parse_fhirpath("aggregate($total)").evaluate(FHIRPathCollection(), env) == []


def test_aggregate_initial_expression_uses_environment_and_rejects_multiple_values():
    expression = parse_fhirpath("aggregate($total, %initial)")
    assert expression.evaluate(
        FHIRPathCollection(), FHIRPathEnvironment.from_environmental(initial=7)
    ) == [7]
    with pytest.raises(FHIRPathEvaluationError, match="more than one"):
        expression.evaluate(
            FHIRPathCollection(), FHIRPathEnvironment.from_environmental(initial=[1, 2])
        )


def test_nested_aggregate_without_initial_does_not_inherit_outer_total():
    environment = FHIRPathEnvironment.empty()
    environment.set_contextual("total", 99)
    inner = Aggregate(ContextualTotal())
    assert (
        Aggregate(inner, Literal(7)).evaluate(FHIRPathCollection([1]), environment)
        == []
    )
    assert environment.get("$total") == 99
