from typing import Annotated, Optional, Union, get_args
from unittest.mock import MagicMock, patch

from pydantic_core import PydanticUndefined
import pytest

from fhircraft.fhir.resources.datatypes.R4 import primitive as primitives
from fhircraft.fhir.resources.datatypes.R4 import complex as r4_complex
from fhircraft.fhir.resources.base import TypeChoice
from fhircraft.fhir.resources.factory.builders.base import (
    Build,
    TypeInformation,
)
from fhircraft.fhir.resources.factory.builders.type_choice import TypeChoiceFieldBuilder
from fhircraft.exceptions import FactoryTypeResolutionError

# ---------------------------------------------------------------------------
# Helpers & fixtures
# ---------------------------------------------------------------------------


def make_type_definition(type_code, profile=None):
    type_def = MagicMock(name="mock-element-definition-type")
    type_def.code = type_code
    type_def._fhir_release = "R4"
    type_def.profile = [profile] if profile else None
    return type_def


def make_node(
    name: str,
    types=(),
    type_codes=(),
    is_array: bool = False,
    is_polymorphic: bool = True,
    is_required: bool = False,
    min_cardinality: int = 0,
    max_cardinality: int | None = None,
    documentation: str | None = None,
    fixed=None,
    pattern=None,
    constraints=None,
    default_value=None,
    path: str | None = None,
    is_prohibited: bool = False,
):
    node = MagicMock()
    node.name = name
    node.path = path or f"Resource.{name}[x]"
    node.types = (
        list(types) if types else [make_type_definition(code) for code in type_codes]
    )
    node.is_polymorphic_type = is_polymorphic
    node.is_required = is_required
    node.is_array = is_array
    node.min_cardinality = min_cardinality
    node.max_cardinality = max_cardinality
    node.documentation = documentation
    node.is_prohibited = is_prohibited
    node.fixed = fixed
    node.pattern = pattern
    node.default_value = default_value
    node.definition.constraint = constraints or []
    node.base_is_array = None
    node.max_length = None
    node.min_value = None
    node.max_value = None
    return node


def make_type_info(
    python_type,
    kind: str = "complex-type",
):
    return TypeInformation(
        type=python_type,
        kind=kind,
    )


@pytest.fixture
def index():
    return MagicMock(name="mock-index")


@pytest.fixture
def builder() -> TypeChoiceFieldBuilder:
    ctx = MagicMock(name="mock-build-context")
    ctx.fhir_release = "R4"
    return TypeChoiceFieldBuilder(context=ctx)


# ===========================================================================
# TypeChoiceFieldBuilder.can_handle
# ===========================================================================


def test_can_handle__returns_true_when_node_is_polymorphic(builder, index):
    node = make_node("value", type_codes=["string"], is_polymorphic=True)
    assert builder.can_handle(node, index) is True


def test_can_handle__returns_false_when_node_is_not_polymorphic(builder, index):
    node = make_node("value", type_codes=["string"], is_polymorphic=False)
    assert builder.can_handle(node, index) is False


# ===========================================================================
# TypeChoiceFieldBuilder.build — return type & basic contract
# ===========================================================================


def test_build__returns_build_instance(builder, index):
    node = make_node("value", type_codes=["string"])
    result = builder.build(node, index)
    assert isinstance(result, Build)


def test_build__raises_when_no_types(builder, index):
    node = make_node("value", type_codes=[])
    with pytest.raises(FactoryTypeResolutionError):
        builder.build(node, index)


def test_build__error_message_contains_node_path(builder, index):
    node = make_node("value", type_codes=[], path="Observation.value[x]")
    with pytest.raises(FactoryTypeResolutionError, match="Observation.value"):
        builder.build(node, index)


# ===========================================================================
# Field production — one field per type-choice element
# ===========================================================================


def _choice_annotation(*members, required: bool = False):
    union = Union[members] if len(members) > 1 else members[0]
    return Annotated[union if required else Optional[union], TypeChoice()]


