"""Unit tests for ``fhircraft.fhir.path.accessors``"""

from __future__ import annotations

from types import MappingProxyType
from typing import ClassVar, Optional

import pytest
from pydantic import BaseModel, ConfigDict, Field

from fhircraft.exceptions import FHIRPathEvaluationError
from fhircraft.fhir.path.accessors import (
    Cardinality,
    DictAccessor,
    ElementAccessor,
    ModelAccessor,
    RootAccessor,
    allow_typed_choice_names,
    allow_unknown_elements,
    models_lack,
    resolve_field,
    typed_choice_names_allowed,
    unknown_elements_allowed,
)
from fhircraft.config import override_config
from fhircraft.fhir.resources.datatypes.R4.complex import Period as R4Period
from fhircraft.fhir.resources.datatypes.R4.complex import Quantity as R4Quantity
from fhircraft.fhir.resources.datatypes.R4.core import Observation as R4Observation
from fhircraft.fhir.resources.datatypes.R4.core import Patient as R4Patient
from fhircraft.fhir.resources.datatypes.registry import get_fhir_type

# --------------------------------------------------------------------------- #
# Domain fixtures
# --------------------------------------------------------------------------- #


class HumanName(BaseModel):
    _type: ClassVar[str] = "HumanName"

    family: Optional[str] = None
    given: list[str] = Field(default_factory=list)


class MockPatient(BaseModel):
    _type: ClassVar[str] = "Patient"
    model_config = ConfigDict(extra="forbid")

    @property
    def example_property(self) -> str:
        return "<example_property>"

    id: Optional[str] = None
    gender: Optional[str] = None
    birthDate: str = Field(...)
    name: list[HumanName] = Field(default_factory=list, max_length=3)
    telecom: list[str] = Field(default_factory=list)
    note: Optional[list[str]] = None
    class_: Optional[str] = None
    resource_type: Optional[str] = Field(default=None, alias="resourceType")


class PlainObject:
    def __init__(self) -> None:
        self.value = "hello"


def make_patient(**overrides) -> MockPatient:
    defaults = dict(id="p1", birthDate="1990-05-15")
    defaults.update(overrides)
    return MockPatient(**defaults)  # type: ignore


@pytest.fixture
def patient() -> MockPatient:
    return make_patient()


@pytest.fixture
def named_patient() -> MockPatient:
    return make_patient(
        name=[
            HumanName(family="Smith", given=["John"]),
            HumanName(family="Smith", given=["Johnny"]),
        ]
    )


@pytest.fixture
def plain_object() -> PlainObject:
    return PlainObject()


# =========================================================================== #
# resolve_field()
# =========================================================================== #


def test_resolve_field__returns_none_for_none_container():
    assert resolve_field(None, "gender") is None


def test_resolve_field__matches_direct_key_in_mapping():
    assert resolve_field({"gender": "female"}, "gender") == "gender"


def test_resolve_field__falls_back_to_element_name_for_absent_mapping_key():
    # Mappings are open containers: an absent key is still a writable location.
    assert resolve_field({}, "nickname") == "nickname"


def test_resolve_field__matches_direct_field_on_model(patient):
    assert resolve_field(patient, "gender") == "gender"


def test_resolve_field__matches_alias_on_model(patient):
    assert resolve_field(patient, "resourceType") == "resource_type"


def test_resolve_field__matches_property_on_model(patient):
    assert resolve_field(patient, "example_property") == "example_property"


def test_resolve_field__returns_none_for_unknown_field_on_closed_model(patient):
    assert resolve_field(patient, "nickname") is None


def test_resolve_field__returns_attribute_name_for_plain_object_with_existing_attribute(
    plain_object,
):
    assert resolve_field(plain_object, "value") == "value"


def test_resolve_field__returns_none_for_plain_object_without_attribute(plain_object):
    assert resolve_field(plain_object, "missing") is None


# =========================================================================== #
# Cardinality
# =========================================================================== #


def test_str__formats_bounded_cardinality():
    assert str(Cardinality(0, 1)) == "0..1"


def test_str__formats_unbounded_cardinality():
    assert str(Cardinality(0, None)) == "0..*"


def test_is_collection__true_when_max_is_none():
    assert Cardinality(0, None).is_collection is True


