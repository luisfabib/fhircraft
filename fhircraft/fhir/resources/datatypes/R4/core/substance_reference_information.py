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
    BackboneElement,
    CodeableConcept,
    Reference,
    Range,
    Identifier,
    Quantity,
)
from .resource import Resource
from .domain_resource import DomainResource

class SubstanceReferenceInformationGene(BackboneElement):
    """
    Todo.
    """

    geneSequenceOrigin: Optional[CodeableConcept] = Field(
        description="Todo",
        default=None,
    )
    gene: Optional[CodeableConcept] = Field(
        description="Todo",
        default=None,
    )
    source: Optional[ListType[Reference]] = Field(
        description="Todo",
        default=None,
    )

class SubstanceReferenceInformationGeneElement(BackboneElement):
    """
    Todo.
    """

    type: Optional[CodeableConcept] = Field(
        description="Todo",
        default=None,
    )
    element: Optional[Identifier] = Field(
        description="Todo",
        default=None,
    )
    source: Optional[ListType[Reference]] = Field(
        description="Todo",
        default=None,
    )

class SubstanceReferenceInformationClassification(BackboneElement):
    """
    Todo.
    """

    domain: Optional[CodeableConcept] = Field(
        description="Todo",
        default=None,
    )
    classification: Optional[CodeableConcept] = Field(
        description="Todo",
        default=None,
    )
    subtype: Optional[ListType[CodeableConcept]] = Field(
        description="Todo",
        default=None,
    )
    source: Optional[ListType[Reference]] = Field(
        description="Todo",
        default=None,
    )

class SubstanceReferenceInformationTarget(BackboneElement):
    """
    Todo.
    """

    target: Optional[Identifier] = Field(
        description="Todo",
        default=None,
    )
    type: Optional[CodeableConcept] = Field(
        description="Todo",
        default=None,
    )
    interaction: Optional[CodeableConcept] = Field(
        description="Todo",
        default=None,
    )
    organism: Optional[CodeableConcept] = Field(
        description="Todo",
        default=None,
    )
    organismType: Optional[CodeableConcept] = Field(
        description="Todo",
        default=None,
    )
    amount: Annotated[
        Optional[
            Union[
                Quantity,
                Range,
                fhir.string,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Todo",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        amountQuantity: Optional[Quantity] = None
        amountRange: Optional[Range] = None
        amountString: Optional[fhir.string] = None
    amountType: Optional[CodeableConcept] = Field(
        description="Todo",
        default=None,
    )
    source: Optional[ListType[Reference]] = Field(
        description="Todo",
        default=None,
    )

class SubstanceReferenceInformation(DomainResource):
    """
    Todo.
    """

    _abstract = False
    _type = "SubstanceReferenceInformation"
    _canonical_url = (
        "http://hl7.org/fhir/StructureDefinition/SubstanceReferenceInformation"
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
    comment: Optional[fhir.string] = Field(
        description="Todo",
        default=None,
    )
    gene: Optional[ListType[SubstanceReferenceInformationGene]] = Field(
        description="Todo",
        default=None,
    )
    geneElement: Optional[ListType[SubstanceReferenceInformationGeneElement]] = Field(
        description="Todo",
        default=None,
    )
    classification: Optional[ListType[SubstanceReferenceInformationClassification]] = (
        Field(
            description="Todo",
            default=None,
        )
    )
    target: Optional[ListType[SubstanceReferenceInformationTarget]] = Field(
        description="Todo",
        default=None,
    )
