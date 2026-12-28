"""Unit tests for ``fhircraft.fhir.path.collection"""

from __future__ import annotations
from fhircraft.fhir.path.collection import is_valueless_primitive
from fhircraft.fhir.resources.datatypes.R4.primitive import String as R4String

from typing import ClassVar, Optional
from unittest.mock import MagicMock

import pytest
from pydantic import BaseModel, ConfigDict, Field
from fhircraft.exceptions import FHIRPathEvaluationError
from fhircraft.fhir.path.collection import (
    FHIRPathCollection,
    FHIRPathCollectionItem,
)
from fhircraft.fhir.path.engine.core import Element
from fhircraft.fhir.path.engine.subsetting import Index
from fhircraft.fhir.path.environment import FHIRPathEnvironment

# --------------------------------------------------------------------------- #
# Fixtures
# --------------------------------------------------------------------------- #


class HumanName(BaseModel):
    _type: ClassVar[str] = "HumanName"

    family: Optional[str] = None
    given: list[str] = Field(default_factory=list)


class ClosedPatient(BaseModel):
    _type: ClassVar[str] = "Patient"
    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = None
    gender: Optional[str] = None
    birthDate: str = Field(...)
    name: list[HumanName] = Field(default_factory=list)
    telecom: list[str] = Field(default_factory=list)


class OpenPatient(BaseModel):
    """Accepts arbitrary extra fields -- exercises the extra='allow' path."""

    model_config = ConfigDict(extra="allow")

    id: Optional[str] = None


def make_patient(**overrides) -> ClosedPatient:
    defaults = dict(id="p1", birthDate="1990-05-15")
    defaults.update(overrides)
    return ClosedPatient(**defaults)  # type: ignore


@pytest.fixture
def patient() -> ClosedPatient:
    return make_patient()


@pytest.fixture
def named_patient() -> ClosedPatient:
    return make_patient(
        name=[
            HumanName(family="Smith", given=["John"]),
            HumanName(family="Smith", given=["Johnny"]),
        ]
    )


@pytest.fixture
def open_patient() -> OpenPatient:
    return OpenPatient(id="p1")


ENV = FHIRPathEnvironment.from_environmental(fhirRelease="R5")


def select(resource, *names) -> FHIRPathCollection:
    collection = FHIRPathCollection([FHIRPathCollectionItem(resource)])
    for name in names:
        collection = Element(name).evaluate(collection, ENV)
    return collection


# =========================================================================== #
# FHIRPathCollectionItem
# =========================================================================== #


def test_wrap__wraps_plain_value_as_accessorless_item():
    item = FHIRPathCollectionItem.wrap("hello")
    assert item.value == "hello"
    assert item.accessor is None


def test_wrap__passes_through_existing_item_unchanged():
    original = FHIRPathCollectionItem.wrap("hello")
    assert FHIRPathCollectionItem.wrap(original) is original


def test_wrap_all__scalar_list_and_none():
    assert [item.value for item in FHIRPathCollectionItem.wrap_all("a")] == ["a"]
    assert [item.value for item in FHIRPathCollectionItem.wrap_all(["a", "b"])] == [
        "a",
        "b",
    ]
    assert FHIRPathCollectionItem.wrap_all(None) == []


def test_canonical_path__uses_accessor(named_patient):
    (item,) = select(named_patient, "name")[1:2]._items
    assert item.canonical_path.endswith("name[1]")


def test_canonical_path__nests_multiple_levels(named_patient):
    result = select(named_patient, "name", "family")
    assert result._items
    item = result._items[0]
    assert item.canonical_path.endswith("name[0].family")


def test_has_element__declared_unknown_and_open(patient, open_patient):
    assert FHIRPathCollectionItem(patient).has_element("gender")
    assert not FHIRPathCollectionItem(patient).has_element("bogus")
    assert FHIRPathCollectionItem(open_patient).has_element("anything")


def test_eq__compares_by_value():
    assert FHIRPathCollectionItem("a") == "a"
    assert FHIRPathCollectionItem("a") == FHIRPathCollectionItem("a")
    assert FHIRPathCollectionItem("a") != FHIRPathCollectionItem("b")


def test_hash__unhashable_value_does_not_raise():
    hash(FHIRPathCollectionItem({"a": 1}))


