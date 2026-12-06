import glob
import json
import os
import pytest
from pydantic import ValidationError

from fhircraft.fhir.resources.datatypes import get_fhir_type

CORE_EXAMPLES_DIRECTORY = f"tests/unit/fixtures/fhir-examples"


def _get_core_example_filenames(version):
    pattern = os.path.join(f"{CORE_EXAMPLES_DIRECTORY}/{version}", "*.json")
    example_files = [
        pytest.param(os.path.abspath(f), id=os.path.basename(f))
        for f in glob.glob(pattern)
    ]
    return example_files


def _assert_core_resource_compliance(fhir_release, filepath):

    with open(filepath, encoding="utf8") as file:
        fhir_resource_data = json.load(file)
    resource_type = fhir_resource_data["resourceType"]
    fhir_model = get_fhir_type(resource_type, fhir_release)

    # Use the code-loaded model to validate the FHIR resource data
    assert (
        instance := fhir_model.model_validate(fhir_resource_data)
    ), "Fhircraft FHIR model failed to validate the example FHIR resource data"
    assert fhir_resource_data == json.loads(
        instance.model_dump_json()
    ), "Fhircraft FHIR model failed to recreate the original FHIR resource data"


@pytest.mark.parametrize("path", _get_core_example_filenames("R4"))
def test_R4_resource_model(path):
    _assert_core_resource_compliance("R4", path)


def test_R4_specimen_rejects_unreferenced_contained_resource():
    path = os.path.join(CORE_EXAMPLES_DIRECTORY, "R4", "specimen-example-isolate.json")
    with open(path, encoding="utf8") as file:
        resource = json.load(file)
    resource["parent"][0]["reference"] = "#different"

    with pytest.raises(ValidationError, match=r"\[dom-3\]"):
        get_fhir_type("Specimen", "R4").model_validate(resource)


def test_R4_plan_definition_rejects_unreferenced_contained_library():
    path = os.path.join(
        CORE_EXAMPLES_DIRECTORY, "R4", "plandefinition-example-cardiology-os.json"
    )
    with open(path, encoding="utf8") as file:
        resource = json.load(file)
    resource["library"][0] = "#different"

    with pytest.raises(ValidationError, match=r"\[dom-3\]"):
        get_fhir_type("PlanDefinition", "R4").model_validate(resource)


@pytest.mark.parametrize("path", _get_core_example_filenames("R4B"))
def test_R4B_resource_model(path):
    _assert_core_resource_compliance("R4B", path)


@pytest.mark.parametrize("path", _get_core_example_filenames("R5"))
def test_R5_resource_model(path):
    _assert_core_resource_compliance("R5", path)


def test_R5_example_scenario_rejects_unknown_instance_reference():
    path = os.path.join(CORE_EXAMPLES_DIRECTORY, "R5", "examplescenario-example.json")
    with open(path, encoding="utf8") as file:
        resource = json.load(file)
    resource["instance"][9]["containedInstance"][1]["instanceReference"] = "missing"

    with pytest.raises(ValidationError, match=r"\[exs-14\]"):
        get_fhir_type("ExampleScenario", "R5").model_validate(resource)