def test_is_collection__true_when_max_greater_than_one():
    assert Cardinality(0, 3).is_collection is True


def test_is_collection__false_when_max_equals_one():
    assert Cardinality(0, 1).is_collection is False


def test_is_required__true_when_min_is_positive():
    assert Cardinality(1, 1).is_required is True


def test_is_required__false_when_min_is_zero():
    assert Cardinality(0, 1).is_required is False


def test_min__returns_first_tuple_element():
    assert Cardinality(2, 5).min == 2


def test_max__returns_second_tuple_element():
    assert Cardinality(2, 5).max == 5


def test_cardinality__unpacks_like_a_plain_tuple():
    minimum, maximum = Cardinality(1, 3)
    assert (minimum, maximum) == (1, 3)


# =========================================================================== #
# ElementAccessor.child()
# =========================================================================== #


def test_child__returns_model_accessor_for_model_container(patient):
    assert isinstance(RootAccessor(patient).child("gender"), ModelAccessor)


def test_child__returns_dict_accessor_for_mapping_container():
    accessor = RootAccessor({"gender": "female"}).child("gender")
    assert isinstance(accessor, DictAccessor)
    assert accessor.get() == "female"


def test_child__returns_model_accessor_for_plain_object_with_dict(plain_object):
    accessor = RootAccessor(plain_object).child("value")
    assert isinstance(accessor, ModelAccessor)
    assert accessor.get() == "hello"


def test_child__returns_none_when_field_unresolvable(patient):
    assert RootAccessor(patient).child("nickname") is None


def test_child__chains_through_missing_parent(patient):
    name = RootAccessor(patient).child("name")
    assert name is not None
    accessor = name.child("family")
    assert accessor is not None
    assert accessor.get() is None
    accessor.set("Doe")
    assert patient.name[0].family == "Doe"


def test_child__canonical_path_reflects_chain(named_patient):
    name = RootAccessor(named_patient).child("name")
    assert name is not None
    accessor = name.at(1).child("family")
    assert accessor is not None
    assert accessor.canonical_path.endswith("name[1].family")


def test_root_accessor__is_read_only(patient):
    with pytest.raises(FHIRPathEvaluationError):
        RootAccessor(patient).set("x")


# =========================================================================== #
# ModelAccessor.get()
# =========================================================================== #


def test_get__returns_scalar_field_value_from_model(patient):
    patient.gender = "female"
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    assert accessor.get() == "female"


def test_get__returns_scalar_value_when_index_zero_and_field_not_list(patient):
    patient.gender = "female"
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", 0)
    assert accessor.get() == "female"


def test_get__returns_indexed_item_from_model_list(named_patient):
    accessor = ModelAccessor(RootAccessor(named_patient), "name", "name", 1)
    assert accessor.get() is named_patient.name[1]


def test_get__returns_none_for_out_of_range_index_on_model_list(named_patient):
    accessor = ModelAccessor(RootAccessor(named_patient), "name", "name", 5)
    assert accessor.get() is None


# =========================================================================== #
# DictAccessor.get()
# =========================================================================== #


def test_get__returns_value_from_dict():
    data = {"family": "Smith"}
    accessor = DictAccessor(RootAccessor(data), "family", "family", None)
    assert accessor.get() == "Smith"


def test_get__returns_none_for_missing_dict_key():
    accessor = DictAccessor(RootAccessor({}), "family", "family", None)
    assert accessor.get() is None


# =========================================================================== #
# ModelAccessor.set()
# =========================================================================== #


def test_set__assigns_scalar_value_to_scalar_field(patient):
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    accessor.set("male")
    assert patient.gender == "male"


def test_set__unwraps_single_element_list_for_scalar_field(patient):
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    accessor.set(["male"])
    assert patient.gender == "male"


def test_set__unwraps_empty_list_to_none_for_scalar_field(patient):
    patient.gender = "male"
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    accessor.set([])
    assert patient.gender is None


def test_set__raises_for_multi_value_list_on_scalar_field(patient):
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    with pytest.raises(FHIRPathEvaluationError):
        accessor.set(["male", "female"])


def test_set__wraps_scalar_value_into_list_for_list_field(patient):
    accessor = ModelAccessor(RootAccessor(patient), "telecom", "telecom", None)
    accessor.set("555-0123")
    assert patient.telecom == ["555-0123"]


