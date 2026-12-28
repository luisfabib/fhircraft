from fhircraft.fhir.path.collection import FHIRPathCollection
from collections import namedtuple

import pytest

from fhircraft.fhir.path.engine.comparison import *
from fhircraft.fhir.path.engine.core import *
from fhircraft.fhir.path.engine.filtering import *
from fhircraft.fhir.path.engine.literals import Date, Quantity
from fhircraft.fhir.path.engine.math import Polarity
from fhircraft.fhir.path.engine.subsetting import First
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.path.utils import parse_fhirpath
from fhircraft.fhir.resources.base import FHIRBaseModel
from fhircraft.exceptions import (
    FHIRPathEvaluationError,
    FHIRPathRuntimeError,
    FHIRPathTypeError,
)
from fhircraft.fhir.resources.datatypes.R4.core import (
    DomainResource,
    Patient,
    QuestionnaireResponse,
)
from fhircraft.fhir.resources.datatypes.R4.primitive import (
    Canonical,
    DateTime,
    PositiveInt,
    String,
    Uri,
)
from fhircraft.fhir.resources.datatypes.R5.core.canonical_resource import (
    CanonicalResource,
)

env = FHIRPathEnvironment.from_environmental(fhirRelease="R4")


class MockContainedResource(FHIRBaseModel):
    _kind = "resource"
    _type = "Contained"
    id: str


class MockResourceWithContained(FHIRBaseModel):
    _kind = "resource"
    _type = "Resource"
    id: str
    content: list[MockContainedResource]


# -------------
# Where
# -------------


def test_where_returns_empty_for_empty_collection():
    collection = []
    result = Where(
        LessThan(This(), FHIRPathCollection([FHIRPathCollectionItem.wrap(1)]))
    ).evaluate(FHIRPathCollection(collection), env)
    assert result == []


def test_where_returns_valid_items_in_collection_where_true():
    collection = [FHIRPathCollectionItem(value=4), FHIRPathCollectionItem(value=1)]
    result = Where(
        LessThan(This(), FHIRPathCollection([FHIRPathCollectionItem.wrap(3)]))
    ).evaluate(FHIRPathCollection(collection), env)
    assert result == [collection[1]]


def test_where_preserves_original_fhir_environment_for_contained_resource():
    contained = DomainResource(id="contained", language="en")
    other_contained = DomainResource(id="other", language="en")
    resource = CanonicalResource.model_construct(
        id="root",
        contained=[contained, other_contained],
        language="en",
    )
    assert parse_fhirpath("%resource").single(resource) is resource
    result = parse_fhirpath(
        "contained.where(%resource.id = 'root' and %context.id = 'root' "
        "and %rootResource.id = 'root' and id = 'contained')"
    ).single(resource)

    assert result is contained
    assert (
        parse_fhirpath(
            "contained.where(%resource.id = 'root' and %context.id = 'root' "
            "and $index = 1)"
        ).single(resource)
        is other_contained
    )
    assert parse_fhirpath("%resource").single(contained) is contained
    assert parse_fhirpath("%rootResource").single(contained) is resource
    assert parse_fhirpath("%context").single(contained) is contained


def test_where_preserves_fhir_environment_for_primitive_values():
    contained = DomainResource(id="contained", language="en")
    resource = CanonicalResource.model_construct(id="root", contained=[contained])

    result = parse_fhirpath(
        "contained.id.where(%resource.id = 'root' and %context.id = 'root' "
        "and %fhirRelease = 'R5' "
        "and $this = 'contained' and $index = 0)"
    ).single(resource)

    assert result == "contained"


def test_where_string_representation():
    expression = Where(LessThan(Element("field"), Literal(3)))
    assert str(expression) == "where(field < 3)"


# -------------
# Select
# -------------


def test_select_returns_empty_for_empty_collection():
    collection = []
    result = Select(Invocation(This(), Element("field"))).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == []


def test_select_returns_collection_of_projected_elements():
    Resource = namedtuple("Resource", "field")
    collection = [
        FHIRPathCollectionItem(value=Resource(field=123)),
        FHIRPathCollectionItem(value=Resource(field=456)),
    ]
    result = Select(Invocation(This(), Element("field"))).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result[0] == 123
    assert result[1] == 456


def test_select_length_and_endswith():
    from fhircraft.fhir.path import parse_fhirpath

    expr = """'123456789'.select(endsWith(length().toString()))"""
    parse_fhirpath(expr).values(None)


