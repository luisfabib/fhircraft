"""Tests for FHIR type-choice elements (value[x]) on Fhircraft models."""

from typing import Annotated, Optional, Union

import warnings

import pytest
from pydantic import Field, ValidationError

from fhircraft.config import override_config
from fhircraft.exceptions import FHIRPathEvaluationError, FhirValidationWarning
from fhircraft.fhir.resources.base import (
    TypeChoice,
    get_type_choice_name,
    get_type_choices,
    resolve_type_choice_name,
)
from fhircraft.fhir.resources.datatypes.R4 import complex as r4_complex
from fhircraft.fhir.resources.datatypes.R4 import primitive as r4_primitive
from fhircraft.fhir.resources.datatypes.R4.core import Observation, Patient
from fhircraft import FHIRStructureMapper
from fhircraft.fhir.path import parse_fhirpath
from fhircraft.fhir.path.environment import FHIRPathEnvironment
from fhircraft.fhir.resources.validators import validate_model_constraint
from fhircraft.fhir.resources.datatypes.R4.complex import (
    Coding,
    Dosage,
    Extension,
    Quantity,
    SubstanceAmount,
)

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


class IntegerExtension(Extension):
    """A profile narrowing Extension.value[x] to integer."""

    value: Annotated[Optional[r4_primitive.integer], TypeChoice()] = Field(
        default=None, init=False
    )


class KeywordChoice(r4_complex.BackboneElement):
    """A model with a type-choice element named after a Python keyword."""

    _type = "KeywordChoice"

    class_: Annotated[
        Optional[Union[r4_primitive.string, r4_primitive.boolean]], TypeChoice()
    ] = Field(default=None, init=False)


class RequiredChoice(r4_complex.BackboneElement):
    """A model with a required type-choice element."""

    _type = "RequiredChoice"

    value: Annotated[Union[r4_primitive.string, Quantity], TypeChoice()] = Field(
        init=False
    )
    status: r4_primitive.code = Field()


@pytest.fixture
def observation_data() -> dict:
    return {
        "resourceType": "Observation",
        "status": "final",
        "code": {"text": "test"},
    }


@pytest.fixture
def extension() -> Extension:
    return Extension(url="http://example.org/ext", valueString="text")


# ---------------------------------------------------------------------------
# Specs
# ---------------------------------------------------------------------------


def test_get_type_choices__lists_choice_elements_by_field_name():
    choices = get_type_choices(Observation)
    assert {"effective", "value"} <= set(choices)
    assert choices["value"].base == "value"
    assert "Quantity" in choices["value"].types


def test_get_type_choices__type_names_keep_declaration_order():
    spec = get_type_choices(SubstanceAmount)["amount"]
    assert spec.names == ["amountQuantity", "amountRange", "amountString"]


def test_get_type_choices__profile_classes_use_the_type_they_constrain():
    dose_and_rate = Dosage.model_fields["doseAndRate"].annotation
    item = dose_and_rate.__args__[0].__args__[0]  # Optional[List[Item]]
    assert "Quantity" in get_type_choices(item)["dose"].types


def test_get_type_choices__distinct_quantity_types_keep_their_own_names():
    types = get_type_choices(Extension)["value"].types
    assert {"Age", "Count", "Distance", "Duration", "Quantity"} <= set(types)


def test_resolve_type_choice_name__resolves_exact_typed_names_only():
    assert resolve_type_choice_name(SubstanceAmount, "amountString") is not None
    assert resolve_type_choice_name(SubstanceAmount, "amountText") is None
    assert resolve_type_choice_name(SubstanceAmount, "amountType") is None


def test_resolve_type_choice_name__keyword_base_uses_fhir_name():
    spec, type_name = resolve_type_choice_name(KeywordChoice, "classString")
    assert spec.field == "class_"
    assert type_name == "String"


def test_check_type_choice_overrides__rejects_redeclaration_without_marker():
    with pytest.raises(TypeError, match="without the TypeChoice marker"):

        class Unmarked(Extension):
            value: Optional[r4_primitive.integer] = Field(default=None, init=False)


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------