def test_set__replaces_whole_list_for_list_field_when_given_a_list(patient):
    patient.telecom = ["555-0123"]
    accessor = ModelAccessor(RootAccessor(patient), "telecom", "telecom", None)
    accessor.set(["a", "b"])
    assert patient.telecom == ["a", "b"]


def test_set__writes_indexed_position_in_existing_list(named_patient):
    replacement = HumanName(family="Doe", given=["Jane"])
    accessor = ModelAccessor(RootAccessor(named_patient), "name", "name", 0)
    accessor.set(replacement)
    assert named_patient.name[0] is replacement
    assert len(named_patient.name) == 2


def test_set__pads_list_with_none_when_index_beyond_current_length(named_patient):
    extra = HumanName(family="Extra", given=["X"])
    accessor = ModelAccessor(RootAccessor(named_patient), "name", "name", 3)
    accessor.set(extra)
    assert named_patient.name[2] is None
    assert named_patient.name[3] is extra
    assert len(named_patient.name) == 4


def test_set__pads_currently_empty_list_when_indexed_write_used(patient):
    value = HumanName(family="X")
    accessor = ModelAccessor(RootAccessor(patient), "name", "name", 2)
    accessor.set(value)
    assert patient.name == [None, None, value]


def test_set__initializes_list_from_none_when_indexed_write_used(patient):
    assert patient.note is None
    accessor = ModelAccessor(RootAccessor(patient), "note", "note", 0)
    accessor.set("first note")
    assert patient.note == ["first note"]


def test_set__raises_for_nonzero_index_on_scalar_field_without_existing_list(patient):
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", 2)
    with pytest.raises(FHIRPathEvaluationError):
        accessor.set("male")


def test_set__writes_scalar_field_via_index_zero_when_not_yet_a_list(patient):
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", 0)
    accessor.set("male")
    assert patient.gender == "male"


# =========================================================================== #
# DictAccessor.set()
# =========================================================================== #


def test_set__assigns_key_on_dict():
    data = {}
    accessor = DictAccessor(RootAccessor(data), "gender", "gender", None)
    accessor.set("male")
    assert data == {"gender": "male"}


def test_set__raises_on_immutable_mapping():
    data = MappingProxyType({"gender": "female"})
    accessor = DictAccessor(RootAccessor(data), "gender", "gender", None)
    with pytest.raises(FHIRPathEvaluationError):
        accessor.set("male")


# =========================================================================== #
# ModelAccessor.delete()
# =========================================================================== #


def test_delete__unsets_scalar_field(patient):
    patient.gender = "male"
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    accessor.delete()
    assert patient.gender is None


def test_delete__raises_when_deleting_required_field(patient):
    accessor = ModelAccessor(RootAccessor(patient), "birthDate", "birthDate", None)
    with pytest.raises(FHIRPathEvaluationError):
        accessor.delete()


def test_delete__removes_indexed_entry_from_list(named_patient):
    remaining = named_patient.name[1]
    accessor = ModelAccessor(RootAccessor(named_patient), "name", "name", 0)
    accessor.delete()
    assert named_patient.name == [remaining]


def test_delete__unsets_field_when_removing_last_list_entry(patient):
    patient.name = [HumanName(family="Solo")]
    accessor = ModelAccessor(RootAccessor(patient), "name", "name", 0)
    accessor.delete()
    assert patient.name is None


def test_delete__raises_for_out_of_range_index(named_patient):
    accessor = ModelAccessor(RootAccessor(named_patient), "name", "name", 5)
    with pytest.raises(FHIRPathEvaluationError):
        accessor.delete()


# =========================================================================== #
# DictAccessor.delete()
# =========================================================================== #


def test_delete__removes_key_from_dict():
    data = {"gender": "female"}
    accessor = DictAccessor(RootAccessor(data), "gender", "gender", None)
    accessor.delete()
    assert "gender" not in data


def test_delete__does_not_raise_for_missing_dict_key():
    data = {}
    accessor = DictAccessor(RootAccessor(data), "gender", "gender", None)
    accessor.delete()  # should not raise
    assert "gender" not in data


