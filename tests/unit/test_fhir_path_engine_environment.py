from fhircraft.fhir.path.collection import FHIRPathCollection
import pytest

from fhircraft.fhir.path.engine.environment import *
from fhircraft.fhir.path.engine.core import Invocation, Element, FHIRPathCollectionItem
from fhircraft.fhir.path.engine.filtering import Select
from fhircraft.exceptions import FHIRPathEvaluationError, FHIRPathException
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.resources.base import FHIRBaseModel


class MockPatient(FHIRBaseModel):
    _kind = "resource"
    _type = "Patient"
    id: str
    contained: list


class MockReference(FHIRBaseModel):
    _kind = "complex-type"

    reference: str


class MockObservation(FHIRBaseModel):
    _kind = "resource"
    _type = "Observation"
    subject: MockReference


# -------------
# Environment variables
# -------------


def test_env_variable_returns_value():
    value = 42
    collection = [FHIRPathCollectionItem(value="another-value")]
    result = EnvironmentVariable("%variable").evaluate(
        FHIRPathCollection(collection),
        FHIRPathEnvironment.from_environmental(variable=value),
    )
    result = result[0] if len(result) == 1 else result
    assert result == value


def test_env_variable_preserves_collection_provenance():
    items = FHIRPathCollection([FHIRPathCollectionItem(value="one")])
    environment = FHIRPathEnvironment.from_environmental(variable=items)
    assert EnvironmentVariable("%variable").evaluate(FHIRPathCollection(), environment) is items


def test_contextual_this_keeps_list_valued_item_as_one_item():
    environment = FHIRPathEnvironment.empty().with_context([1, 2], 0)
    assert ContextualThis().evaluate(FHIRPathCollection(), environment) == [[1, 2]]


def test_env_variable_raises_error_out_of_context():
    collection = [FHIRPathCollectionItem(value="another-value")]
    with pytest.raises(FHIRPathEvaluationError):
        EnvironmentVariable("%variable").evaluate(
            FHIRPathCollection(collection), FHIRPathEnvironment.empty()
        )


def test_env_variable_string_representation():
    assert str(EnvironmentVariable("%variable")) == "%variable"


def test_default_context_variable_is_set():
    reference = MockReference(reference="patient-1")
    observation = MockObservation(subject=reference)
    patient = MockPatient(id="patient-1", contained=[observation])  # type: ignore
    assert EnvironmentVariable("%context").single(patient) == patient
    assert EnvironmentVariable("%context").single(observation) == observation
    assert EnvironmentVariable("%context").single(reference) == reference


def test_default_resource_variable_is_set():
    reference = MockReference(reference="patient-1")
    observation = MockObservation(subject=reference)
    patient = MockPatient(id="patient-1", contained=[observation])  # type: ignore
    assert EnvironmentVariable("%resource").single(patient) == patient
    assert EnvironmentVariable("%resource").single(observation) == observation
    assert EnvironmentVariable("%resource").single(reference) == observation


def test_nested_environment_calls():
    reference = MockReference(reference="patient-1")
    observation = MockObservation(subject=reference)
    assert (
        Invocation(
            Element("subject"),
            Select(EnvironmentVariable("%resource")),
        ).single(observation)
        == observation
    )


def test_default_root_resource_variable_is_set():
    reference = MockReference(reference="patient-1")
    observation = MockObservation(subject=reference)
    patient = MockPatient(id="patient-1", contained=[observation])  # type: ignore
    assert EnvironmentVariable("%rootResource").single(patient) == patient
    assert EnvironmentVariable("%rootResource").single(observation) == patient
    assert EnvironmentVariable("%rootResource").single(reference) == patient


def test_default_ucum_variable_is_set():
    value = 42
    assert EnvironmentVariable("%ucum").single(value) == "http://unitsofmeasure.org"


def test_default_loinc_variable_is_set():
    assert EnvironmentVariable("%loinc").single(42) == "http://loinc.org"


def test_default_sct_variable_is_set():
    assert EnvironmentVariable("%sct").single(42) == "http://snomed.info/sct"


def test_env_variable_resolves_dynamic_value_set_url():
    assert (
        EnvironmentVariable("%`vs-administrative-gender`").single(42)
        == "http://hl7.org/fhir/ValueSet/administrative-gender"
    )


def test_env_variable_resolves_dynamic_extension_url():
    assert (
        EnvironmentVariable("%`ext-patient-birthTime`").single(42)
        == "http://hl7.org/fhir/StructureDefinition/patient-birthTime"
    )


def test_env_variable_delimited_string_representation_is_preserved():
    assert str(EnvironmentVariable("%`vs-gender`")) == "%`vs-gender`"


# -------------
# $this
# -------------


def test_contextual_this_returns_value():
    value = 42
    collection = [FHIRPathCollectionItem(value="another-value")]
    environment = FHIRPathEnvironment.empty()
    environment.set_contextual("$this", value)
    result = ContextualThis().evaluate(FHIRPathCollection(collection), environment)
    result = result[0] if len(result) == 1 else result
    assert result == value


def test_contextual_this_fallback_value():
    collection = [FHIRPathCollectionItem(value="another-value")]
    result = ContextualThis().evaluate(
        FHIRPathCollection(collection), FHIRPathEnvironment.empty()
    )
    assert result == collection


def test_contextual_this_string_representation():
    assert str(ContextualThis()) == "$this"


# -------------
# $index
# -------------


def test_contextual_index_returns_value():
    value = 1
    collection = [FHIRPathCollectionItem(value="another-value")]
    environment = FHIRPathEnvironment.empty()
    environment.set_contextual("$index", value)
    result = ContextualIndex().evaluate(FHIRPathCollection(collection), environment)
    result = result[0] if len(result) == 1 else result
    assert result == value


def test_contextual_index_raises_error_out_of_context():
    collection = [FHIRPathCollectionItem(value="another-value")]
    with pytest.raises(FHIRPathException):
        ContextualIndex().evaluate(
            FHIRPathCollection(collection), FHIRPathEnvironment.empty()
        )


def test_contextual_index_string_representation():
    assert str(ContextualIndex()) == "$index"


# -------------
# $total
# -------------


def test_contextual_total_returns_value():
    value = 1
    collection = [FHIRPathCollectionItem(value="another-value")]
    environment = FHIRPathEnvironment.empty()
    environment.set_contextual("$total", value)
    result = ContextualTotal().evaluate(FHIRPathCollection(collection), environment)
    result = result[0] if len(result) == 1 else result
    assert result == value


def test_contextual_total_raises_error_out_of_context():
    collection = [FHIRPathCollectionItem(value="another-value")]
    with pytest.raises(FHIRPathException):
        ContextualTotal().evaluate(
            FHIRPathCollection(collection), FHIRPathEnvironment.empty()
        )


def test_contextual_total_string_representation():
    assert str(ContextualTotal()) == "$total"
