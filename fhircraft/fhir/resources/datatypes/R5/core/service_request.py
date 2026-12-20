from pydantic import Field, model_validator
from typing import Optional, List as ListType, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

NoneType = type(None)

import fhircraft.fhir.resources.validators as fhir_validators


import fhircraft.fhir.resources.datatypes.R5.primitive as fhir
from fhircraft.fhir.resources.datatypes.R5.complex import (
    Element,
    Meta,
    Narrative,
    Extension,
    Identifier,
    Reference,
    CodeableConcept,
    CodeableReference,
    BackboneElement,
    Quantity,
    Ratio,
    Range,
    Period,
    Timing,
    Annotation,
)
from .resource import Resource
from .domain_resource import DomainResource


class ServiceRequestOrderDetailParameter(BackboneElement):
    """
    The parameter details for the service being requested.
    """

    code: CodeableConcept = Field(
        description="The detail of the order being requested",
    )
    value: Annotated[
        Optional[
            Union[
                Quantity,
                Ratio,
                Range,
                fhir.boolean,
                CodeableConcept,
                fhir.string,
                Period,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="The value for the order detail",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        valueQuantity: Optional[Quantity] = None
        valueRatio: Optional[Ratio] = None
        valueRange: Optional[Range] = None
        valueBoolean: Optional[fhir.boolean] = None
        valueCodeableConcept: Optional[CodeableConcept] = None
        valueString: Optional[fhir.string] = None
        valuePeriod: Optional[Period] = None


class ServiceRequestOrderDetail(BackboneElement):
    """
    Additional details and instructions about the how the services are to be delivered.   For example, and order for a urinary catheter may have an order detail for an external or indwelling catheter, or an order for a bandage may require additional instructions specifying how the bandage should be applied.
    """

    parameterFocus: Optional[CodeableReference] = Field(
        description="The context of the order details by reference",
        default=None,
    )
    parameter: ListType[ServiceRequestOrderDetailParameter] = Field(
        description="The parameter details for the service being requested",
        min_length=1,
    )


class ServiceRequestPatientInstruction(BackboneElement):
    """
    Instructions in terms that are understood by the patient or consumer.
    """

    instruction: Annotated[
        Optional[
            Union[
                fhir.markdown,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Patient or consumer-oriented instructions",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        instructionMarkdown: Optional[fhir.markdown] = None
        instructionReference: Optional[Reference] = None


class ServiceRequest(DomainResource):
    """
    A record of a request for service such as diagnostic investigations, treatments, or operations to be performed.
    """

    _abstract = False
    _type = "ServiceRequest"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/ServiceRequest"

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
        description="proposal | plan | directive | order +",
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
    code: Optional[CodeableReference] = Field(
        description="What is being requested/ordered",
        default=None,
    )
    orderDetail: Optional[ListType[ServiceRequestOrderDetail]] = Field(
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
    focus: Optional[ListType[Reference]] = Field(
        description="What the service request is about, when it is not about the subject of record",
        default=None,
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
    location: Optional[ListType[CodeableReference]] = Field(
        description="Requested location",
        default=None,
    )
    reason: Optional[ListType[CodeableReference]] = Field(
        description="Explanation/Justification for procedure or service",
        default=None,
    )
    insurance: Optional[ListType[Reference]] = Field(
        description="Associated insurance coverage",
        default=None,
    )
    supportingInfo: Optional[ListType[CodeableReference]] = Field(
        description="Additional clinical information",
        default=None,
    )
    specimen: Optional[ListType[Reference]] = Field(
        description="Procedure Samples",
        default=None,
    )
    bodySite: Optional[ListType[CodeableConcept]] = Field(
        description="Coded location on Body",
        default=None,
    )
    bodyStructure: Optional[Reference] = Field(
        description="BodyStructure-based location on the body",
        default=None,
    )
    note: Optional[ListType[Annotation]] = Field(
        description="Comments",
        default=None,
    )
    patientInstruction: Optional[ListType[ServiceRequestPatientInstruction]] = Field(
        description="Patient or consumer-oriented instructions",
        default=None,
    )
    relevantHistory: Optional[ListType[Reference]] = Field(
        description="Request provenance",
        default=None,
    )

    @model_validator(mode="after")
    def FHIR_bdystr_1_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="bodySite.exists() implies bodyStructure.empty()",
            human="bodyStructure SHALL only be present if bodySite is not present",
            key="bdystr-1",
            severity="error",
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
