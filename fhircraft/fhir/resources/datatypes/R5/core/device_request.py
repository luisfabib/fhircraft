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
    CodeableReference,
    BackboneElement,
    CodeableConcept,
    Quantity,
    Range,
    Period,
    Timing,
    Annotation,
)
from .resource import Resource
from .domain_resource import DomainResource


class DeviceRequestParameter(BackboneElement):
    """
    Specific parameters for the ordered item.  For example, the prism value for lenses.
    """

    code: Optional[CodeableConcept] = Field(
        description="Device detail",
        default=None,
    )
    value: Annotated[
        Optional[
            Union[
                CodeableConcept,
                Quantity,
                Range,
                fhir.boolean,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Value of detail",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        valueCodeableConcept: Optional[CodeableConcept] = None
        valueQuantity: Optional[Quantity] = None
        valueRange: Optional[Range] = None
        valueBoolean: Optional[fhir.boolean] = None


class DeviceRequest(DomainResource):
    """
    Represents a request a device to be provided to a specific patient. The device may be an implantable device to be subsequently implanted, or an external assistive device, such as a walker, to be delivered and subsequently be used.
    """

    _abstract = False
    _type = "DeviceRequest"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/DeviceRequest"

    identifier: Optional[ListType[Identifier]] = Field(
        description="External Request identifier",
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
    groupIdentifier: Optional[Identifier] = Field(
        description="Identifier of composite request",
        default=None,
    )
    status: Optional[fhir.code] = Field(
        description="draft | active | on-hold | revoked | completed | entered-in-error | unknown",
        default=None,
    )
    intent: fhir.code = Field(
        description="proposal | plan | directive | order | original-order | reflex-order | filler-order | instance-order | option",
    )
    priority: Optional[fhir.code] = Field(
        description="routine | urgent | asap | stat",
        default=None,
    )
    doNotPerform: Optional[fhir.boolean] = Field(
        description="True if the request is to stop or not to start using the device",
        default=None,
    )
    code: CodeableReference = Field(
        description="Device requested",
    )
    quantity: Optional[fhir.integer] = Field(
        description="Quantity of devices to supply",
        default=None,
    )
    parameter: Optional[ListType[DeviceRequestParameter]] = Field(
        description="Device details",
        default=None,
    )
    subject: Reference = Field(
        description="Focus of request",
    )
    encounter: Optional[Reference] = Field(
        description="Encounter motivating request",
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
        description="Desired time or schedule for use",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        occurrenceDateTime: Optional[fhir.dateTime] = None
        occurrencePeriod: Optional[Period] = None
        occurrenceTiming: Optional[Timing] = None
    authoredOn: Optional[fhir.dateTime] = Field(
        description="When recorded",
        default=None,
    )
    requester: Optional[Reference] = Field(
        description="Who/what submitted the device request",
        default=None,
    )
    performer: Optional[CodeableReference] = Field(
        description="Requested Filler",
        default=None,
    )
    reason: Optional[ListType[CodeableReference]] = Field(
        description="Coded/Linked Reason for request",
        default=None,
    )
    asNeeded: Optional[fhir.boolean] = Field(
        description="PRN status of request",
        default=None,
    )
    asNeededFor: Optional[CodeableConcept] = Field(
        description="Device usage reason",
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
    note: Optional[ListType[Annotation]] = Field(
        description="Notes or comments",
        default=None,
    )
    relevantHistory: Optional[ListType[Reference]] = Field(
        description="Request provenance",
        default=None,
    )