def test_select_string_representation():
    expression = Select(Invocation(Element("field"), Element("subfield")))
    assert str(expression) == "select(field.subfield)"


# -------------
# Repeat
# -------------


def test_repeat_returns_empty_for_empty_collection():
    collection = []
    result = Repeat(Invocation(This(), Element("field"))).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == []


def test_repeat_returns_collection_of_nested_repeating_elements():
    Resource = namedtuple("Resource", ("label", "items"))
    collection = [
        FHIRPathCollectionItem(
            value=Resource(
                label="1",
                items=[
                    Resource(label="1.1", items=[]),
                    Resource(label="1.2", items=[Resource(label="1.2.1", items=[])]),
                    Resource(label="1.3", items=[Resource(label="1.3.1", items=[])]),
                ],
            )
        )
    ]
    result = Repeat(Invocation(This(), Element("items"))).evaluate(
        FHIRPathCollection(collection), env
    )
    assert [item.label for item in result] == [
        "1.1",
        "1.2",
        "1.3",
        "1.2.1",
        "1.3.1",
    ]


def test_repeat_string_representation():
    expression = Repeat(Invocation(Element("field"), Element("subfield")))
    assert str(expression) == "repeat(field.subfield)"


# -------------
# ofType
# -------------

ofType_cases = (
    ("ABC", "String"),
    (String(value="ABC"), "String"),
    (12, "Integer"),
    (12, "unsignedInt"),
    (12, "positiveInt"),
    (PositiveInt(value=12), "positiveInt"),
    (Date("@2024"), "Date"),
    (Quantity(12, "g"), "Quantity"),
)


@pytest.mark.parametrize("expected, type", ofType_cases)
def test_ofType_returns_filtered_collection_by_type(expected, type):
    collection = [
        FHIRPathCollectionItem(value="ABC"),
        FHIRPathCollectionItem(value=12),
        FHIRPathCollectionItem(value=Date("@2024")),
        FHIRPathCollectionItem(value=Quantity(12, "g")),
    ]
    result = OfType(TypeSpecifier(type)).evaluate(FHIRPathCollection(collection), env)
    assert result == [expected]


def test_ofType_returns_empty_for_empty_collection():
    collection = []
    result = OfType(TypeSpecifier("String")).evaluate(
        FHIRPathCollection(collection), env
    )
    assert result == []


def test_ofType_uses_input_items_not_enclosing_context():
    result = OfType(TypeSpecifier("System.Integer")).evaluate(
        FHIRPathCollection([42, "not an integer", 7]),
        env.with_context("outer", 0),
    )
    assert result == [42, 7]


def test_ofType_filters_fhir_primitive_instances_by_type_not_convertibility():
    canonical = Canonical(value="http://example.com")
    uri = Uri(value="http://example.org")
    collection = FHIRPathCollection(
        [
            DateTime(value="2024-01-01T10:30:00Z"),
            String(value="http://example.net"),
            canonical,
            uri,
        ]
    )

    assert OfType(TypeSpecifier("FHIR.canonical")).evaluate(collection, env) == [
        canonical
    ]
    assert OfType(TypeSpecifier("FHIR.uri")).evaluate(collection, env) == [
        canonical,
        uri,
    ]


def test_ofType_string_representation():
    expression = OfType(TypeSpecifier("Patient"))
    assert str(expression) == "ofType(Patient)"


def test_repeat__allows_elements_unknown_to_projected_items():
    response = QuestionnaireResponse(
        status="completed",
        item=[
            {
                "linkId": "1",
                "answer": [{"valueString": "a", "item": [{"linkId": "1.1"}]}],
            }
        ],
    )
    result = parse_fhirpath("item.repeat(answer | item).linkId").values(response)
    assert result == ["1.1"]


def test_repeat__ends_when_projection_yields_only_items_already_in_output():
    result = parse_fhirpath("(1 | 2).repeat($this)").values({})
    assert result == [1, 2]


def test_repeat__does_not_add_items_equal_to_ones_already_in_output():
    result = parse_fhirpath("Patient.name.repeat('test')").values(
        Patient(name=[{"family": "Doe"}, {"family": "Roe"}])
    )
    assert result == ["test"]


