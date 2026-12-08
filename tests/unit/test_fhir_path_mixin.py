"""Tests for the public FHIRPathMixin interface: ``model.query`` and ``model.patch``."""

import pytest

from fhircraft.exceptions import FHIRPathEvaluationError
from fhircraft.fhir.path.patch import FHIRPatch
from fhircraft.fhir.path import parse_fhirpath
from fhircraft import R5


@pytest.fixture
def patient():
    return R5.Patient(
        gender="male",
        name=[
            R5.HumanName(use="official", family="Doe", given=["John"]),
            R5.HumanName(use="nickname", family="Smith"),
        ],
        telecom=[
            R5.ContactPoint(system="phone", value="555-0100"),
            R5.ContactPoint(system="fax", value="555-0199"),
        ],
    )


# --------------------------------------------------------------------------- #
# query
# --------------------------------------------------------------------------- #


def test_query__returns_list_of_values(patient):
    assert patient.query("Patient.name.family") == ["Doe", "Smith"]


def test_query__returns_empty_list_when_nothing_matches(patient):
    assert patient.query("Patient.birthDate") == []


def test_query__supports_functions_and_filters(patient):
    assert patient.query("Patient.telecom.where(system='phone').value") == ["555-0100"]
    assert patient.query("Patient.name.count()") == [2]
    assert patient.query("Patient.name.first().use") == ["official"]
    assert patient.query("Patient.birthDate.exists()") == [False]


def test_query__accepts_environment_variables(patient):
    from fhircraft.fhir.path.engine.core import FHIRPathCollectionItem

    result = patient.query(
        "Patient.name.where(use = %use).family",
        use="nickname",
    )
    assert result == ["Smith"]


def test_query__does_not_mutate_model(patient):
    before = patient.model_dump()
    patient.query("Patient.address.line[3]")
    assert patient.model_dump() == before


def test_query__initializes_fhir_context_without_output(patient, capsys):
    patient.id = "patient-1"
    capsys.readouterr()
    assert patient.query("%resource.id") == ["patient-1"]
    assert patient.query("%context.id") == ["patient-1"]
    assert patient.query("%rootResource.id") == ["patient-1"]
    assert capsys.readouterr().out == ""


def test_query__uses_nearest_and_root_resource_for_contained_resource():
    patient = R5.Patient(
        id="outer",
        contained=[R5.Patient(id="inner", gender="female")],
        managingOrganization={"reference": "#inner"},  # type: ignore
    )
    assert patient.contained
    contained = patient.contained[0]
    assert contained.query("%context.id") == ["inner"]
    assert contained.query("%resource.id") == ["inner"]
    assert contained.query("%rootResource.id") == ["outer"]
    assert patient.query("Patient.contained.select(%resource.id)") == ["outer"]


def test_query__function_arguments_are_evaluated_against_context(patient):
    assert sorted(patient.query("name.given.combine(name.family)")) == [
        "Doe",
        "John",
        "Smith",
    ]
    assert patient.query("name.family.first().substring(0, %context.name.count())") == [
        "Do"
    ]


def test_query__scoped_function_arguments_are_evaluated_against_each_item(patient):
    assert patient.query("name.where(use = 'official').family") == ["Doe"]
    assert patient.query("name.select(family.combine($index.toString()))") == [
        "Doe",
        "0",
        "Smith",
        "1",
    ]


def test_query__evaluates_collection_environment_values(patient):
    assert patient.query("%items.count()", items=[1, 2]) == [2]
    assert patient.query("%items.count()", items=[]) == [0]


def test_query__allows_scalar_variable_named_environment(patient):
    assert patient.query("%environment", environment="test") == ["test"]


def test_patch__uses_resource_environment(patient):
    patient.id = "patient-1"
    patient.patch.replace("Patient.gender.where(%resource.id = 'patient-1')", "female")
    assert patient.gender == "female"


# --------------------------------------------------------------------------- #
# patch
# --------------------------------------------------------------------------- #


def test_patch__is_fhir_patch_bound_to_model(patient):
    assert isinstance(patient.patch, FHIRPatch)


def test_patch_add__appends_to_repeating_element_and_coerces_dicts(patient):
    patient.patch.add("Patient.name", {"family": "Roe"})
    assert patient.query("Patient.name.family") == ["Doe", "Smith", "Roe"]
    assert type(patient.name[2]) is type(patient.name[0])


def test_patch_add__creates_missing_parents(patient):
    patient.patch.add("Patient.address[0].line", "1 Main St")
    assert patient.query("Patient.address.line") == ["1 Main St"]


def test_patch_add__assigns_single_valued_element():
    patient = R5.Patient()
    patient.patch.add("Patient.birthDate", "1990-05-15")
    assert patient.query("Patient.birthDate") == ["1990-05-15"]


def test_patch_insert__at_index(patient):
    patient.patch.insert("Patient.name", {"family": "Mid"}, 1)
    assert patient.query("Patient.name.family") == ["Doe", "Mid", "Smith"]


def test_patch_insert__rejects_single_valued_element(patient):
    with pytest.raises(FHIRPathEvaluationError):
        patient.patch.insert("Patient.gender", "female", 0)


def test_patch_replace__overwrites_every_match(patient):
    patient.patch.replace("Patient.name.family", "Roe")
    assert patient.query("Patient.name.family") == ["Roe", "Roe"]


def test_patch_replace__raises_when_nothing_matches(patient):
    with pytest.raises(FHIRPathEvaluationError):
        patient.patch.replace("Patient.birthDate", "1990-05-15")


def test_patch_delete__removes_matched_elements(patient):
    patient.patch.delete("Patient.telecom.where(system='fax')")
    assert patient.query("Patient.telecom.system") == ["phone"]


def test_patch_delete__removing_last_entry_unsets_field(patient):
    patient.patch.delete("Patient.telecom")
    assert patient.telecom in (None, [])


def test_patch_delete__raises_when_nothing_matches(patient):
    with pytest.raises(FHIRPathEvaluationError):
        patient.patch.delete("Patient.birthDate")


def test_patch_move__reorders_repeating_element(patient):
    patient.patch.move("Patient.name", 0, 1)
    assert patient.query("Patient.name.family") == ["Smith", "Doe"]


def test_patch_move__out_of_range_raises_and_leaves_model_intact(patient):
    with pytest.raises(FHIRPathEvaluationError):
        patient.patch.move("Patient.name", 0, 5)
    assert patient.query("Patient.name.family") == ["Doe", "Smith"]


def test_patch__failed_operation_is_rolled_back(patient):
    before = patient.model_dump()
    with pytest.raises(FHIRPathEvaluationError):
        patient.patch.insert("Patient.name", {"family": "X"}, 9)
    assert patient.model_dump() == before


def test_patch__fluent_chained_operations(patient):
    patient.patch.add("Patient.name", {"family": "Mid"}).replace(
        "Patient.name.family[1]", "Roe"
    ).delete("Patient.name.where(family='Doe')")
    assert patient.query("Patient.name.family") == ["Roe", "Mid"]
