from fhircraft.fhir.path.collection import FHIRPathCollection
from collections import namedtuple

from fhircraft.fhir.path.engine.additional import GetValue
from fhircraft.fhir.path.engine.collection import *
from fhircraft.fhir.path.engine.core import (
    Element,
    EmptyCollection,
    FHIRPathCollectionItem,
    Invocation,
    Literal,
)
from fhircraft.fhir.path import parse_fhirpath

from fhircraft.fhir.path.environment import FHIRPathEnvironment

env = FHIRPathEnvironment()

# -------------
# Union
# -------------


def test_union_operators__returns_combined_collection_without_duplicates():
    result = Union(Literal("A"), Literal("B")).evaluate(FHIRPathCollection(), env)
    assert result == ["A", "B"]


def test_union_operator__preserves_left_then_right_order():
    expression = Union(
        FHIRPathCollection(["b", "a", "b"]),
        FHIRPathCollection(["a", "c", "c"]),
    )
    assert expression.evaluate(FHIRPathCollection(), env) == ["b", "a", "c"]


def test_union_operator__handles_left_empty_collections():
    result = Union(Literal("A"), EmptyCollection()).evaluate(FHIRPathCollection(), env)
    assert result == ["A"]


def test_union_operator__handles_right_empty_collections():
    result = Union(EmptyCollection(), Literal("B")).evaluate(FHIRPathCollection(), env)
    assert result == ["B"]


def test_union_operator__returns_empty_collection_when_both_operands_empty():
    result = Union(EmptyCollection(), EmptyCollection()).evaluate(
        FHIRPathCollection(), env
    )
    assert result == []


def test_union_operator__removes_duplicates_when_other_operand_empty():
    result = Union(FHIRPathCollection(["a", "a"]), EmptyCollection()).evaluate(
        FHIRPathCollection(), env
    )
    assert result == ["a"]


def test_union_operator__terminates_repeat_on_missing_elements():
    resource = {"item": [{"answer": [{"value": 1}]}, {"item": [{"answer": []}]}]}
    result = parse_fhirpath("repeat(answer | item)").evaluate(
        FHIRPathCollection([resource]), env
    )
    assert len(result) == 4


def test_union_string_representation():
    expression = Union(Element("left"), Element("right"))
    assert str(expression) == "left | right"


# -------------
# In
# -------------


def test_in_returns_empty_if_left_empty():
    resource = namedtuple("Resource", ["left", "right"])(
        left="A", right=["A", "B", "C"]
    )
    collection = [FHIRPathCollectionItem(value=resource)]
    result = In(FHIRPathCollection([]), Element("right")).evaluate(
        FHIRPathCollection(collection), env
    )
    result = result[0] if len(result) == 1 else result
    assert result == []


def test_in_returns_false_if_right_empty():
    resource = namedtuple("Resource", ["left", "right"])(
        left="A", right=["A", "B", "C"]
    )
    collection = [FHIRPathCollectionItem(value=resource)]
    result = In(
        FHIRPathCollection([FHIRPathCollectionItem(value="B")]), FHIRPathCollection([])
    ).evaluate(FHIRPathCollection(collection), env)
    result = result[0] if len(result) == 1 else result
    assert result == False


def test_in_checks_membership_correctly():
    resource = namedtuple("Resource", ["left", "right"])(
        left="A", right=["A", "B", "C"]
    )
    collection = [FHIRPathCollectionItem(value=resource)]
    result = In(
        FHIRPathCollection([FHIRPathCollectionItem(value="B")]), Element("right")
    ).evaluate(FHIRPathCollection(collection), env)
    result = result[0] if len(result) == 1 else result
    assert result == True


def test_in_string_representation():
    expression = In(Element("left"), Element("right"))
    assert str(expression) == "left in right"


# -------------
# Contains
# -------------


def test_contains_returns_empty_if_right_empty():
    resource = namedtuple("Resource", ["left", "right"])(
        left="A", right=["A", "B", "C"]
    )
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Contains(Element("right"), FHIRPathCollection([])).evaluate(
        FHIRPathCollection(collection), env
    )
    result = result[0] if len(result) == 1 else result
    assert result == []


def test_contains_returns_false_if_left_empty():
    resource = namedtuple("Resource", ["left", "right"])(
        left="A", right=["A", "B", "C"]
    )
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Contains(
        FHIRPathCollection([]), FHIRPathCollection([FHIRPathCollectionItem(value="B")])
    ).evaluate(FHIRPathCollection(collection), env)
    result = result[0] if len(result) == 1 else result
    assert result == False


def test_contains_checks_containership_correctly():
    resource = namedtuple("Resource", ["left", "right"])(
        left="A", right=["A", "B", "C"]
    )
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Contains(
        Element("right"), FHIRPathCollection([FHIRPathCollectionItem(value="B")])
    ).evaluate(FHIRPathCollection(collection), env)
    result = result[0] if len(result) == 1 else result
    assert result == True


def test_contains_string_representation():
    expression = Contains(Element("left"), Element("right"))
    assert str(expression) == "left contains right"
