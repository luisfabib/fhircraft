from fhircraft.fhir.path.collection import FHIRPathCollection
from fhircraft.fhir.path.engine.core import FHIRPathCollectionItem, Element
from fhircraft.fhir.path.engine.combining import *
from fhircraft.fhir.path.engine.literals import Date
from dataclasses import dataclass
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.path import parse_fhirpath

env = FHIRPathEnvironment()


@dataclass
class ComplexItem:
    id: str
    value: str

    def __hash__(self):
        return hash((self.id, self.value))


# -------------
# Union
# -------------


def test_union__returns_combined_collection_without_duplicates():
    collection = FHIRPathCollection(["item1", "item1"])
    other_collection = FHIRPathCollection(["item2"])
    result = Union(other_collection).evaluate(collection, env)
    assert result == ["item1", "item2"]


def test_union__keeps_order_of_items():
    collection = FHIRPathCollection(["item1", "item2"])
    other_collection = FHIRPathCollection(["item0"])
    result = Union(other_collection).evaluate(collection, env)
    assert result == ["item1", "item2", "item0"]


def test_union__keeps_order_of_items_sequentially():
    collection = FHIRPathCollection(["item1"])
    other_collection = FHIRPathCollection(["item0"])
    other_collection_2 = FHIRPathCollection(["item2"])
    result = Union(other_collection).evaluate(collection, env)
    result = Union(other_collection_2).evaluate(result, env)
    assert result == ["item1", "item0", "item2"]


def test_union__deduplicates_both_inputs_without_mutating_them():
    first = FHIRPathCollectionItem({"a": 1, "b": 2})
    duplicate = FHIRPathCollectionItem({"b": 2, "a": 1})
    collection = FHIRPathCollection([first, first, "left"])
    other_collection = FHIRPathCollection([duplicate, "right", "right", "left"])

    result = Union(other_collection).evaluate(collection, env)

    assert result == [{"a": 1, "b": 2}, "left", "right"]
    assert next(iter(result._items)) is first
    assert collection._items == (first, first, FHIRPathCollectionItem("left"))
    assert other_collection == [{"b": 2, "a": 1}, "right", "right", "left"]


def test_union__retains_items_when_equality_is_indeterminate():
    year = Date("@2012")
    month = Date("@2012-01")

    result = Union(FHIRPathCollection([month])).evaluate(FHIRPathCollection([year]), env)

    assert len(result) == 2
    assert result[0] is year
    assert result[1] is month


def test_union__does_not_mutate_input_when_both_inputs_are_same():
    collection = FHIRPathCollection(["b", "a", "b"])
    result = Union(collection).evaluate(collection, env)

    assert result == ["b", "a"]
    assert collection == ["b", "a", "b"]


def test_union_string_representation():
    expression = Union(Element("other"))
    assert str(expression) == "union(other)"


# -------------
# Combine
# -------------


def test_combine_returns_combined_collection_with_duplicates():
    collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item1"),
    ]
    other_collection = [FHIRPathCollectionItem(value="item2")]
    result = Combine(FHIRPathCollection(other_collection)).evaluate(
        FHIRPathCollection(collection), env
    )
    assert set(result) == {
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item2"),
    }


def test_combine_returns_combined_collection_with_complex_items():
    collection = [FHIRPathCollectionItem(value=ComplexItem(id="item1", value="value1"))]
    other_collection = [
        FHIRPathCollectionItem(value=ComplexItem(id="item2", value="value2"))
    ]
    result = Combine(FHIRPathCollection(other_collection)).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == [
        ComplexItem(id="item1", value="value1"),
        ComplexItem(id="item2", value="value2"),
    ]


def test_combine_string_representation():
    expression = Combine(Element("other"))
    assert str(expression) == "combine(other)"


def test_combining_functions_evaluate_argument_on_every_invocation():
    for function in ("combine", "union"):
        expression = parse_fhirpath(f"items.{function}(%other)")
        for value in ("first", "second"):
            result = expression.evaluate(
                FHIRPathCollection([{"items": ["base"]}]),
                FHIRPathEnvironment.from_environmental(other=value),
            )
            assert set(result) == {"base", value}
