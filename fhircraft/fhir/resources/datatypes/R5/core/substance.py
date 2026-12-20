from pydantic import Field
from typing import Optional, List as ListType, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

NoneType = type(None)



import fhircraft.fhir.resources.datatypes.R5.primitive as fhir
from fhircraft.fhir.resources.datatypes.R5.complex import (
    Element,
    Meta,
    Narrative,
    Extension,
    Identifier,
    CodeableConcept,
    CodeableReference,
    Quantity,
    BackboneElement,
    Ratio,
    Reference,
)
from .resource import Resource
from .domain_resource import DomainResource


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

    identifier: Optional[ListType[Identifier]] = Field(
        description="Unique identifier",
        default=None,
    )
    instance: fhir.boolean = Field(
        description="Is this an instance of a substance or a kind of one",
    )
    status: Optional[fhir.code] = Field(
        description="active | inactive | entered-in-error",
        default=None,
    )
    category: Optional[ListType[CodeableConcept]] = Field(
        description="What class/type of substance this is",
        default=None,
    )
    code: CodeableReference = Field(
        description="What substance this is",
    )
    description: Optional[fhir.markdown] = Field(
        description="Textual description of the substance, comments",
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
    ingredient: Optional[ListType[SubstanceIngredient]] = Field(
        description="Composition information about the substance",
        default=None,
    )