def test_delete__raises_on_immutable_mapping():
    data = MappingProxyType({"gender": "female"})
    accessor = DictAccessor(RootAccessor(data), "gender", "gender", None)
    with pytest.raises(FHIRPathEvaluationError):
        accessor.delete()


# =========================================================================== #
# ModelAccessor.insert()
# =========================================================================== #


def test_insert__appends_value_to_list_field(patient):
    patient.telecom = ["555-0123"]
    accessor = ModelAccessor(RootAccessor(patient), "telecom", "telecom", None)
    accessor.insert("555-0456", at=1)
    assert patient.telecom == ["555-0123", "555-0456"]


def test_insert__inserts_at_beginning_of_list(patient):
    patient.telecom = ["555-0456"]
    accessor = ModelAccessor(RootAccessor(patient), "telecom", "telecom", None)
    accessor.insert("555-0123", at=0)
    assert patient.telecom == ["555-0123", "555-0456"]


def test_insert__raises_for_scalar_field(patient):
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    with pytest.raises(FHIRPathEvaluationError):
        accessor.insert("male", at=0)


def test_insert__raises_for_negative_index(patient):
    accessor = ModelAccessor(RootAccessor(patient), "telecom", "telecom", None)
    with pytest.raises(FHIRPathEvaluationError):
        accessor.insert("555-0123", at=-1)


def test_insert__raises_for_index_beyond_current_length(patient):
    patient.telecom = ["555-0123"]
    accessor = ModelAccessor(RootAccessor(patient), "telecom", "telecom", None)
    with pytest.raises(FHIRPathEvaluationError):
        accessor.insert("555-0456", at=5)


def test_insert__initializes_list_when_field_currently_none(patient):
    assert patient.note is None
    accessor = ModelAccessor(RootAccessor(patient), "note", "note", None)
    accessor.insert("first note", at=0)
    assert patient.note == ["first note"]


# =========================================================================== #
# DictAccessor.insert()
# =========================================================================== #


def test_insert__appends_value_into_dict_list():
    data = {"telecom": ["555-0123"]}
    accessor = DictAccessor(RootAccessor(data), "telecom", "telecom", None)
    accessor.insert("555-0456", at=1)
    assert data["telecom"] == ["555-0123", "555-0456"]


# =========================================================================== #
# ModelAccessor.move()
# =========================================================================== #


def test_move__reorders_list_entries(patient):
    patient.name = [
        HumanName(family="A"),
        HumanName(family="B"),
        HumanName(family="C"),
    ]
    a, b, c = patient.name
    accessor = ModelAccessor(RootAccessor(patient), "name", "name", None)
    accessor.move(0, 2)
    assert patient.name == [b, c, a]


def test_move__is_noop_when_source_equals_destination(named_patient):
    before = list(named_patient.name)
    accessor = ModelAccessor(RootAccessor(named_patient), "name", "name", None)
    accessor.move(1, 1)
    assert named_patient.name == before


def test_move__raises_for_scalar_field(patient):
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    with pytest.raises(FHIRPathEvaluationError):
        accessor.move(0, 1)


def test_move__raises_for_out_of_range_source(named_patient):
    accessor = ModelAccessor(RootAccessor(named_patient), "name", "name", None)
    with pytest.raises(FHIRPathEvaluationError):
        accessor.move(5, 0)


def test_move__raises_for_out_of_range_destination(named_patient):
    accessor = ModelAccessor(RootAccessor(named_patient), "name", "name", None)
    with pytest.raises(FHIRPathEvaluationError):
        accessor.move(0, 5)


def test_move__raises_when_field_has_no_list_present(patient):
    accessor = ModelAccessor(RootAccessor(patient), "note", "note", None)
    with pytest.raises(FHIRPathEvaluationError):
        accessor.move(0, 1)


# =========================================================================== #
# ModelAccessor.exists()
# =========================================================================== #


def test_exists__true_for_present_scalar(patient):
    patient.gender = "female"
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    assert accessor.exists() is True


def test_exists__false_for_absent_scalar(patient):
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    assert accessor.exists() is False


def test_exists__true_for_valid_index(named_patient):
    accessor = ModelAccessor(RootAccessor(named_patient), "name", "name", 1)
    assert accessor.exists() is True