def test_build__single_type_produces_one_field(builder, index):
    node = make_node("value", type_codes=["Quantity"])
    result = builder.build(node, index)
    assert len(result.fields) == 1
    assert result.fields[0].name == "value"
    assert result.fields[0].annotation == _choice_annotation(r4_complex.Quantity)


def test_build__two_types_produce_one_union_field(builder, index):
    node = make_node("value", type_codes=["Coding", "Quantity"])
    result = builder.build(node, index)
    assert len(result.fields) == 1
    assert result.fields[0].annotation == _choice_annotation(
        r4_complex.Coding, r4_complex.Quantity
    )


def test_build__union_members_keep_declaration_order(builder, index):
    node = make_node("value", type_codes=["string", "Quantity", "CodeableConcept"])
    result = builder.build(node, index)
    assert result.fields[0].annotation == _choice_annotation(
        primitives.string, r4_complex.Quantity, r4_complex.CodeableConcept
    )


def test_build__field_name_is_base_name(builder, index):
    node = make_node("effective", type_codes=["dateTime", "Period"])
    result = builder.build(node, index)
    assert [f.name for f in result.fields] == ["effective"]


def test_build__keyword_base_name_gets_safe_field_name(builder, index):
    node = make_node("class", type_codes=["string"])
    result = builder.build(node, index)
    assert result.fields[0].name == "class_"
    assert result.fields[0].validation_alias is PydanticUndefined


def test_build__non_keyword_field_has_no_validation_alias(builder, index):
    node = make_node("value", type_codes=["Quantity"])
    ti = make_type_info(r4_complex.Quantity, "complex-type")
    with patch.object(builder, "resolve_type", return_value=ti):
        result = builder.build(node, index)
    assert result.fields[0].validation_alias is PydanticUndefined


def test_build__field_is_marked_as_type_choice(builder, index):
    node = make_node("value", type_codes=["string", "Quantity"])
    result = builder.build(node, index)
    assert get_args(result.fields[0].annotation)[1] == TypeChoice()


def test_build__optional_field_is_optional_with_none_default(builder, index):
    node = make_node("value", type_codes=["string"], is_required=False)
    result = builder.build(node, index)
    assert result.fields[0].default is None
    assert result.fields[0].annotation == _choice_annotation(primitives.string)
    _, field_info = result.fields[0].as_pydantic_definition()
    assert not field_info.is_required()


def test_build__required_field_is_required_and_not_optional(builder, index):
    node = make_node(
        "value", type_codes=["string", "Quantity"], is_required=True
    )
    result = builder.build(node, index)
    assert result.fields[0].default is PydanticUndefined
    assert result.fields[0].annotation == _choice_annotation(
        primitives.string, r4_complex.Quantity, required=True
    )
    _, field_info = result.fields[0].as_pydantic_definition()
    assert field_info.is_required()


def test_build__fixed_value_is_not_used_as_default(builder, index):
    node = make_node("value", type_codes=["string"], fixed="active")
    result = builder.build(node, index)
    assert result.fields[0].default is None


def test_build__required_fixed_value_is_not_used_as_default(builder, index):
    node = make_node(
        "value", type_codes=["string"], fixed="active", is_required=True
    )
    result = builder.build(node, index)
    assert result.fields[0].default is PydanticUndefined


def test_build__field_is_excluded_from_init(builder, index):
    node = make_node("value", type_codes=["string"])
    result = builder.build(node, index)
    assert result.fields[0].init is False
    _, field_info = result.fields[0].as_pydantic_definition()
    assert field_info.init is False


def test_build__no_type_choice_validator_or_property(builder, index):
    node = make_node("value", type_codes=["string", "Quantity"])
    result = builder.build(node, index)
    assert result.validators == []
    assert result.properties == {}