def test_repeat__projects_items_through_element_named_like_operator_keyword():
    expansion = {
        "contains": [
            {"code": "a", "contains": [{"code": "a.1"}, {"code": "a.2"}]},
            {"code": "b"},
        ]
    }
    result = parse_fhirpath("repeat(contains).code").values(expansion)
    assert result == ["a", "b", "a.1", "a.2"]


def test_where__raises_for_element_unknown_to_criteria_input():
    patient = Patient(name=[{"family": "Doe"}])
    with pytest.raises(FHIRPathEvaluationError, match="has no element 'familyx'"):
        parse_fhirpath("name.where(familyx = 'Doe')").values(patient)


# -------------
# Sort
# -------------


@pytest.fixture
def sortable_patient():
    return Patient(
        name=[
            {"use": "official", "family": "Chalmers", "given": ["Peter", "James"]},
            {"use": "usual", "given": ["Jim"]},
            {"use": "maiden", "family": "Windsor", "given": ["Peter", "James"]},
            {"use": "nickname", "family": "Chalmers", "given": ["Jimmy"]},
        ]
    )


def test_sort__returns_empty_for_empty_collection():
    result = Sort().evaluate(FHIRPathCollection([]), env)
    assert result == []


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("(3 | 1 | 2).sort()", [1, 2, 3]),
        ("(3 | 1 | 2).sort($this)", [1, 2, 3]),
        ("(1 | 3 | 2).sort(-$this)", [3, 2, 1]),
        ("('c' | 'a' | 'b').sort()", ["a", "b", "c"]),
        ("('a' | 'c' | 'b').sort(-$this)", ["c", "b", "a"]),
        ("(1 | 2.5 | 2).sort()", [1, 2, 2.5]),
    ],
)
def test_sort__orders_items_by_their_values(expression, expected):
    assert parse_fhirpath(expression).values(None) == expected


def test_sort__orders_quantities_with_compatible_units():
    result = parse_fhirpath("(2 'cm' | 1 'm' | 3 'mm').sort()").values(None)
    assert result == [Quantity(3, "mm"), Quantity(2, "cm"), Quantity(1, "m")]


def test_sort__keeps_input_order_of_dates_without_an_order():
    result = parse_fhirpath("(@2021 | @2020-05 | @2020 | @2019).sort()").values(None)
    assert [str(value) for value in result] == ["2019", "2020-05", "2020", "2021"]


def test_sort__uses_next_key_selector_for_equal_keys(sortable_patient):
    result = parse_fhirpath("name.sort(family, -given.first()).use").values(
        sortable_patient
    )
    assert result == ["usual", "official", "nickname", "maiden"]


def test_sort__sorts_empty_keys_first_in_descending_order(sortable_patient):
    result = parse_fhirpath("name.sort(-family, given.first()).use").values(
        sortable_patient
    )
    assert result == ["usual", "maiden", "nickname", "official"]


def test_sort__keeps_input_order_of_items_with_equal_keys(sortable_patient):
    result = parse_fhirpath("name.sort(given.first().length()).use").values(sortable_patient)
    assert result == ["usual", "official", "maiden", "nickname"]


def test_sort__does_not_define_index_in_key_selectors():
    with pytest.raises(FHIRPathEvaluationError):
        parse_fhirpath("(2 | 1).sort($index)").values(None)


def test_sort__raises_for_key_selector_with_several_items(sortable_patient):
    with pytest.raises(FHIRPathRuntimeError, match="singleton"):
        parse_fhirpath("name.sort(given)").values(sortable_patient)


@pytest.mark.parametrize("expression", ["(1 | 'a').sort()", "(true | false).sort()"])
def test_sort__raises_for_values_without_a_common_ordering(expression):
    with pytest.raises(FHIRPathTypeError):
        parse_fhirpath(expression).values(None)


def test_sort__raises_for_quantities_with_incompatible_units():
    with pytest.raises(FHIRPathTypeError, match="incompatible units"):
        parse_fhirpath("(1 'cm' | 1 'g').sort()").values(None)


def test_sort__parses_descending_key_selectors():
    expression = parse_fhirpath("sort(-family, given.first())")
    assert expression == Sort(
        Polarity("-", Element("family")),
        Invocation(Element("given"), First()),
    )


@pytest.mark.parametrize(
    "expression, expected",
    [
        (Sort(), "sort()"),
        (Sort(Polarity("-", Element("family")), Element("given")), "sort(-family, given)"),
    ],
)
def test_sort__string_representation(expression, expected):
    assert str(expression) == expected