def test_validate__typed_name_sets_the_single_field(extension):
    assert isinstance(extension.value, r4_primitive.String)
    assert extension.value == "text"


def test_validate__typed_name_decides_the_type():
    as_code = Extension(url="u", valueCode="a")
    as_string = Extension(url="u", valueString="a")
    assert type(as_code.value) is r4_primitive.Code
    assert type(as_string.value) is r4_primitive.String


def test_validate__value_is_validated_against_its_type_only():
    with pytest.raises(ValidationError) as excinfo:
        Extension(url="u", valueCode="has  double space")
    assert excinfo.value.errors()[0]["type"] == "string_pattern_mismatch"


def test_validate__error_is_located_at_typed_name():
    with pytest.raises(ValidationError) as excinfo:
        Extension(url="u", valueInteger="abc")
    assert excinfo.value.title == "Extension"
    assert [e["loc"] for e in excinfo.value.errors()] == [("valueInteger", "value")]


def test_validate__nested_error_is_located_at_typed_name(observation_data):
    observation_data |= {
        "valueQuantity": {"value": "not a number"},
        "component": [{"code": {"text": "c"}, "valueInteger": "abc"}],
    }
    with pytest.raises(ValidationError) as excinfo:
        Observation.model_validate(observation_data)
    assert {e["loc"] for e in excinfo.value.errors()} == {
        ("valueQuantity", "value", "value"),
        ("component", 0, "valueInteger", "value"),
    }


def test_validate__relocated_custom_error_keeps_type_and_message(observation_data):
    # qty-3: a unit code requires a system.
    observation_data |= {"valueQuantity": {"value": 1, "code": "mg"}}
    with pytest.raises(ValidationError) as excinfo:
        Observation.model_validate(observation_data)
    (error,) = excinfo.value.errors()
    assert error["loc"] == ("valueQuantity",)
    assert error["type"] == "fhir_invariant_violation"
    assert "qty-3" in error["msg"]


def test_validate__complex_value_is_validated_against_its_type():
    ext = Extension(url="u", valueQuantity={"value": 5, "unit": "mg"})
    assert type(ext.value) is Quantity
    assert ext.value.unit == "mg"


def test_validate__json_with_primitive_extension_merges_shadow(observation_data):
    observation_data |= {"valueString": "abc", "_valueString": {"id": "s1"}}
    obs = Observation.model_validate(observation_data)
    assert obs.value == "abc"
    assert obs.value.id == "s1"


def test_validate__rejects_base_name_keyword():
    with pytest.raises(ValidationError, match="cannot be set through 'value'"):
        Extension(url="u", value="text")  # type: ignore[call-arg]


def test_validate__rejects_multiple_values():
    with pytest.raises(ValidationError, match="can only have one value set"):
        Extension(url="u", valueString="a", valueInteger=1)


def test_validate__lenient_mode_warns_and_keeps_first_value():
    with override_config(validation_mode="lenient"):
        with pytest.warns(FhirValidationWarning, match="only have one value"):
            ext = Extension(url="u", valueString="a", valueInteger=1)
    assert ext.value == "a"


def test_validate__skip_mode_keeps_first_value_silently():
    with override_config(validation_mode="skip"):
        ext = Extension(url="u", valueString="a", valueInteger=1)
    assert ext.value == "a"


def test_validate__rejects_type_narrowed_away_by_profile():
    with pytest.raises(ValidationError, match="non-allowed type via 'valueString'"):
        IntegerExtension(url="u", valueString="a")


def test_validate__lenient_mode_keeps_type_narrowed_away_by_profile():
    with override_config(validation_mode="lenient"):
        with pytest.warns(FhirValidationWarning, match="non-allowed type"):
            ext = IntegerExtension(url="u", valueString="a")
    assert type(ext.value) is r4_primitive.String


def test_validate__profile_accepts_allowed_type():
    ext = IntegerExtension(url="u", valueInteger=5)
    assert ext.value == 5


