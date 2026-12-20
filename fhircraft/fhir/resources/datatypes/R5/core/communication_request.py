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
    Reference,
    CodeableConcept,
    BackboneElement,
    Attachment,
    Period,
    CodeableReference,
    Annotation,
)
from .resource import Resource
from .domain_resource import DomainResource

class CommunicationRequestPayload(BackboneElement):
    """
    Text, attachment(s), or resource(s) to be communicated to the recipient.
    """

    content: Annotated[
        Optional[
            Union[
                Attachment,
                Reference,
                CodeableConcept,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="Message part content",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        contentAttachment: Optional[Attachment] = None
        contentReference: Optional[Reference] = None
        contentCodeableConcept: Optional[CodeableConcept] = None

class CommunicationRequest(DomainResource):
    """
    A request to convey information; e.g. the CDS system proposes that an alert be sent to a responsible provider, the CDS system proposes that the public health agency be notified about a reportable condition.
    """

    _abstract = False
    _type = "CommunicationRequest"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/CommunicationRequest"

    identifier: Optional[ListType[Identifier]] = Field(
        description="Unique identifier",
        default=None,
    )
    basedOn: Optional[ListType[Reference]] = Field(
        description="Fulfills plan or proposal",
        default=None,
    )
    replaces: Optional[ListType[Reference]] = Field(
        description="Request(s) replaced by this request",
        default=None,
    )
    groupIdentifier: Optional[Identifier] = Field(
        description="Composite request this is part of",
        default=None,
    )
    status: fhir.code = Field(
        description="draft | active | on-hold | revoked | completed | entered-in-error | unknown",
    )
    statusReason: Optional[CodeableConcept] = Field(
        description="Reason for current status",
        default=None,
    )
    intent: fhir.code = Field(
        description="proposal | plan | directive | order | original-order | reflex-order | filler-order | instance-order | option",
    )
    category: Optional[ListType[CodeableConcept]] = Field(
        description="Message category",
        default=None,
    )
    priority: Optional[fhir.code] = Field(
        description="routine | urgent | asap | stat",
        default=None,
    )
    doNotPerform: Optional[fhir.boolean] = Field(
        description="True if request is prohibiting action",
        default=None,
    )
    medium: Optional[ListType[CodeableConcept]] = Field(
        description="A channel of communication",
        default=None,
    )
    subject: Optional[Reference] = Field(
        description="Focus of message",
        default=None,
    )
    about: Optional[ListType[Reference]] = Field(
        description="Resources that pertain to this communication request",
        default=None,
    )
    encounter: Optional[Reference] = Field(
        description="The Encounter during which this CommunicationRequest was created",
        default=None,
    )
    payload: Optional[ListType[CommunicationRequestPayload]] = Field(
        description="Message payload",
        default=None,
    )
    occurrence: Annotated[
        Optional[
            Union[
                fhir.dateTime,
                Period,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="When scheduled",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        occurrenceDateTime: Optional[fhir.dateTime] = None
        occurrencePeriod: Optional[Period] = None
    authoredOn: Optional[fhir.dateTime] = Field(
        description="When request transitioned to being actionable",
        default=None,
    )
    requester: Optional[Reference] = Field(
        description="Who asks for the information to be shared",
        default=None,
    )
    recipient: Optional[ListType[Reference]] = Field(
        description="Who to share the information with",
        default=None,
    )
    informationProvider: Optional[ListType[Reference]] = Field(
        description="Who should share the information",
        default=None,
    )
    reason: Optional[ListType[CodeableReference]] = Field(
        description="Why is communication needed?",
        default=None,
    )
    note: Optional[ListType[Annotation]] = Field(
        description="Comments made about communication request",
        default=None,
    )