def test_exists__false_for_out_of_range_index(named_patient):
    accessor = ModelAccessor(RootAccessor(named_patient), "name", "name", 5)
    assert accessor.exists() is False


def test_exists__false_when_list_field_currently_none(patient):
    accessor = ModelAccessor(RootAccessor(patient), "note", "note", 0)
    assert accessor.exists() is False


# =========================================================================== #
# ModelAccessor.construct()
# =========================================================================== #


def test_construct__returns_constructed_model_for_complex_field(patient):
    accessor = ModelAccessor(RootAccessor(patient), "name", "name", None)
    constructed = accessor.construct()
    assert isinstance(constructed, HumanName)


def test_construct__returns_none_for_primitive_field(patient):
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    assert accessor.construct() is None


def test_construct__returns_none_for_dict_accessor():
    accessor = DictAccessor(RootAccessor({}), "name", "name", None)
    assert accessor.construct() == {}


# =========================================================================== #
# ModelAccessor.snapshot() / ModelAccessor.restore()
# =========================================================================== #


def test_snapshot__returns_deep_copy_independent_of_live_field(named_patient):
    accessor = ModelAccessor(RootAccessor(named_patient), "name", "name", None)
    snapshot = accessor.snapshot()
    named_patient.name[0].family = "Changed"
    assert snapshot[0].family == "Smith"


def test_restore__reverts_field_to_snapshotted_state(named_patient):
    accessor = ModelAccessor(RootAccessor(named_patient), "name", "name", None)
    snapshot = accessor.snapshot()
    accessor.delete()
    accessor.restore(snapshot)
    assert [n.family for n in named_patient.name] == ["Smith", "Smith"]


# =========================================================================== #
# ModelAccessor/DictAccessor properties
# =========================================================================== #


def test_cardinality__scalar_optional_field_reports_zero_one(patient):
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    assert accessor.cardinality == Cardinality(0, 1)


def test_cardinality__required_scalar_field_reports_one_one(patient):
    accessor = ModelAccessor(RootAccessor(patient), "birthDate", "birthDate", None)
    assert accessor.cardinality == Cardinality(1, 1)


def test_cardinality__unconstrained_list_field_reports_zero_unbounded(patient):
    accessor = ModelAccessor(RootAccessor(patient), "telecom", "telecom", None)
    assert accessor.cardinality == Cardinality(0, None)


def test_cardinality__list_field_with_max_length_reports_bounded_max(patient):
    accessor = ModelAccessor(RootAccessor(patient), "name", "name", None)
    assert accessor.cardinality == Cardinality(0, 3)


def test_cardinality__untyped_dict_accessor_reports_zero_one():
    accessor = DictAccessor(RootAccessor({}), "gender", "gender", None)
    assert accessor.cardinality == Cardinality(0, 1)


def test_is_list__true_for_list_annotated_model_field(patient):
    accessor = ModelAccessor(RootAccessor(patient), "name", "name", None)
    assert accessor.is_list is True


def test_is_list__false_for_scalar_model_field(patient):
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    assert accessor.is_list is False


def test_is_list__infers_true_from_present_list_value_on_dict_accessor():
    accessor = DictAccessor(RootAccessor({"telecom": ["555-0123"]}), "telecom", "telecom", None)
    assert accessor.is_list is True


def test_is_list__infers_false_from_scalar_value_on_dict_accessor():
    accessor = DictAccessor(RootAccessor({"gender": "female"}), "gender", "gender", None)
    assert accessor.is_list is False


def test_is_list__caches_result_after_first_access(patient):
    accessor = ModelAccessor(RootAccessor(patient), "name", "name", None)
    first = accessor.is_list
    patient.name = "not actually a list any more"  # bypasses validation on assignment
    assert accessor.is_list == first


def test_fhir_type__returns_complex_type_name_for_model_field(patient):
    accessor = ModelAccessor(RootAccessor(patient), "name", "name", None)
    assert accessor.fhir_type == "HumanName"


def test_fhir_type__returns_none_for_primitive_field(patient):
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    assert accessor.fhir_type is None


def test_fhir_type__returns_none_for_dict_accessor():
    accessor = DictAccessor(RootAccessor({}), "name", "name", None)
    assert accessor.fhir_type is None


