from pydantic import Field
from typing import Optional, List as ListType, Literal, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

NoneType = type(None)


import fhircraft.fhir.resources.datatypes.R4B.primitive as fhir
from fhircraft.fhir.resources.datatypes.R4B.complex import (
    Element,
    Meta,
    Narrative,
    Extension,
    Identifier,
    CodeableConcept,
    BackboneElement,
    Quantity,
    Ratio,
    Reference,
)
from .resource import Resource
from .domain_resource import DomainResource


class SubstanceInstance(BackboneElement):
    """
    Substance may be used to describe a kind of substance, or a specific package/container of the substance: an instance.
    """

    identifier: Optional[Identifier] = Field(
        description="Identifier of the package/container",
        default=None,
    )
    expiry: Optional[fhir.dateTime] = Field(
        description="When no longer valid to use",
        default=None,
    )
    quantity: Optional[Quantity] = Field(
        description="Amount of substance in the package",
        default=None,
    )


class SubstanceIngredient(BackboneElement):
    """
    A substance can be composed of other substances.
    """

    quantity: Optional[Ratio] = Field(
        description="Optional amount (concentration)",
        default=None,
    )
    substance: Annotated[
        Optional[
            Union[
                CodeableConcept,
                Reference,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="A component of the substance",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        substanceCodeableConcept: Optional[CodeableConcept] = None
        substanceReference: Optional[Reference] = None


class Substance(DomainResource):
    """
    A homogeneous material with a definite composition.
    """

    _abstract = False
    _type = "Substance"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/Substance"

    contained: Optional[ListType[Resource]] = Field(
        description="Contained, inline Resources",
        default=None,
    )
    extension: Optional[ListType[Extension]] = Field(
        description="Additional content defined by implementations",
        default=None,
    )
    modifierExtension: Optional[ListType[Extension]] = Field(
        description="Extensions that cannot be ignored",
        default=None,
    )
    identifier: Optional[ListType[Identifier]] = Field(
        description="Unique identifier",
        default=None,
    )
    status: Optional[fhir.code] = Field(
        description="active | inactive | entered-in-error",
        default=None,
    )
    category: Optional[ListType[CodeableConcept]] = Field(
        description="What class/type of substance this is",
        default=None,
    )
    code: CodeableConcept = Field(
        description="What substance this is",
    )
    description: Optional[fhir.string] = Field(
        description="Textual description of the substance, comments",
        default=None,
    )
    instance: Optional[ListType[SubstanceInstance]] = Field(
        description="If this describes a specific package/container of the substance",
        default=None,
    )
    ingredient: Optional[ListType[SubstanceIngredient]] = Field(
        description="Composition information about the substance",
        default=None,
    )
