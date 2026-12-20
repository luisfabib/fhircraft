from pydantic import Field
from typing import Optional, List as ListType, Literal, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

NoneType = type(None)


import fhircraft.fhir.resources.datatypes.R4.primitive as fhir
from fhircraft.fhir.resources.datatypes.R4.complex import (
    Element,
    Meta,
    Narrative,
    Extension,
    Reference,
    CodeableConcept,
    BackboneElement,
)
from .resource import Resource
from .domain_resource import DomainResource

class MedicinalProductInteractionInteractant(BackboneElement):
    """
    The specific medication, food or laboratory test that interacts.
    """

    item: Annotated[
        Optional[
            Union[
                Reference,
                CodeableConcept,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="The specific medication, food or laboratory test that interacts",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        itemReference: Optional[Reference] = None
        itemCodeableConcept: Optional[CodeableConcept] = None

class MedicinalProductInteraction(DomainResource):
    """
    The interactions of the medicinal product with other medicinal products, or other forms of interactions.
    """

    _abstract = False
    _type = "MedicinalProductInteraction"
    _canonical_url = (
        "http://hl7.org/fhir/StructureDefinition/MedicinalProductInteraction"
    )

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
    subject: Optional[ListType[Reference]] = Field(
        description="The medication for which this is a described interaction",
        default=None,
    )
    description: Optional[fhir.string] = Field(
        description="The interaction described",
        default=None,
    )
    interactant: Optional[ListType[MedicinalProductInteractionInteractant]] = Field(
        description="The specific medication, food or laboratory test that interacts",
        default=None,
    )
    type: Optional[CodeableConcept] = Field(
        description="The type of the interaction e.g. drug-drug interaction, drug-food interaction, drug-lab test interaction",
        default=None,
    )
    effect: Optional[CodeableConcept] = Field(
        description='The effect of the interaction, for example "reduced gastric absorption of primary medication"',
        default=None,
    )
    incidence: Optional[CodeableConcept] = Field(
        description="The incidence of the interaction, e.g. theoretical, observed",
        default=None,
    )
    management: Optional[CodeableConcept] = Field(
        description="Actions for managing the interaction",
        default=None,
    )