@pytest.mark.parametrize("mode", ["strict", "lenient", "skip"])
def test_validate__required_element_without_value_is_missing_in_every_mode(mode):
    with override_config(validation_mode=mode):
        with pytest.raises(ValidationError) as excinfo:
            RequiredChoice(status="a")
    (error,) = excinfo.value.errors()
    assert error["loc"] == ("value",)
    assert error["type"] == "missing"
    assert "valueString, valueQuantity" in error["msg"]


def test_validate__required_element_missing_is_reported_with_other_errors():
    with pytest.raises(ValidationError) as excinfo:
        RequiredChoice()
    assert {(e["loc"], e["type"]) for e in excinfo.value.errors()} == {
        (("value",), "missing"),
        (("status",), "missing"),
    }


def test_validate__required_element_with_none_value_is_missing():
    with pytest.raises(ValidationError, match="Field required: set value"):
        RequiredChoice(status="a", valueString=None)


def test_validate__required_element_with_value_is_valid():
    assert RequiredChoice(status="a", valueString="a").value == "a"


def test_model_construct__required_element_can_be_left_unset():
    assert "value" not in RequiredChoice.model_construct().model_fields_set


def test_get_type_choices__required_comes_from_the_field():
    assert get_type_choices(RequiredChoice)["value"].required is True
    assert get_type_choices(Extension)["value"].required is False


def test_validate__none_typed_value_is_ignored():
    ext = Extension(url="u", valueString=None, valueInteger=3)
    assert ext.value == 3


def test_validate__similar_ordinary_fields_are_not_choices():
    amount = SubstanceAmount(amountText="hello")
    assert amount.amount is None
    assert amount.amountText == "hello"


def test_validate__keyword_base_is_set_through_typed_name():
    model = KeywordChoice(classBoolean=True)
    assert model.class_ == True


def test_model_construct__routes_typed_names_with_their_type():
    ext = Extension.model_construct(url="u", valueCode="a")
    assert type(ext.value) is r4_primitive.Code
    assert ext.valueCode == "a"


# ---------------------------------------------------------------------------
# Attribute access
# ---------------------------------------------------------------------------


def test_getattr__typed_name_returns_value_of_that_type(extension):
    assert extension.valueString == "text"


def test_getattr__typed_name_of_other_type_returns_none(extension):
    assert extension.valueInteger is None
    assert extension.valueCode is None


def test_getattr__subtype_is_not_reported_as_its_base_type():
    ext = Extension(url="u", valueId="abc")
    assert ext.valueId == "abc"
    assert ext.valueString is None


def test_getattr__unknown_name_raises_attribute_error(extension):
    with pytest.raises(AttributeError):
        extension.valueNotAType


def test_setattr__typed_name_validates_and_replaces(extension):
    extension.valueInteger = "5"
    assert type(extension.value) is r4_primitive.Integer
    assert extension.value == 5
    assert extension.valueString is None


def test_setattr__typed_name_rejects_invalid_value(extension):
    with pytest.raises(ValidationError):
        extension.valueInteger = "not a number"


def test_setattr__none_clears_only_the_current_type(extension):
    extension.valueInteger = None
    assert extension.value == "text"
    extension.valueString = None
    assert extension.value is None


def test_setattr__base_name_is_rejected(extension):
    with pytest.raises(TypeError, match="cannot be assigned through 'value'"):
        extension.value = "other"  # type: ignore[misc]


def test_setattr__type_narrowed_away_by_profile_is_rejected():
    ext = IntegerExtension(url="u", valueInteger=1)
    with pytest.raises(ValueError, match="non-allowed type"):
        ext.valueString = "a"


def test_setattr__propagates_parent_context(observation_data):
    obs = Observation.model_validate(observation_data)
    obs.valueQuantity = {"value": 1}
    assert obs.value._parent is obs


# ---------------------------------------------------------------------------
# Serialization
# ---------------------------------------------------------------------------


def test_model_dump__uses_typed_name_of_runtime_type():
    assert Extension(url="u", valueCode="a").model_dump() == {
        "url": "u",
        "valueCode": "a",
    }


def test_model_dump__keeps_field_position(observation_data):
    observation_data |= {"valueBoolean": True, "interpretation": [{"text": "x"}]}
    keys = list(Observation.model_validate(observation_data).model_dump())
    assert keys.index("valueBoolean") < keys.index("interpretation")