def test_repr__includes_value(patient):
    assert "p1" in repr(select(patient, "id")[0])


# =========================================================================== #
# FHIRPathCollection
# =========================================================================== #


def test_collection__behaves_as_list(named_patient):
    result = select(named_patient, "name")
    assert isinstance(result, FHIRPathCollection)
    assert all(isinstance(value, HumanName) for value in result)
    assert all(isinstance(item, FHIRPathCollectionItem) for item in result._items)


def test_collection__copy_preserves_values_and_targets(named_patient):
    original = select(named_patient, "name")
    copied = FHIRPathCollection(original)
    assert list(copied) == list(original)
    assert copied.first() is original.first()
    assert copied.targets == original.targets
    copied.append(HumanName(family="Other"))
    assert len(original) == 2
    assert len(copied) == 3


def test_collection__indexing(named_patient):
    result = select(named_patient, "name")
    first_item = result[0]
    assert isinstance(first_item, HumanName)
    assert result._items
    assert first_item == result._items[0].value


def test_collection__comparison_against_list(named_patient):
    result = select(named_patient, "name")
    assert list(result) == result


def test_collection__iterates_values_like_a_list(named_patient):
    result = select(named_patient, "name")
    assert tuple(result) == tuple(item.value for item in result._items)


# =========================================================================== #
# FHIRPathCollection: targets
# =========================================================================== #


def test_targets__follow_items(named_patient):
    result = select(named_patient, "name")
    assert len(result.targets) == 1
    assert len(result.accessors) == 2


def test_targets__survive_empty_result(patient):
    result = select(patient, "gender")
    assert len(result) == 0
    assert len(result.targets) == 1


def test_targets__none_for_literals():
    collection = FHIRPathCollection([FHIRPathCollectionItem("a")])
    assert collection.targets == ()


def test_slice__returns_collection(named_patient):
    result = select(named_patient, "name")[1:]
    assert isinstance(result, FHIRPathCollection)
    assert result._items
    assert result._items[0].accessor
    assert result._items[0].accessor.index == 1


def test_slicing_keeps_accessors(named_patient):
    tail = select(named_patient, "name")[1:]
    assert tail._items[0].accessor.index == 1


def test_collection__consumes_item_generators_once(named_patient):
    items = (item for item in select(named_patient, "name")._items)
    result = FHIRPathCollection(items)
    assert len(result) == 2
    assert len(result._items) == 2
    assert all(isinstance(value, HumanName) for value in result)


def test_list_mutations_keep_values_and_provenance_aligned(named_patient):
    result = select(named_patient, "name")
    assert len(result._items) == 2
    first_accessor = result._items[0].accessor
    second_accessor = result._items[1].accessor

    result[0] = HumanName(family="Jones")
    result.insert(1, HumanName(family="Lee"))
    result.append(HumanName(family="Taylor"))
    removed = result.pop(1)

    assert [value.family for value in result] == ["Jones", "Smith", "Taylor"]
    assert len(result._items) == 3
    assert result._items[0].accessor is first_accessor
    assert result._items[1].accessor is second_accessor
    assert result._items[2].accessor is None
    assert removed.family == "Lee"


# =========================================================================== #
# FHIRPathCollection: patch API
# =========================================================================== #


def test_set__scalar_on_existing(patient):
    select(patient, "gender").set("female")
    assert patient.gender == "female"


def test_set__on_missing_value_through_empty_collection(patient):
    result = select(patient, "gender")
    assert patient.gender is None
    result.set("male")
    assert patient.gender == "male"


def test_set__materialises_missing_parents(patient):
    select(patient, "name", "family").set("Doe")
    assert patient.name[0].family == "Doe"


def test_set__on_dict_materialises_nested_path():
    data: dict = {}
    select(data, "name", "family").set("Doe")
    assert data == {"name": {"family": "Doe"}} or data == {"name": [{"family": "Doe"}]}


def test_set__raises_without_targets():
    with pytest.raises(FHIRPathEvaluationError):
        FHIRPathCollection([FHIRPathCollectionItem("a")]).set("b")


def test_add__appends_to_list_field(named_patient):
    select(named_patient, "telecom").add("555")
    assert named_patient.telecom == ["555"]
    select(named_patient, "telecom").add("556")
    assert named_patient.telecom == ["555", "556"]