def test_field_info__returns_field_info_for_model_accessor(patient):
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    assert accessor.field_info is not None
    assert accessor.field_info is type(patient).model_fields["gender"]


def test_field_info__returns_none_for_unknown_field_on_plain_object(plain_object):
    accessor = ModelAccessor(RootAccessor(plain_object), "value", "value", None)
    assert accessor.field_info is None


def test_field_info__returns_none_for_dict_accessor():
    accessor = DictAccessor(RootAccessor({}), "gender", "gender", None)
    assert accessor.field_info is None


# =========================================================================== #
# __repr__
# =========================================================================== #


def test_repr__includes_container_type_and_field_name(patient):
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    text = repr(accessor)
    assert "ModelAccessor" in text
    assert "Patient" in text
    assert "gender" in text


def test_repr__includes_index_when_present(named_patient):
    accessor = ModelAccessor(RootAccessor(named_patient), "name", "name", 1)
    assert "[1]" in repr(accessor)


def test_repr__omits_index_brackets_when_absent(patient):
    accessor = ModelAccessor(RootAccessor(patient), "gender", "gender", None)
    assert "[" not in repr(accessor)


# --------------------------------------------------------------------------- #
# Type-choice elements
# --------------------------------------------------------------------------- #


@pytest.fixture
def raw_observation() -> dict:
    return {
        "resourceType": "Observation",
        "status": "final",
        "code": {"text": "c"},
        "valueQuantity": {"value": 5},
        "component": [{"code": {"text": "d"}, "valueString": "s"}],
        "contained": [{"resourceType": "Observation", "valueBoolean": True}],
    }


@pytest.fixture
def typed_root(raw_observation) -> RootAccessor:
    return RootAccessor(raw_observation, model=R4Observation)


def test_allow_typed_choice_names__allows_within_block_only():
    assert typed_choice_names_allowed() is False
    with allow_typed_choice_names():
        assert typed_choice_names_allowed() is True
    assert typed_choice_names_allowed() is False


def test_typed_choice_names_allowed__follows_configuration():
    with override_config(fhirpath_typed_choice_names=True):
        assert typed_choice_names_allowed() is True


def test_dict_accessor_resolve__base_name_finds_present_typed_key(typed_root):
    accessor = typed_root.child("value")
    assert accessor.field == "valueQuantity"
    assert accessor.get() == {"value": 5}
    assert accessor.typed_choice is None


def test_dict_accessor_resolve__base_name_finds_shadow_key():
    root = RootAccessor(
        {"resourceType": "Observation", "_valueString": {"id": "x"}}, model=R4Observation
    )
    assert root.child("value").field == "_valueString"


def test_dict_accessor_resolve__base_name_without_value_reads_empty():
    root = RootAccessor({"resourceType": "Observation"}, model=R4Observation)
    assert root.child("value").get() is None


def test_dict_accessor_resolve__typed_name_is_reported(typed_root):
    accessor = typed_root.child("valueQuantity")
    spec, type_name = accessor.typed_choice
    assert (spec.base, type_name) == ("value", "Quantity")
    assert accessor.get() == {"value": 5}


def test_dict_accessor_resolve__base_name_value_model_is_member_type(typed_root):
    assert typed_root.child("value")._value_model is R4Quantity


def test_dict_accessor_resolve__nested_element_uses_field_model(typed_root):
    component = typed_root.child("component").at(0)
    assert component.child("value").get() == "s"


def test_dict_accessor_resolve__contained_resource_uses_its_resource_type(typed_root):
    contained = typed_root.child("contained").at(0)
    assert contained.child("value").get() is True


def test_dict_accessor_resolve__untyped_mapping_keeps_plain_keys(raw_observation):
    root = RootAccessor(raw_observation)
    assert root.child("value").get() is None
    assert root.child("valueQuantity").typed_choice is None
    assert root.child("valueQuantity").get() == {"value": 5}


# --------------------------------------------------------------------------- #
# Primitive id and extension in raw mappings
# --------------------------------------------------------------------------- #