def test_model_dump__emits_primitive_shadow_under_typed_name(observation_data):
    observation_data |= {"valueString": "abc", "_valueString": {"id": "s1"}}
    dumped = Observation.model_validate(observation_data).model_dump()
    assert dumped["valueString"] == "abc"
    assert dumped["_valueString"] == {"id": "s1"}


def test_model_dump__subtype_uses_its_own_name():
    dumped = Extension(
        url="u",
        valueAge={"value": 3, "code": "a", "system": "http://unitsofmeasure.org"},
    ).model_dump()
    assert "valueAge" in dumped


def test_json_round_trip__preserves_type(observation_data):
    observation_data |= {"valueCodeableConcept": {"text": "x"}}
    obs = Observation.model_validate(observation_data)
    again = Observation.model_validate_json(obs.model_dump_json())
    assert type(again.value) is r4_complex.CodeableConcept
    assert again == obs


def test_xml_round_trip__preserves_type(observation_data):
    observation_data |= {"valueQuantity": {"value": 5, "unit": "mg"}}
    obs = Observation.model_validate(observation_data)
    xml = obs.model_dump_xml()
    assert "<valueQuantity>" in xml
    again = Observation.model_validate_xml(xml)
    assert type(again.value) is Quantity
    assert again.valueQuantity.unit == "mg"


def test_xml_round_trip__primitive_choice():
    patient = Patient(deceasedBoolean=True)
    again = Patient.model_validate_xml(patient.model_dump_xml())
    assert again.deceasedBoolean == True


def test_model_json_schema__lists_typed_names_instead_of_field():
    properties = Extension.model_json_schema()["$defs"]["Extension"]["properties"]
    assert "value" not in properties
    assert list(properties)[3:6] == [
        "valueBase64Binary",
        "valueBoolean",
        "valueCanonical",
    ]


def test_model_json_schema__typed_name_has_its_type_schema():
    properties = Extension.model_json_schema()["$defs"]["Extension"]["properties"]
    assert properties["valueQuantity"]["$ref"] == "#/$defs/Quantity"
    assert "at most one of the value* properties" in properties["valueQuantity"][
        "description"
    ]


def test_model_json_schema__required_element_requires_exactly_one_typed_name():
    schema = RequiredChoice.model_json_schema()
    assert schema["required"] == ["status"]
    assert schema["allOf"] == [
        {"oneOf": [{"required": ["valueString"]}, {"required": ["valueQuantity"]}]}
    ]


def test_model_json_schema__narrowed_profile_lists_allowed_names_only():
    schema = IntegerExtension.model_json_schema()
    properties = schema["$defs"].get("IntegerExtension", schema)["properties"]
    assert [name for name in properties if name.startswith("value")] == [
        "valueInteger"
    ]


def test_model_json_schema__nested_definitions_use_typed_names():
    defs = Observation.model_json_schema()["$defs"]
    assert "valueQuantity" in defs["ObservationComponent"]["properties"]
    assert "value" not in defs["ObservationComponent"]["properties"]


# ---------------------------------------------------------------------------
# Copying, dumping and inspecting
# ---------------------------------------------------------------------------


def test_model_copy__updates_through_typed_name(extension):
    copied = extension.model_copy(update={"valueInteger": 5})
    assert copied.model_dump() == {"url": "http://example.org/ext", "valueInteger": 5}
    assert extension.valueString == "text"


def test_model_copy__validates_typed_name_update(extension):
    with pytest.raises(ValidationError) as excinfo:
        extension.model_copy(update={"valueInteger": "abc"})
    assert excinfo.value.errors()[0]["loc"] == ("valueInteger", "value")


def test_model_copy__typed_name_none_clears_matching_type(extension):
    assert extension.model_copy(update={"valueString": None}).value is None
    assert extension.model_copy(update={"valueInteger": None}).value == "text"


def test_model_copy__rejects_base_name_update(extension):
    with pytest.raises(TypeError, match="cannot be updated through 'value'"):
        extension.model_copy(update={"value": 5})


