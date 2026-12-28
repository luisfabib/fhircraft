from fhircraft.fhir.path.collection import FHIRPathCollection
from typing import Union

import pytest
from pydantic import BaseModel

from fhircraft.fhir.path.engine.core import *
from fhircraft.fhir.path.engine.navigation import *
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.path.utils import parse_fhirpath
from fhircraft.fhir.resources.datatypes.R4.complex import Element as El, Extension
from fhircraft.fhir.resources.datatypes.R4.core import Specimen

env = FHIRPathEnvironment.empty()


# -------------
# Children
# -------------


def test_children_returns_empty_for_empty_collection():
    collection = []
    result = Children().evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_children_returns_correct_elements_model():
    class Resource(BaseModel):
        fieldA: int
        fieldB: int
        fieldC: int

    resource = Resource(fieldA=1, fieldB=2, fieldC=3)
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Children().evaluate(FHIRPathCollection(collection), env)
    assert result[0] == 1
    assert result[1] == 2
    assert result[2] == 3


def test_children_returns_correct_elements_dict():
    class Resource(BaseModel):
        fieldA: int
        fieldB: int
        fieldC: int

    resource = Resource(fieldA=1, fieldB=2, fieldC=3).model_dump()
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Children().evaluate(FHIRPathCollection(collection), env)
    assert result[0] == 1
    assert result[1] == 2
    assert result[2] == 3


def test_children_string_representation():
    expression = Children()
    assert str(expression) == "children()"


# -------------
# Descendants
# -------------


def test_decendants_returns_empty_for_empty_collection():
    collection = []
    result = Descendants().evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_descendants_returns_correct_elements():
    class Resource(BaseModel):
        fieldA: int
        fieldB: int
        fieldC: int
        subfield: Union["Resource", None] = None

    resource = Resource(
        fieldA=1, fieldB=2, fieldC=3, subfield=Resource(fieldA=4, fieldB=5, fieldC=6)
    )
    collection = [FHIRPathCollectionItem(value=resource)]
    result = Descendants().evaluate(FHIRPathCollection(collection), env)
    assert result[0] == 1
    assert result[1] == 2
    assert result[2] == 3
    assert result[3] == resource.subfield
    assert result[4] == 4
    assert result[5] == 5
    assert result[6] == 6
    assert result[5] == 5
    assert result[6] == 6


def test_descendants__keeps_nodes_equal_to_other_nodes():
    resource = {"a": {"code": "x"}, "b": {"code": "x"}}
    result = Descendants().evaluate(
        FHIRPathCollection([FHIRPathCollectionItem(value=resource)]), env
    )
    assert list(result) == [{"code": "x"}, {"code": "x"}, "x", "x"]


def test_descendants_string_representation():
    expression = Descendants()
    assert str(expression) == "descendants()"


@pytest.fixture
def specimen():
    return Specimen(
        identifier=[{"value": "1"}], parent=[{"reference": "Specimen/1"}]
    )


def test_children__allows_elements_unknown_to_some_children(specimen):
    result = parse_fhirpath("children().reference").values(specimen)
    assert result == ["Specimen/1"]


def test_children__allows_elements_unknown_to_every_child(specimen):
    assert parse_fhirpath("children().namexyz").values(specimen) == []


def test_descendants__allows_elements_unknown_to_descendants_in_where(specimen):
    expression = "descendants().where(reference = 'Specimen/1').reference"
    assert parse_fhirpath(expression).values(specimen) == ["Specimen/1"]


def test_children__keeps_locations_of_children(specimen):
    result = Children().evaluate(FHIRPathCollection([specimen]), env)
    assert {item.canonical_path for item in result._items} >= {
        "Specimen.identifier[0]",
        "Specimen.parent[0]",
    }


@pytest.fixture
def raw_patient():
    return {
        "resourceType": "Patient",
        "birthDate": "1974-12-25",
        "_birthDate": {"extension": [{"url": "http://example.org", "valueString": "x"}]},
        "deceasedBoolean": False,
    }


@pytest.fixture
def r4_env():
    return FHIRPathEnvironment.from_environmental(fhirRelease="R4")


def test_children__skips_resource_type_and_primitive_extensions_of_mappings(
    raw_patient, r4_env
):
    result = Children().evaluate(FHIRPathCollection([raw_patient]), r4_env)
    assert list(result) == ["1974-12-25", False]


def test_children__reads_type_choice_elements_of_mappings_by_typed_key(
    raw_patient, r4_env
):
    result = parse_fhirpath("Patient.children()")._evaluate_wrapped(raw_patient, r4_env)
    assert False in list(result)


def test_children__marks_result_as_unordered(specimen):
    result = Children().evaluate(FHIRPathCollection([specimen]), env)
    assert result.unordered is True


def test_descendants__marks_result_as_unordered(specimen):
    result = Descendants().evaluate(FHIRPathCollection([specimen]), env)
    assert result.unordered is True


def test_invocation__keeps_collections_derived_from_children_unordered(specimen):
    result = parse_fhirpath("children().where(reference.exists())")._evaluate_wrapped(
        specimen
    )
    assert result.unordered is True