@pytest.fixture
def raw_patient():
    return {
        "resourceType": "Patient",
        "birthDate": "1974-12-25",
        "_birthDate": {"id": "b", "extension": [{"url": "u", "valueString": "x"}]},
        "name": [
            {
                "given": ["A", "B"],
                "_given": [None, {"extension": [{"url": "g", "valueInteger": 2}]}],
            }
        ],
        "_active": {"extension": [{"url": "a", "valueBoolean": True}]},
        "gender": "male",
    }


@pytest.fixture
def patient_root(raw_patient):
    return RootAccessor(raw_patient, model=R4Patient)


def test_child__primitive_extension_reads_underscore_key(patient_root):
    extension = patient_root.child("birthDate").child("extension")
    assert extension.field == "extension"
    assert extension.get() == [{"url": "u", "valueString": "x"}]


def test_child__primitive_id_reads_underscore_key(patient_root):
    assert patient_root.child("birthDate").child("id").get() == "b"


def test_child__primitive_extension_value_resolves_type_choice(patient_root):
    extension = patient_root.child("birthDate").child("extension").at(0)
    assert extension.child("value").get() == "x"


def test_child__list_primitive_extension_reads_entry_at_same_index(patient_root):
    given = patient_root.child("name").at(0).child("given")
    assert given.at(1).child("extension").get() == [{"url": "g", "valueInteger": 2}]
    assert given.at(0).child("extension").get() is None


def test_child__primitive_without_underscore_key_has_no_extension(patient_root):
    assert patient_root.child("gender").child("extension").get() is None


def test_child__primitive_with_only_extension_resolves_its_value_type(patient_root):
    extension = patient_root.child("active").child("extension").at(0)
    assert extension.child("value").get() is True


def test_child__model_in_mapping_is_not_treated_as_primitive(patient):
    root = RootAccessor({"source": patient})
    assert root.child("source").child("id").get() == patient.id


def test_allow_unknown_elements__allows_within_block_only():
    assert unknown_elements_allowed() is False
    with allow_unknown_elements():
        assert unknown_elements_allowed() is True
    assert unknown_elements_allowed() is False


def test_unknown_elements_allowed__follows_configuration():
    with override_config(fhirpath_unknown_elements=True):
        assert unknown_elements_allowed() is True


@pytest.fixture
def fhir_patient():
    return R4Patient(name=[{"given": ["Alice"]}])


def test_element_accessor_lacks__is_true_for_element_unknown_to_model(fhir_patient):
    assert RootAccessor(fhir_patient).lacks("namexyz") is True


def test_element_accessor_lacks__is_false_for_element_of_model(fhir_patient):
    assert RootAccessor(fhir_patient).lacks("birthDate") is False


def test_element_accessor_lacks__checks_entries_of_list_element(fhir_patient):
    name = RootAccessor(fhir_patient).child("name")
    assert name.lacks("given1") is True
    assert name.lacks("given") is False


def test_element_accessor_lacks__checks_declared_model_of_absent_element(
    fhir_patient,
):
    contact = RootAccessor(fhir_patient).child("contact")
    assert contact.lacks("namexyz") is True
    assert contact.lacks("relationship") is False


def test_element_accessor_lacks__is_false_for_untyped_mapping():
    assert RootAccessor({"name": "x"}).lacks("namexyz") is False


def test_element_accessor_lacks__is_false_for_plain_object():
    assert RootAccessor("abc").lacks("namexyz") is False


def test_element_accessor_lacks__is_false_for_model_allowing_extra_fields():
    class Open(BaseModel):
        model_config = ConfigDict(extra="allow")

    assert RootAccessor(Open()).lacks("anything") is False


def test_element_accessor_lacks__is_false_for_loose_location(fhir_patient):
    assert RootAccessor(fhir_patient).loosened().lacks("namexyz") is False


def test_element_accessor_loosened__is_inherited_by_child_locations(fhir_patient):
    name = RootAccessor(fhir_patient).loosened().child("name")
    assert name.loose is True
    assert name.lacks("given1") is False


def test_element_accessor_loosened__leaves_original_unchanged(fhir_patient):
    accessor = RootAccessor(fhir_patient)
    accessor.loosened()
    assert accessor.loose is False


def test_element_accessor_lacks__checks_every_type_of_choice_base_name():
    observation = R4Observation(status="final", code={"text": "x"}, valueString="a")
    value = RootAccessor(observation).child("value")
    assert value.lacks("unit") is False
    assert value.lacks("namexyz") is True