def test_model_copy__rejects_two_typed_names_for_one_element(extension):
    with pytest.raises(TypeError, match="only be updated through one typed name"):
        extension.model_copy(update={"valueInteger": 5, "valueBoolean": True})


def test_model_copy__keeps_other_updates(extension):
    copied = extension.model_copy(update={"url": "http://other", "valueInteger": 1})
    assert copied.url == "http://other"
    assert copied.valueInteger == 1


def test_model_dump__exclude_accepts_typed_name(extension):
    assert extension.model_dump(exclude={"valueString"}) == {
        "url": "http://example.org/ext"
    }


def test_model_dump__include_accepts_typed_name(extension):
    assert extension.model_dump(include={"valueBoolean"}) == {"valueString": "text"}


def test_model_dump_json__exclude_accepts_typed_name(extension):
    assert "valueString" not in extension.model_dump_json(exclude={"valueString"})


def test_dir__includes_typed_names(extension):
    names = dir(extension)
    assert "valueString" in names
    assert "valueQuantity" in names
    assert "url" in names


def test_repr__shows_typed_name(extension):
    assert "valueString='text'" in repr(extension)
    assert "value=" not in repr(extension)


def test_repr__shows_code_as_code():
    assert "valueCode=" in repr(Extension(url="u", valueCode="c"))


def test_delattr__typed_name_clears_matching_type(extension):
    del extension.valueString
    assert extension.value is None


def test_delattr__typed_name_of_other_type_raises(extension):
    with pytest.raises(AttributeError, match="valueInteger"):
        del extension.valueInteger
    assert extension.value == "text"


def test_delattr__base_name_clears_any_type(extension):
    del extension.value
    assert extension.value is None


def test_get_type_choice_name__returns_typed_name_of_current_value(extension):
    assert get_type_choice_name(extension, "value") == "valueString"


def test_get_type_choice_name__returns_none_when_empty():
    assert get_type_choice_name(Extension.model_construct(url="u"), "value") is None


def test_get_type_choice_name__accepts_fhir_base_name():
    assert get_type_choice_name(KeywordChoice(classBoolean=True), "class") == "classBoolean"


def test_get_type_choice_name__unknown_element_raises(extension):
    with pytest.raises(KeyError, match="url"):
        get_type_choice_name(extension, "url")


def test_setattr__error_is_titled_with_model_and_located_at_typed_name(extension):
    with pytest.raises(ValidationError) as excinfo:
        extension.valueInteger = "abc"
    assert excinfo.value.title == "Extension"
    assert excinfo.value.errors()[0]["loc"] == ("valueInteger", "value")


# ---------------------------------------------------------------------------
# FHIRPath
# ---------------------------------------------------------------------------


@pytest.fixture
def quantity_observation(observation_data) -> Observation:
    return Observation.model_validate(observation_data | {"valueQuantity": {"value": 5}})


def test_fhirpath__typed_name_raises_by_default(quantity_observation):
    with pytest.raises(FHIRPathEvaluationError, match=r"value\.ofType\(Quantity\)"):
        quantity_observation.query("Observation.valueQuantity")


def test_fhirpath__typed_name_of_absent_type_raises_by_default(quantity_observation):
    with pytest.raises(FHIRPathEvaluationError, match=r"value\.ofType\(string\)"):
        quantity_observation.query("Observation.valueString.exists()")


def test_fhirpath__typed_name_in_nested_element_raises_by_default(observation_data):
    observation_data |= {"component": [{"code": {"text": "c"}, "valueInteger": 1}]}
    obs = Observation.model_validate(observation_data)
    with pytest.raises(FHIRPathEvaluationError, match=r"component\[0\]\.valueInteger"):
        obs.query("Observation.component.valueInteger")


def test_fhirpath__typed_name_reads_matching_value_when_allowed(quantity_observation):
    with override_config(fhirpath_typed_choice_names=True):
        assert quantity_observation.query("Observation.valueQuantity.value") == [5]


def test_fhirpath__typed_name_of_other_type_is_empty_when_allowed(quantity_observation):
    with override_config(fhirpath_typed_choice_names=True):
        assert quantity_observation.query("Observation.valueString") == []


