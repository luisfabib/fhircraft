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
    Annotation,
    BackboneElement,
    Period,
    Address,
    Age,
    Attachment,
    CodeableReference,
    Coding,
    ContactPoint,
    Count,
    Distance,
    Duration,
    HumanName,
    Money,
    Quantity,
    Range,
    Ratio,
    RatioRange,
    SampledData,
    Signature,
    Timing,
    ContactDetail,
    DataRequirement,
    Expression,
    ParameterDefinition,
    RelatedArtifact,
    TriggerDefinition,
    UsageContext,
    Availability,
    ExtendedContactDetail,
    Dosage,
)
from .resource import Resource
from .domain_resource import DomainResource


class TransportRestriction(BackboneElement):
    """
    If the Transport.focus is a request resource and the transport is seeking fulfillment (i.e. is asking for the request to be actioned), this element identifies any limitations on what parts of the referenced request should be actioned.
    """

    repetitions: Optional[fhir.positiveInt] = Field(
        description="How many times to repeat",
        default=None,
    )
    period: Optional[Period] = Field(
        description="When fulfillment sought",
        default=None,
    )
    recipient: Optional[ListType[Reference]] = Field(
        description="For whom is fulfillment sought?",
        default=None,
    )


class TransportInput(BackboneElement):
    """
    Additional information that may be needed in the execution of the transport.
    """

    type: CodeableConcept = Field(
        description="Label for the input",
    )
    value: Annotated[
        Optional[
            Union[
                fhir.base64Binary,
                fhir.boolean,
                fhir.canonical,
                fhir.code,
                fhir.date_,
                fhir.dateTime,
                fhir.decimal,
                fhir.id_,
                fhir.instant,
                fhir.integer,
                fhir.integer64,
                fhir.markdown,
                fhir.oid,
                fhir.positiveInt,
                fhir.string,
                fhir.time_,
                fhir.unsignedInt,
                fhir.uri,
                fhir.url,
                fhir.uuid,
                Address,
                Age,
                Annotation,
                Attachment,
                CodeableConcept,
                CodeableReference,
                Coding,
                ContactPoint,
                Count,
                Distance,
                Duration,
                HumanName,
                Identifier,
                Money,
                Period,
                Quantity,
                Range,
                Ratio,
                RatioRange,
                Reference,
                SampledData,
                Signature,
                Timing,
                ContactDetail,
                DataRequirement,
                Expression,
                ParameterDefinition,
                RelatedArtifact,
                TriggerDefinition,
                UsageContext,
                Availability,
                ExtendedContactDetail,
                Dosage,
                Meta,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="Content to use in performing the transport",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        valueBase64Binary: Optional[fhir.base64Binary] = None
        valueBoolean: Optional[fhir.boolean] = None
        valueCanonical: Optional[fhir.canonical] = None
        valueCode: Optional[fhir.code] = None
        valueDate: Optional[fhir.date_] = None
        valueDateTime: Optional[fhir.dateTime] = None
        valueDecimal: Optional[fhir.decimal] = None
        valueId: Optional[fhir.id_] = None
        valueInstant: Optional[fhir.instant] = None
        valueInteger: Optional[fhir.integer] = None
        valueInteger64: Optional[fhir.integer64] = None
        valueMarkdown: Optional[fhir.markdown] = None
        valueOid: Optional[fhir.oid] = None
        valuePositiveInt: Optional[fhir.positiveInt] = None
        valueString: Optional[fhir.string] = None
        valueTime: Optional[fhir.time_] = None
        valueUnsignedInt: Optional[fhir.unsignedInt] = None
        valueUri: Optional[fhir.uri] = None
        valueUrl: Optional[fhir.url] = None
        valueUuid: Optional[fhir.uuid] = None
        valueAddress: Optional[Address] = None
        valueAge: Optional[Age] = None
        valueAnnotation: Optional[Annotation] = None
        valueAttachment: Optional[Attachment] = None
        valueCodeableConcept: Optional[CodeableConcept] = None
        valueCodeableReference: Optional[CodeableReference] = None
        valueCoding: Optional[Coding] = None
        valueContactPoint: Optional[ContactPoint] = None
        valueCount: Optional[Count] = None
        valueDistance: Optional[Distance] = None
        valueDuration: Optional[Duration] = None
        valueHumanName: Optional[HumanName] = None
        valueIdentifier: Optional[Identifier] = None
        valueMoney: Optional[Money] = None
        valuePeriod: Optional[Period] = None
        valueQuantity: Optional[Quantity] = None
        valueRange: Optional[Range] = None
        valueRatio: Optional[Ratio] = None
        valueRatioRange: Optional[RatioRange] = None
        valueReference: Optional[Reference] = None
        valueSampledData: Optional[SampledData] = None
        valueSignature: Optional[Signature] = None
        valueTiming: Optional[Timing] = None
        valueContactDetail: Optional[ContactDetail] = None
        valueDataRequirement: Optional[DataRequirement] = None
        valueExpression: Optional[Expression] = None
        valueParameterDefinition: Optional[ParameterDefinition] = None
        valueRelatedArtifact: Optional[RelatedArtifact] = None
        valueTriggerDefinition: Optional[TriggerDefinition] = None
        valueUsageContext: Optional[UsageContext] = None
        valueAvailability: Optional[Availability] = None
        valueExtendedContactDetail: Optional[ExtendedContactDetail] = None
        valueDosage: Optional[Dosage] = None
        valueMeta: Optional[Meta] = None


class TransportOutput(BackboneElement):
    """
    Outputs produced by the Transport.
    """

    type: CodeableConcept = Field(
        description="Label for output",
    )
    value: Annotated[
        Optional[
            Union[
                fhir.base64Binary,
                fhir.boolean,
                fhir.canonical,
                fhir.code,
                fhir.date_,
                fhir.dateTime,
                fhir.decimal,
                fhir.id_,
                fhir.instant,
                fhir.integer,
                fhir.integer64,
                fhir.markdown,
                fhir.oid,
                fhir.positiveInt,
                fhir.string,
                fhir.time_,
                fhir.unsignedInt,
                fhir.uri,
                fhir.url,
                fhir.uuid,
                Address,
                Age,
                Annotation,
                Attachment,
                CodeableConcept,
                CodeableReference,
                Coding,
                ContactPoint,
                Count,
                Distance,
                Duration,
                HumanName,
                Identifier,
                Money,
                Period,
                Quantity,
                Range,
                Ratio,
                RatioRange,
                Reference,
                SampledData,
                Signature,
                Timing,
                ContactDetail,
                DataRequirement,
                Expression,
                ParameterDefinition,
                RelatedArtifact,
                TriggerDefinition,
                UsageContext,
                Availability,
                ExtendedContactDetail,
                Dosage,
                Meta,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="Result of output",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        valueBase64Binary: Optional[fhir.base64Binary] = None
        valueBoolean: Optional[fhir.boolean] = None
        valueCanonical: Optional[fhir.canonical] = None
        valueCode: Optional[fhir.code] = None
        valueDate: Optional[fhir.date_] = None
        valueDateTime: Optional[fhir.dateTime] = None
        valueDecimal: Optional[fhir.decimal] = None
        valueId: Optional[fhir.id_] = None
        valueInstant: Optional[fhir.instant] = None
        valueInteger: Optional[fhir.integer] = None
        valueInteger64: Optional[fhir.integer64] = None
        valueMarkdown: Optional[fhir.markdown] = None
        valueOid: Optional[fhir.oid] = None
        valuePositiveInt: Optional[fhir.positiveInt] = None
        valueString: Optional[fhir.string] = None
        valueTime: Optional[fhir.time_] = None
        valueUnsignedInt: Optional[fhir.unsignedInt] = None
        valueUri: Optional[fhir.uri] = None
        valueUrl: Optional[fhir.url] = None
        valueUuid: Optional[fhir.uuid] = None
        valueAddress: Optional[Address] = None
        valueAge: Optional[Age] = None
        valueAnnotation: Optional[Annotation] = None
        valueAttachment: Optional[Attachment] = None
        valueCodeableConcept: Optional[CodeableConcept] = None
        valueCodeableReference: Optional[CodeableReference] = None
        valueCoding: Optional[Coding] = None
        valueContactPoint: Optional[ContactPoint] = None
        valueCount: Optional[Count] = None
        valueDistance: Optional[Distance] = None
        valueDuration: Optional[Duration] = None
        valueHumanName: Optional[HumanName] = None
        valueIdentifier: Optional[Identifier] = None
        valueMoney: Optional[Money] = None
        valuePeriod: Optional[Period] = None
        valueQuantity: Optional[Quantity] = None
        valueRange: Optional[Range] = None
        valueRatio: Optional[Ratio] = None
        valueRatioRange: Optional[RatioRange] = None
        valueReference: Optional[Reference] = None
        valueSampledData: Optional[SampledData] = None
        valueSignature: Optional[Signature] = None
        valueTiming: Optional[Timing] = None
        valueContactDetail: Optional[ContactDetail] = None
        valueDataRequirement: Optional[DataRequirement] = None
        valueExpression: Optional[Expression] = None
        valueParameterDefinition: Optional[ParameterDefinition] = None
        valueRelatedArtifact: Optional[RelatedArtifact] = None
        valueTriggerDefinition: Optional[TriggerDefinition] = None
        valueUsageContext: Optional[UsageContext] = None
        valueAvailability: Optional[Availability] = None
        valueExtendedContactDetail: Optional[ExtendedContactDetail] = None
        valueDosage: Optional[Dosage] = None
        valueMeta: Optional[Meta] = None


class Transport(DomainResource):
    """
    Record of transport.
    """

    _abstract = False
    _type = "Transport"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/Transport"

    identifier: Optional[ListType[Identifier]] = Field(
        description="External identifier",
        default=None,
    )
    instantiatesCanonical: Optional[fhir.canonical] = Field(
        description="Formal definition of transport",
        default=None,
    )
    instantiatesUri: Optional[fhir.uri] = Field(
        description="Formal definition of transport",
        default=None,
    )
    basedOn: Optional[ListType[Reference]] = Field(
        description="Request fulfilled by this transport",
        default=None,
    )
    groupIdentifier: Optional[Identifier] = Field(
        description="Requisition or grouper id",
        default=None,
    )
    partOf: Optional[ListType[Reference]] = Field(
        description="Part of referenced event",
        default=None,
    )
    status: Optional[fhir.code] = Field(
        description="in-progress | completed | abandoned | cancelled | planned | entered-in-error",
        default=None,
    )
    statusReason: Optional[CodeableConcept] = Field(
        description="Reason for current status",
        default=None,
    )
    intent: fhir.code = Field(
        description="unknown | proposal | plan | order | original-order | reflex-order | filler-order | instance-order | option",
    )
    priority: Optional[fhir.code] = Field(
        description="routine | urgent | asap | stat",
        default=None,
    )
    code: Optional[CodeableConcept] = Field(
        description="Transport Type",
        default=None,
    )
    description: Optional[fhir.string] = Field(
        description="Human-readable explanation of transport",
        default=None,
    )
    focus: Optional[Reference] = Field(
        description="What transport is acting on",
        default=None,
    )
    for_: Optional[Reference] = Field(
        description="Beneficiary of the Transport",
        default=None,
        alias="for",
    )
    encounter: Optional[Reference] = Field(
        description="Healthcare event during which this transport originated",
        default=None,
    )
    completionTime: Optional[fhir.dateTime] = Field(
        description="Completion time of the event (the occurrence)",
        default=None,
    )
    authoredOn: Optional[fhir.dateTime] = Field(
        description="Transport Creation date",
        default=None,
    )
    lastModified: Optional[fhir.dateTime] = Field(
        description="Transport Last Modified date",
        default=None,
    )
    requester: Optional[Reference] = Field(
        description="Who is asking for transport to be done",
        default=None,
    )
    performerType: Optional[ListType[CodeableConcept]] = Field(
        description="Requested performer",
        default=None,
    )
    owner: Optional[Reference] = Field(
        description="Responsible individual",
        default=None,
    )
    location: Optional[Reference] = Field(
        description="Where transport occurs",
        default=None,
    )
    insurance: Optional[ListType[Reference]] = Field(
        description="Associated insurance coverage",
        default=None,
    )
    note: Optional[ListType[Annotation]] = Field(
        description="Comments made about the transport",
        default=None,
    )
    relevantHistory: Optional[ListType[Reference]] = Field(
        description="Key events in history of the Transport",
        default=None,
    )
    restriction: Optional[TransportRestriction] = Field(
        description="Constraints on fulfillment transports",
        default=None,
    )
    input: Optional[ListType[TransportInput]] = Field(
        description="Information used to perform transport",
        default=None,
    )
    output: Optional[ListType[TransportOutput]] = Field(
        description="Information produced as part of transport",
        default=None,
    )
    requestedLocation: Reference = Field(
        description="The desired location",
    )
    currentLocation: Reference = Field(
        description="The entity current location",
    )
    reason: Optional[CodeableReference] = Field(
        description="Why transport is needed",
        default=None,
    )
    history: Optional[Reference] = Field(
        description="Parent (or preceding) transport",
        default=None,
    )
