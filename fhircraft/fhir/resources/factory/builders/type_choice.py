"""
Builders for handling polymorphic type-choice elements, which can have multiple types defined in FHIR (e.g., value[x]).
"""

from typing import Annotated, Union

from pydantic_core import PydanticUndefined

from fhircraft.fhir.resources.base.choice import TypeChoice
from fhircraft.fhir.resources.factory.builders.base import (
    Build,
    Builder,
)
from fhircraft.fhir.resources.factory.element_node import ElementNode
from fhircraft.exceptions import FactoryTypeResolutionError
from fhircraft.fhir.resources.factory.index import DefinitionIndex
from fhircraft.utils import capitalize


class TypeChoiceFieldBuilder(Builder):
    """
    Builds a single field for a FHIR type-choice element (`value[x]`).

    The field is named after the element's base name and annotated with the union
    of the allowed types, marked with `TypeChoice`. The typed names
    (`valueString`, ...) are handled at runtime by `FHIRBaseModel`.
    """

    def can_handle(self, node: ElementNode, index: DefinitionIndex) -> bool:
        return node.is_polymorphic_type

    def build(self, node: ElementNode, index: DefinitionIndex) -> Build:
        from fhircraft.fhir.resources.factory.assembler import ModelAssembler

        build = Build()
        base_name = node.name
        field_type_infos = [self.resolve_type(type) for type in node.types]

        if not field_type_infos:
            raise FactoryTypeResolutionError(
                f"Element '{node.path}' is a type choice but has none of its types could be resolved"
            )

        # Constraints on the children of the [x] element apply to every type:
        # build one sub-model per type that carries them.
        sub_models: dict[str, type] = {}
        children = index.get_children(node.id)
        if isinstance(children, list) and children:
            subtree = index.get_subtree(node.id)
            for type_info in field_type_infos:
                type_name = self._type_name(type_info)
                sub_model_name = (
                    f"{self.context.resource_name}{capitalize(base_name)}{type_name}"
                )
                assembler = ModelAssembler(
                    index=subtree,
                    ctx=self.context,
                    resource_name=sub_model_name,
                )
                sub_models[type_name] = assembler.assemble(
                    sub_model_name, base=(type_info.type,)
                )

        members = tuple(
            sub_models.get(
                self._type_name(type_info), type_info.alias or type_info.type
            )
            for type_info in field_type_infos
        )
        union = Union[members] if len(members) > 1 else members[0]

        # Keyword base names (class[x]) only rename the field: the typed names
        # (classCodeableConcept, ...) are derived from the FHIR base name.
        safe_name, _ = self.handle_python_keyword(base_name)
        # Like any other field, a required element (min=1) is a required field
        # without a default, and an optional one is Optional with default None.
        # Fixed and pattern values are checked by the validators below, never
        # used as a default, since a default would bypass the typed names.
        field = self.build_field_information(safe_name, node, union)
        field.default = PydanticUndefined if node.is_required else None
        # The marker must wrap the whole (Optional) annotation: Pydantic only
        # reads top-level Annotated metadata.
        field.annotation = Annotated[field.annotation, TypeChoice()]
        field.init = False
        build.fields.append(field)
        build.validators.extend(self.build_field_validators(node, safe_name))
        return build

    @staticmethod
    def _type_name(type_info) -> str:
        return (
            type_info.type
            if isinstance(type_info.type, str)
            else type_info.type.__name__
        )