def test_element_accessor_lacks__is_false_for_abstract_resource_element():
    patient = R4Patient(contained=[{"resourceType": "Basic", "code": {"text": "x"}}])
    contained = RootAccessor(patient).child("contained")
    assert contained.lacks("namexyz") is False


def test_element_accessor_lacks__checks_model_of_raw_resource():
    resource = {"resourceType": "Patient"}
    accessor = RootAccessor(resource, model=R4Patient)
    assert accessor.lacks("namexyz") is True
    assert accessor.lacks("name") is False


# --------------------------------------------------------------------------- #
# Primitives without a value in raw mappings
# --------------------------------------------------------------------------- #


@pytest.fixture
def valueless_given_root():
    return RootAccessor(
        {
            "resourceType": "Patient",
            "name": [
                {
                    "given": [None, "James", None],
                    "_given": [{"extension": [{"url": "u", "valueString": "x"}]}],
                }
            ],
            "_birthDate": {"id": "b"},
        },
        model=R4Patient,
    )


def test_valueless_primitive__builds_list_entry_from_underscore_key(valueless_given_root):
    given = valueless_given_root.child("name").at(0).child("given")
    primitive = given.at(0).valueless_primitive()
    assert type(primitive).__name__ == "String"
    assert primitive.value is None
    assert primitive.extension == [{"url": "u", "valueString": "x"}]


def test_valueless_primitive__none_for_entry_without_elements(valueless_given_root):
    given = valueless_given_root.child("name").at(0).child("given")
    assert given.at(2).valueless_primitive() is None


def test_valueless_primitive__builds_single_primitive_from_underscore_key(
    valueless_given_root,
):
    primitive = valueless_given_root.child("birthDate").valueless_primitive()
    assert primitive.value is None
    assert primitive.id == "b"


def test_valueless_primitive__lists_entries_of_absent_list_value():
    root = RootAccessor(
        {"name": [{"_given": [{"id": "g"}, None]}]}, model=R4Patient
    )
    entries = root.child("name").at(0).child("given").valueless_primitive()
    assert [entry.id if entry else None for entry in entries] == ["g", None]


def test_valueless_primitive__none_without_a_primitive_model():
    root = RootAccessor({"_status": {"id": "s"}})
    assert root.child("status").valueless_primitive() is None


def test_typed_value__gives_json_primitive_its_declared_primitive_model():
    accessor = RootAccessor(
        {"effectivePeriod": {"start": "2001-05-06"}}, model=R4Observation
    ).child("effective").child("start")
    typed = accessor.typed_value("2001-05-06")
    assert type(typed).__name__ == "DateTime"
    assert typed.value == "2001-05-06"


def test_typed_value__converts_json_number_to_declared_decimal():
    accessor = RootAccessor({"value": 185}, model=R4Quantity).child("value")
    typed = accessor.typed_value(185)
    assert type(typed).__name__ == "Decimal"
    assert typed.value == 185 and not isinstance(typed.value, int)


def test_typed_value__gives_type_choice_member_its_primitive_model():
    accessor = RootAccessor(
        {"effectiveDateTime": "2001-05-06"}, model=R4Observation
    ).child("effective")
    assert type(accessor.typed_value("2001-05-06")).__name__ == "DateTime"


def test_typed_value__keeps_value_that_is_invalid_for_declared_model():
    accessor = RootAccessor({"value": "x"}, model=R4Quantity).child("value")
    assert accessor.typed_value("x") == "x"


def test_typed_value__keeps_value_without_declared_model():
    accessor = RootAccessor({"status": "final"}).child("status")
    assert accessor.typed_value("final") == "final"


def test_typed_value__keeps_value_read_from_model(patient):
    accessor = RootAccessor(patient).child("gender")
    assert accessor.typed_value("female") == "female"


def test_models_lack__is_true_only_when_every_model_lacks_element():
    assert models_lack([R4Period], "unit") is True
    assert models_lack([R4Period, R4Quantity], "unit") is False


def test_models_lack__is_false_without_models():
    assert models_lack([], "unit") is False


def test_models_lack__is_false_for_abstract_resource_types():
    resource = get_fhir_type("Resource", "R4")
    assert models_lack([resource], "namexyz") is False