def test_add__assigns_scalar_field(patient):
    select(patient, "gender").add("male")
    assert patient.gender == "male"


def test_insert__at_position(patient):
    patient.telecom = ["a", "c"]
    select(patient, "telecom").insert_at("b", 1)
    assert patient.telecom == ["a", "b", "c"]


def test_insert__raises_for_scalar_field(patient):
    with pytest.raises(FHIRPathEvaluationError):
        select(patient, "gender").insert_at("x", 0)


def test_delete__removes_selected_list_entries(named_patient):
    select(named_patient, "name")[1:].delete()
    assert len(named_patient.name) == 1


def test_delete__removes_all_in_reverse_safely(named_patient):
    select(named_patient, "name").delete()
    assert not named_patient.name


def test_delete__raises_without_targets():
    with pytest.raises(FHIRPathEvaluationError):
        FHIRPathCollection().delete()


def test_delete__raises_for_required_field(patient):
    with pytest.raises(FHIRPathEvaluationError):
        select(patient, "birthDate").delete()


def test_move__reorders_list(patient):
    patient.telecom = ["a", "b", "c"]
    select(patient, "telecom").move(0, 2)
    assert patient.telecom == ["b", "c", "a"]


def test_snapshot_restore__reverts_changes(named_patient):
    result = select(named_patient, "name")
    snap = result.snapshot()
    result.delete()
    assert not named_patient.name
    result.restore(snap)
    assert [n.family for n in named_patient.name] == ["Smith", "Smith"]


# =========================================================================== #
# Virtual accessors / Index
# =========================================================================== #


def test_virtual__deep_path_on_empty_resource(patient):
    result = select(patient, "name", "given")
    assert len(result) == 0
    assert patient.name == []
    result.add("John")
    assert patient.name[0].given == ["John"]


def test_index__out_of_range_has_target_and_no_mutation(patient):
    result = Index(1).evaluate(select(patient, "telecom"), ENV)
    assert len(result) == 0
    assert len(result.targets) == 1
    assert patient.telecom == []
    result.set("x")
    assert patient.telecom[-1] == "x" or "x" in patient.telecom


# =========================================================================== #
# Utilities
# =========================================================================== #


def test_first__returns_first_item(patient):
    patient.telecom = ["a", "b", "c"]
    result = select(patient, "telecom")
    assert result.first() == "a"


def test_last__returns_last_item(patient):
    patient.telecom = ["a", "b", "c"]
    result = select(patient, "telecom")
    assert result.last() == "c"


def test_single__returns_single_item(patient):
    patient.telecom = ["a"]
    result = select(patient, "telecom")
    assert result.single() == "a"


def test_single__raises_for_multiple_items(patient):
    patient.telecom = ["a", "b"]
    result = select(patient, "telecom")
    with pytest.raises(FHIRPathEvaluationError):
        result.single()


# =========================================================================== #
# Primitives without a value
# =========================================================================== #


@pytest.fixture
def valueless_string():
    return R4String.model_construct(extension=[{"url": "u", "valueString": "x"}])


def test_is_valueless_primitive__true_for_primitive_with_only_extensions(valueless_string):
    assert is_valueless_primitive(valueless_string) is True


@pytest.mark.parametrize("value", [R4String("a"), "a", None, {"value": None}])
def test_is_valueless_primitive__false_for_values_and_non_primitives(value):
    assert is_valueless_primitive(value) is False


def test_with_values__drops_primitives_without_a_value(valueless_string):
    collection = FHIRPathCollection(
        [valueless_string, "a"], unordered=True, declared_types=[R4String]
    )
    result = collection.with_values()
    assert list(result) == ["a"]
    assert result.unordered is True
    assert result.declared_types == (R4String,)


def test_with_values__returns_same_collection_when_all_have_values():
    collection = FHIRPathCollection(["a", "b"])
    assert collection.with_values() is collection


def test_typed_value__returns_value_of_item_without_accessor():
    assert FHIRPathCollectionItem("2001-05-06").typed_value == "2001-05-06"


def test_typed_value__delegates_to_accessor():
    accessor = MagicMock()
    accessor.typed_value.return_value = "typed"
    assert FHIRPathCollectionItem("raw", accessor).typed_value == "typed"
    accessor.typed_value.assert_called_once_with("raw")
