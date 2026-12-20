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
    Coding,
    BackboneElement,
    Reference,
    ContactPoint,
    CodeableConcept,
    Identifier,
)
from .resource import Resource
from .domain_resource import DomainResource


class MessageHeaderDestination(BackboneElement):
    """
    The destination application which the message is intended for.
    """

    endpoint: Annotated[
        Optional[
            Union[
                fhir.url,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Actual destination address or Endpoint resource",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        endpointUrl: Optional[fhir.url] = None
        endpointReference: Optional[Reference] = None
    name: Optional[fhir.string] = Field(
        description="Name of system",
        default=None,
    )
    target: Optional[Reference] = Field(
        description="Particular delivery destination within the destination",
        default=None,
    )
    receiver: Optional[Reference] = Field(
        description='Intended "real-world" recipient for the data',
        default=None,
    )


class MessageHeaderSource(BackboneElement):
    """
    The source application from which this message originated.
    """

    endpoint: Annotated[
        Optional[
            Union[
                fhir.url,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Actual source address or Endpoint resource",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        endpointUrl: Optional[fhir.url] = None
        endpointReference: Optional[Reference] = None
    name: Optional[fhir.string] = Field(
        description="Name of system",
        default=None,
    )
    software: Optional[fhir.string] = Field(
        description="Name of software running the system",
        default=None,
    )
    version: Optional[fhir.string] = Field(
        description="Version of software running",
        default=None,
    )
    contact: Optional[ContactPoint] = Field(
        description="Human contact for problems",
        default=None,
    )


class MessageHeaderResponse(BackboneElement):
    """
    Information about the message that this message is a response to.  Only present if this message is a response.
    """

    identifier: Identifier = Field(
        description="Bundle.identifier of original message",
    )
    code: fhir.code = Field(
        description="ok | transient-error | fatal-error",
    )
    details: Optional[Reference] = Field(
        description="Specific list of hints/warnings/errors",
        default=None,
    )


class MessageHeader(DomainResource):
    """
    The header for a message exchange that is either requesting or responding to an action.  The reference(s) that are the subject of the action as well as other information related to the action are typically transmitted in a bundle in which the MessageHeader resource instance is the first resource in the bundle.
    """

    _abstract = False
    _type = "MessageHeader"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/MessageHeader"

    event: Annotated[
        Optional[
            Union[
                Coding,
                fhir.canonical,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="Event code or link to EventDefinition",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        eventCoding: Optional[Coding] = None
        eventCanonical: Optional[fhir.canonical] = None
    destination: Optional[ListType[MessageHeaderDestination]] = Field(
        description="Message destination application(s)",
        default=None,
    )
    sender: Optional[Reference] = Field(
        description="Real world sender of the message",
        default=None,
    )
    author: Optional[Reference] = Field(
        description="The source of the decision",
        default=None,
    )
    source: MessageHeaderSource = Field(
        description="Message source application",
    )
    responsible: Optional[Reference] = Field(
        description="Final responsibility for event",
        default=None,
    )
    reason: Optional[CodeableConcept] = Field(
        description="Cause of event",
        default=None,
    )
    response: Optional[MessageHeaderResponse] = Field(
        description="If this is a reply to prior message",
        default=None,
    )
    focus: Optional[ListType[Reference]] = Field(
        description="The actual content of the message",
        default=None,
    )
    definition: Optional[fhir.canonical] = Field(
        description="Link to the definition for this message",
        default=None,
    )

