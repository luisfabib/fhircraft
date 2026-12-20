import fhircraft.fhir.resources.validators as fhir_validators
from pydantic import Field, model_validator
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
    Reference,
    CodeableConcept,
    Quantity,
    Ratio,
    Range,
    Period,
    Timing,
    Annotation,
)
from .resource import Resource
from .domain_resource import DomainResource


class ServiceRequest(DomainResource):
    """
    A record of a request for service such as diagnostic investigations, treatments, or operations to be performed.
    """

    _abstract = False
    _type = "ServiceRequest"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/ServiceRequest"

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
        description="Identifiers assigned to this order",
        default=None,
    )
    instantiatesCanonical: Optional[ListType[fhir.canonical]] = Field(
        description="Instantiates FHIR protocol or definition",
        default=None,
    )
    instantiatesUri: Optional[ListType[fhir.uri]] = Field(
        description="Instantiates external protocol or definition",
        default=None,
    )
    basedOn: Optional[ListType[Reference]] = Field(
        description="What request fulfills",
        default=None,
    )
    replaces: Optional[ListType[Reference]] = Field(
        description="What request replaces",
        default=None,
    )
    requisition: Optional[Identifier] = Field(
        description="Composite Request ID",
        default=None,
    )
    status: fhir.code = Field(
        description="draft | active | on-hold | revoked | completed | entered-in-error | unknown",
    )
    intent: fhir.code = Field(
        description="proposal | plan | directive | order | original-order | reflex-order | filler-order | instance-order | option",
    )
    category: Optional[ListType[CodeableConcept]] = Field(
        description="Classification of service",
        default=None,
    )
    priority: Optional[fhir.code] = Field(
        description="routine | urgent | asap | stat",
        default=None,
    )
    doNotPerform: Optional[fhir.boolean] = Field(
        description="True if service/procedure should not be performed",
        default=None,
    )
    code: Optional[CodeableConcept] = Field(
        description="What is being requested/ordered",
        default=None,
    )
    orderDetail: Optional[ListType[CodeableConcept]] = Field(
        description="Additional order information",
        default=None,
    )
    quantity: Annotated[
        Optional[
            Union[
                Quantity,
                Ratio,
                Range,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Service amount",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        quantityQuantity: Optional[Quantity] = None
        quantityRatio: Optional[Ratio] = None
        quantityRange: Optional[Range] = None
    subject: Reference = Field(
        description="Individual or Entity the service is ordered for",
    )
    encounter: Optional[Reference] = Field(
        description="Encounter in which the request was created",
        default=None,
    )
    occurrence: Annotated[
        Optional[
            Union[
                fhir.dateTime,
                Period,
                Timing,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="When service should occur",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        occurrenceDateTime: Optional[fhir.dateTime] = None
        occurrencePeriod: Optional[Period] = None
        occurrenceTiming: Optional[Timing] = None
    asNeeded: Annotated[
        Optional[
            Union[
                fhir.boolean,
                CodeableConcept,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Preconditions for service",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        asNeededBoolean: Optional[fhir.boolean] = None
        asNeededCodeableConcept: Optional[CodeableConcept] = None
    authoredOn: Optional[fhir.dateTime] = Field(
        description="Date request signed",
        default=None,
    )
    requester: Optional[Reference] = Field(
        description="Who/what is requesting service",
        default=None,
    )
    performerType: Optional[CodeableConcept] = Field(
        description="Performer role",
        default=None,
    )
    performer: Optional[ListType[Reference]] = Field(
        description="Requested performer",
        default=None,
    )
    locationCode: Optional[ListType[CodeableConcept]] = Field(
        description="Requested location",
        default=None,
    )
    locationReference: Optional[ListType[Reference]] = Field(
        description="Requested location",
        default=None,
    )
    reasonCode: Optional[ListType[CodeableConcept]] = Field(
        description="Explanation/Justification for procedure or service",
        default=None,
    )
    reasonReference: Optional[ListType[Reference]] = Field(
        description="Explanation/Justification for service or service",
        default=None,
    )
    insurance: Optional[ListType[Reference]] = Field(
        description="Associated insurance coverage",
        default=None,
    )
    supportingInfo: Optional[ListType[Reference]] = Field(
        description="Additional clinical information",
        default=None,
    )
    specimen: Optional[ListType[Reference]] = Field(
        description="Procedure Samples",
        default=None,
    )
    bodySite: Optional[ListType[CodeableConcept]] = Field(
        description="Location on Body",
        default=None,
    )
    note: Optional[ListType[Annotation]] = Field(
        description="Comments",
        default=None,
    )
    patientInstruction: Optional[fhir.string] = Field(
        description="Patient or consumer-oriented instructions",
        default=None,
    )
    relevantHistory: Optional[ListType[Reference]] = Field(
        description="Request provenance",
        default=None,
    )

    @model_validator(mode="after")
    def FHIR_prr_1_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="orderDetail.empty() or code.exists()",
            human="orderDetail SHALL only be present if code is present",
            key="prr-1",
            severity="error",
        )
