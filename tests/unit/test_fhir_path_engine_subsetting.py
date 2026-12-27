from fhircraft.fhir.path.collection import FHIRPathCollection
from collections import namedtuple
from unittest import TestCase

import pytest

from fhircraft.fhir.path.engine.core import (
    Element,
    EmptyCollection,
    Invocation,
    FHIRPathCollectionItem,
    FHIRPathException,
)
from fhircraft.config import override_config
from fhircraft.exceptions import FHIRPathEvaluationError
from fhircraft.fhir.path.engine.core import This
from fhircraft.fhir.path.engine.environment import EnvironmentVariable
from fhircraft.fhir.path.engine.subsetting import *

from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.path.utils import parse_fhirpath
from fhircraft.fhir.resources.datatypes.R4 import Coding, CodeableConcept
from fhircraft.fhir.resources.datatypes.R4.core import Specimen

env = FHIRPathEnvironment.empty()


# -------------
# Indexing
# -------------


def test_indexing_returns_empty_for_empty_collection():
    collection = []
    result = Index(1).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_indexing_returns_empty_for_out_of_bounds_index():
    collection = [FHIRPathCollectionItem(value="item1")]
    result = Index(1).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_indexing_returns_correct_item_from_collection():
    collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item3"),
    ]
    result = Index(1).evaluate(FHIRPathCollection(collection), env)
    assert result == [collection[1]]


def test_indexing_returns_last_with_negative_index():
    collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item3"),
    ]
    result = Index(-1).evaluate(FHIRPathCollection(collection), env)
    assert result == [collection[2]]


def test_index_string_representation():
    expression = Index(2)
    assert str(expression) == "[2]"


def test_invoked_index_string_representation():
    expression = Invocation(Element("a"), Index(2))
    assert str(expression) == "a[2]"


class TestIndexPrimitive(TestCase):

    def setUp(self):
        TestResource = namedtuple("TestResource", "field")
        self.resource = TestResource(field=[1, 2, 3])
        parent = FHIRPathCollectionItem(self.resource)
        self.collection = Element("field").evaluate(FHIRPathCollection([parent]), env)

    def test_index_evaluates_correctly(self):
        result = Index(2).evaluate(self.collection, env)
        assert len(result) == 1
        assert result[0] == 3
        assert len(self.resource.field) == 3

    def test_index_out_of_bounds_keeps_writable_target_without_mutating(self):
        result = Index(5).evaluate(self.collection, env)
        assert len(result) == 0
        assert len(result.targets) == 1
        assert result.targets[0].canonical_path.endswith("field[5]")
        assert len(self.resource.field) == 3

    def test_index_does_not_modify_collection_out_of_bounds(self):
        result = Index(10).evaluate(self.collection, env)
        assert len(result) == 0
        assert len(self.resource.field) == 3

    def test_index_updates_value(self):
        Index(2).evaluate(self.collection, env).set("value")
        assert len(self.resource.field) == 3
        assert self.resource.field[2] == "value"

    def test_index_updates_and_creates_value(self):
        Index(10).evaluate(self.collection, env).set("value")
        assert len(self.resource.field) == 11
        assert self.resource.field[10] == "value"

    def test_index_handles_negative_indices(self):
        result = Index(-1).evaluate(self.collection, env)
        assert len(result) == 1
        assert result[0] == 3
        assert len(self.resource.field) == 3

    def test_index_handles_non_integer_indices(self):
        with pytest.raises(FHIRPathException):
            Index("a")  # type: ignore