def test_build__fixed_value_produces_fixed_validator(builder, index):
    node = make_node("value", type_codes=["string"], fixed="active")
    result = builder.build(node, index)
    names = [v.name for v in result.validators]
    assert any("fixed_value_constraint" in n for n in names)


def test_build__pattern_produces_pattern_validator(builder, index):
    node = make_node(
        "value", type_codes=["Coding"], pattern={"system": "http://loinc.org"}
    )
    ti = make_type_info(r4_complex.Coding, "complex-type")
    with patch.object(builder, "resolve_type", return_value=ti):
        result = builder.build(node, index)
    names = [v.name for v in result.validators]
    assert any("pattern_constraint" in n for n in names)


def test_build__constraint_on_node_produces_model_validator(builder, index):
    constraint = MagicMock()
    constraint.key = "obs-7"
    constraint.expression = "value.exists()"
    constraint.human = "value must exist"
    constraint.severity = "error"
    node = make_node("value", type_codes=["string"], constraints=[constraint])
    result = builder.build(node, index)
    kinds = [v.kind for v in result.validators]
    assert "model" in kinds


def test_build__fixed_and_constraint_validators_are_all_kept(builder, index):
    constraint = MagicMock()
    constraint.key = "obs-7"
    constraint.expression = "value.exists()"
    constraint.human = "value must exist"
    constraint.severity = "error"
    node = make_node(
        "value",
        type_codes=["string", "integer"],
        fixed="active",
        constraints=[constraint],
    )
    result = builder.build(node, index)
    names = [v.name for v in result.validators]
    assert names == [
        "FHIR_value_fixed_value_constraint",
        "FHIR_obs_7_constraint_validator",
    ]


def test_build__no_extra_validators_when_nothing_set(builder, index):
    node = make_node("value", type_codes=["Quantity"])
    ti = make_type_info(r4_complex.Quantity, "complex-type")
    with patch.object(builder, "resolve_type", return_value=ti):
        result = builder.build(node, index)
    assert result.validators == []


# ===========================================================================
# TypeChoiceFieldBuilder.build — constrained children sub-model assembly
# ===========================================================================


def test_build__with_constrained_children_builds_per_type_submodels(builder, index):
    node = make_node("value", type_codes=["string", "Quantity"])
    ti_string = make_type_info(primitives.String, "primitive")
    ti_quantity = make_type_info(r4_complex.Quantity, "complex-type")

    index.get_children.return_value = [MagicMock(name="child")]
    subtree = MagicMock(name="subtree")
    index.get_subtree.return_value = subtree

    SubValueString = type("SubValueString", (), {})
    SubValueQuantity = type("SubValueQuantity", (), {})

    with patch.object(builder, "resolve_type", side_effect=[ti_string, ti_quantity]):
        with patch(
            "fhircraft.fhir.resources.factory.assembler.ModelAssembler"
        ) as mock_assembler_cls:
            assembler_instance = mock_assembler_cls.return_value
            assembler_instance.assemble.side_effect = [
                SubValueString,
                SubValueQuantity,
            ]

            result = builder.build(node, index)

    # A sub-model is assembled once per resolved type.
    assert mock_assembler_cls.call_count == 2
    assert assembler_instance.assemble.call_count == 2

    assert result.fields[0].annotation == _choice_annotation(
        SubValueString, SubValueQuantity
    )


def test_build__without_children_does_not_assemble_submodels(builder, index):
    node = make_node("value", type_codes=["Quantity"])
    ti_quantity = make_type_info(r4_complex.Quantity, "complex-type")

    index.get_children.return_value = []

    with patch.object(builder, "resolve_type", return_value=ti_quantity):
        with patch(
            "fhircraft.fhir.resources.factory.assembler.ModelAssembler"
        ) as mock_assembler_cls:
            result = builder.build(node, index)

    mock_assembler_cls.assert_not_called()
    assert result.fields[0].annotation == _choice_annotation(r4_complex.Quantity)
