from fhircraft.fhir.path.collection import FHIRPathCollection
from collections import namedtuple

from fhircraft.fhir.path.engine.additional import GetValue
from fhircraft.fhir.path.engine.collection import *
from fhircraft.fhir.path.engine.core import Element, FHIRPathCollectionItem, Invocation
from fhircraft.fhir.path import parse_fhirpath

from fhircraft.fhir.path.environment import FHIRPathEnvironment

env = FHIRPathEnvironment()

# -------------
# Union
# -------------


def test_union_returns_combined_collection_without_duplicates():
    resource = namedtuple("Resource", ["left", "right"])(left="A", right="B")
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Union(
        Invocation(Element("left"), GetValue()),
        Invocation(Element("right"), GetValue()),
    ).evaluate(FHIRPathCollection(collection), env)
    assert set(result) == {
        FHIRPathCollectionItem(value="A"),
        FHIRPathCollectionItem(value="B"),
    }


def test_union_operator_preserves_left_then_right_order():
    expression = Union(
        FHIRPathCollection(["b", "a", "b"]),
        FHIRPathCollection(["a", "c", "c"]),
    )
    assert expression.evaluate(FHIRPathCollection(), env) == ["b", "a", "c"]


def test_parsed_union_operator_preserves_left_then_right_order():
    expression = parse_fhirpath("left | right")
    resource = FHIRPathCollection([{"left": ["b", "a"], "right": ["a", "c"]}])

    assert expression.evaluate(resource, env) == ["b", "a", "c"]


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