def test_fhirpath__base_name_reads_value_whatever_its_type(quantity_observation):
    assert quantity_observation.query("Observation.value.exists()") == [True]


def test_fhirpath__base_name_with_of_type_filters(quantity_observation):
    assert quantity_observation.query("Observation.value.ofType(Quantity).value") == [5]
    assert quantity_observation.query("Observation.value.ofType(string)") == []


def test_fhirpath__raw_dict_base_name_resolves_typed_key(observation_data):
    observation_data |= {"valueQuantity": {"value": 5}}
    environment = FHIRPathEnvironment.from_environmental(fhirRelease="R4")
    result = parse_fhirpath("Observation.value.value").values(observation_data, environment)
    assert result == [5]


def test_fhirpath__raw_dict_typed_name_raises_by_default(observation_data):
    observation_data |= {"valueQuantity": {"value": 5}}
    environment = FHIRPathEnvironment.from_environmental(fhirRelease="R4")
    with pytest.raises(FHIRPathEvaluationError, match="valueQuantity"):
        parse_fhirpath("Observation.valueQuantity").values(observation_data, environment)


def test_fhirpath__raw_dict_without_release_keeps_plain_keys(observation_data):
    observation_data |= {"valueQuantity": {"value": 5}}
    assert parse_fhirpath("Observation.valueQuantity.value").values(observation_data) == [5]
    assert parse_fhirpath("Observation.value").values(observation_data) == []


def test_fhirpath__mapper_writes_typed_name_targets():
    script = """
    map "http://example.org/map" = "test"
    uses "http://hl7.org/fhir/StructureDefinition/Patient" as source
    uses "http://hl7.org/fhir/StructureDefinition/Observation" as target
    group main(source src : Patient, target tgt : Observation) {
      src.gender as g -> tgt.valueString = g "value";
    }
    """
    target = Observation.model_construct(status="final", code=r4_complex.CodeableConcept(text="x"))
    (result,) = FHIRStructureMapper(fhir_release="R4").map(
        script, Patient(gender="female"), target
    )
    assert result.valueString == "female"


def test_fhirpath__validators_accept_typed_names_in_invariants(quantity_observation):
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        assert (
            validate_model_constraint(
                quantity_observation,
                "valueQuantity.value = 5",
                "uses a typed name",
                "test-1",
                "error",
            )
            is quantity_observation
        )


def test_fhirpath__choice_syntax_matches_only_the_choice_element():
    ext = Extension(url="u", valueCoding={"code": "x"})
    result = list(ext.query("value[x]"))
    assert len(result) == 1
    assert isinstance(result[0], Coding)


def test_fhirpath__choice_syntax_ignores_fields_sharing_the_prefix():
    amount = SubstanceAmount(amountText="hello")
    assert amount.query("amount[x]") == []
    amount.amountString = "five"
    assert amount.query("amount[x]") == ["five"]


def test_fhirpath__patch_add_through_typed_name(observation_data):
    obs = Observation.model_validate(observation_data)
    obs.patch.add("Observation.valueString", "abc")
    assert type(obs.value) is r4_primitive.String


def test_fhirpath__patch_constructs_missing_typed_container(observation_data):
    obs = Observation.model_validate(observation_data)
    obs.patch.add("Observation.valueQuantity.unit", "mg")
    assert type(obs.value) is Quantity
    assert obs.valueQuantity.unit == "mg"


def test_fhirpath__patch_replace_through_typed_name(observation_data):
    observation_data |= {"valueString": "old"}
    obs = Observation.model_validate(observation_data)
    obs.patch.replace("Observation.valueString", "new")
    assert obs.value == "new"


def test_fhirpath__patch_through_base_name_is_rejected(observation_data):
    obs = Observation.model_validate(observation_data)
    with pytest.raises(FHIRPathEvaluationError, match="ambiguous"):
        obs.patch.add("Observation.value", "abc")


def test_fhirpath__patch_delete_through_base_name_clears(observation_data):
    observation_data |= {"valueBoolean": True}
    obs = Observation.model_validate(observation_data)
    obs.patch.delete("Observation.value")
    assert obs.value is None