class TestIndexResources(TestCase):

    def setUp(self):
        self.resource = CodeableConcept(
            coding=[
                Coding(code="code-1", system="system-1"),
                Coding(code="code-2", system="system-2"),
                Coding(code="code-3", system="system-3"),
            ]
        )
        parent = FHIRPathCollectionItem(self.resource)
        self.collection = Element("coding").evaluate(FHIRPathCollection([parent]), env)

    def test_index_evaluates_correctly(self):
        result = Index(2).evaluate(self.collection, env)
        assert len(result) == 1
        assert result[0] == Coding(code="code-3", system="system-3")
        assert self.resource.coding
        assert len(self.resource.coding) == 3

    def test_index_out_of_bounds_keeps_writable_target_without_mutating(self):
        result = Index(5).evaluate(self.collection, env)
        assert len(result) == 0
        assert len(result.targets) == 1
        assert self.resource.coding
        assert len(self.resource.coding) == 3

    def test_index_does_not_modify_collection_out_of_bounds(self):
        result = Index(10).evaluate(self.collection, env)
        assert len(result) == 0
        assert self.resource.coding
        assert len(self.resource.coding) == 3

    def test_index_updates_value(self):
        Index(2).evaluate(self.collection, env).set(
            Coding(code="code-5", system="system-5")
        )
        assert self.resource.coding
        assert len(self.resource.coding) == 3
        assert self.resource.coding[2] == Coding(code="code-5", system="system-5")

    def test_index_updates_and_creates_value(self):
        Index(10).evaluate(self.collection, env).set(
            Coding(code="code-5", system="system-5")
        )
        assert self.resource.coding
        assert len(self.resource.coding) == 11
        assert self.resource.coding[10] == Coding(code="code-5", system="system-5")

    def test_index_set_on_empty_list(self):
        resource = CodeableConcept.model_construct()
        resource.coding = []
        parent = FHIRPathCollectionItem(resource)
        collection = Element("coding").evaluate(FHIRPathCollection([parent]), env)
        Index(0).evaluate(collection, env).set(Coding(code="c"))
        assert resource.coding == [Coding(code="c")]


# -------------
# Single
# -------------


def test_single_returns_empty_for_empty_collection():
    collection = []
    result = Single().evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_single_returns_item_for_single_item_collection():
    collection = [FHIRPathCollectionItem(value="item1")]
    result = Single().evaluate(FHIRPathCollection(collection), env)
    assert result == collection


def test_single_raises_error_for_multiple_item_collection():
    collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item2"),
    ]
    with pytest.raises(FHIRPathException):
        Single().evaluate(FHIRPathCollection(collection), env)


def test_single_string_representation():
    expression = Single()
    assert str(expression) == "single()"


# -------------
# First
# -------------


def test_first_returns_empty_for_empty_collection():
    collection = []
    result = First().evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_first_returns_first_item_in_collection():
    collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item3"),
    ]
    result = First().evaluate(FHIRPathCollection(collection), env)
    assert result == [collection[0]]


def test_first_string_representation():
    expression = First()
    assert str(expression) == "first()"


# -------------
# Last
# -------------


def test_last_returns_empty_for_empty_collection():
    collection = []
    result = Last().evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_last_returns_last_item_in_collection():
    collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item3"),
    ]
    result = Last().evaluate(FHIRPathCollection(collection), env)
    assert result == [collection[-1]]


def test_last_string_representation():
    expression = Last()
    assert str(expression) == "last()"


# -------------
# Tail
# -------------


def test_tail_returns_empty_for_empty_collection():
    collection = []
    result = Tail().evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_tail_returns_expected_collection():
    collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item3"),
    ]
    result = Tail().evaluate(FHIRPathCollection(collection), env)
    assert result == collection[1:]


def test_tail_string_representation():
    expression = Tail()
    assert str(expression) == "tail()"


# -------------
# Skip
# -------------


def test_skip__returns_empty_for_empty_collection():
    collection = []
    result = Skip(2).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_skip__returns_empty_for_empty_parameter():
    result = Skip(EmptyCollection()).evaluate(FHIRPathCollection([1]), env)
    assert result == []


@pytest.mark.parametrize("num", [-1, 0])
def test_skip_returns_original_if_num_is_zero_or_less(num):
    source = FHIRPathCollection([1, 2, 3])
    result = Skip(num).evaluate(source, env)
    assert result == [1, 2, 3]


def test_skip__returns_empty_if_num_larger_than_list():
    collection = FHIRPathCollection([1, 2, 3])
    result = Skip(5).evaluate(collection, env)
    assert result == []


@pytest.mark.parametrize(
    "num, input, expected",
    [
        (1, [0, 1, 2], [1, 2]),
        (2, [0, 1, 2], [2]),
        (3, [0, 1, 2], []),
        (0, [0, 1, 2], [0, 1, 2]),
        (-1, [0, 1, 2], [0, 1, 2]),
    ],
)
def test_skip__returns_expected_collection(num, input, expected):
    collection = FHIRPathCollection(input)
    result = Skip(num).evaluate(collection, env)
    assert result == expected


def test_skip__string_representation():
    expression = Skip(2)
    assert str(expression) == "skip(2)"


# -------------
# Take
# -------------


def test_take_returns_empty_for_empty_collection():
    collection = []
    result = Take(2).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_take_returns_empty_if_num_is_empty_collection():
    collection = []
    result = Take(EmptyCollection()).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_take_returns_original_if_num_is_zero_or_less():
    collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item3"),
    ]
    result = Take(-1).evaluate(FHIRPathCollection(collection), env)
    assert result == []
    result = Take(0).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_take_returns_full_collection_if_num_larger():
    collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item3"),
    ]
    result = Take(5).evaluate(FHIRPathCollection(collection), env)
    assert result == collection


def test_take_returns_expected_collection():
    collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item3"),
    ]
    result = Take(2).evaluate(FHIRPathCollection(collection), env)
    assert result == collection[:2]


def test_take_string_representation():
    expression = Take(2)
    assert str(expression) == "take(2)"


def test_take_returns_expected_collection_with_fhirpath():
    collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item3"),
    ]
    result = Take(EnvironmentVariable("%count")).evaluate(
        FHIRPathCollection(collection), FHIRPathEnvironment.from_environmental(count=2)
    )
    assert result == collection[:2]


# ---------------
# Intersection
# ---------------


def test_intersection_returns_common_items_without_duplicates():
    collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item3"),
    ]
    other_collection = [
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item3"),
    ]
    result = Intersect(FHIRPathCollection(other_collection)).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == [
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item3"),
    ]


def test_intersect__eliminates_duplicates_of_the_input_collection():
    collection = [FHIRPathCollectionItem(value=1), FHIRPathCollectionItem(value=1)]
    other_collection = [FHIRPathCollectionItem(value=1)]
    result = Intersect(FHIRPathCollection(other_collection)).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == [FHIRPathCollectionItem(value=1)]


def test_intersect__matches_items_with_fhirpath_equality():
    result = parse_fhirpath("(1 | 2).intersect(1.0 | 3)").values(None)
    assert result == [1]


def test_intersection_string_representation():
    expression = Intersect(Element("other"))
    assert str(expression) == "intersect(other)"


# ---------------
# Exclude
# ---------------


def test_exclude_returns_common_items_without_duplicates():
    collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item3"),
    ]
    other_collection = [
        FHIRPathCollectionItem(value="item1"),
        FHIRPathCollectionItem(value="item3"),
    ]
    result = Exclude(FHIRPathCollection(other_collection)).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == [
        FHIRPathCollectionItem(value="item2"),
        FHIRPathCollectionItem(value="item2"),
    ]


# -------------
# Unordered collections
# -------------


@pytest.fixture
def specimen():
    return Specimen(
        identifier=[{"value": "1"}, {"value": "2"}],
        parent=[{"reference": "Specimen/1"}],
    )


@pytest.mark.parametrize(
    "expression",
    [
        "children().first()",
        "children().last()",
        "children().tail()",
        "children().skip(1)",
        "children().take(1)",
        "children()[0]",
        "descendants().first()",
        "children().where(value.exists()).first()",
        "children().value.skip(1)",
    ],
)
def test_order_dependent_functions__reject_collections_derived_from_children(
    specimen, expression
):
    with pytest.raises(FHIRPathEvaluationError, match="fhirpath_unordered_subsetting"):
        parse_fhirpath(expression).values(specimen)


def test_order_dependent_functions__accept_unordered_collections_if_configured(
    specimen,
):
    with override_config(fhirpath_unordered_subsetting=True):
        result = parse_fhirpath("children().value.skip(1)").values(specimen)
    assert result == ["2"]


def test_single__accepts_unordered_collections(specimen):
    assert parse_fhirpath("children().reference.single()").values(specimen) == [
        "Specimen/1"
    ]


def test_order_dependent_functions__accept_ordered_collections(specimen):
    assert parse_fhirpath("identifier.value.skip(1)").values(specimen) == ["2"]
    assert parse_fhirpath("identifier[1].value").values(specimen) == ["2"]
