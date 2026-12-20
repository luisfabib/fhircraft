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
    CodeableReference,
    CodeableConcept,
    Period,
    BackboneElement,
    Annotation,
    Address,
    Age,
    Attachment,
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


class TaskPerformer(BackboneElement):
    """
    The entity who performed the requested task.
    """

    function: Optional[CodeableConcept] = Field(
        description="Type of performance",
        default=None,
    )
    actor: Reference = Field(
        description="Who performed the task",
    )


class TaskRestriction(BackboneElement):
    """
    If the Task.focus is a request resource and the task is seeking fulfillment (i.e. is asking for the request to be actioned), this element identifies any limitations on what parts of the referenced request should be actioned.
    """

    repetitions: Optional[fhir.positiveInt] = Field(
        description="How many times to repeat",
        default=None,
    )
    period: Optional[Period] = Field(
        description="When fulfillment is sought",
        default=None,
    )
    recipient: Optional[ListType[Reference]] = Field(
        description="For whom is fulfillment sought?",
        default=None,
    )


class TaskInput(BackboneElement):
    """
    Additional information that may be needed in the execution of the task.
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
        description="Content to use in performing the task",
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


class TaskOutput(BackboneElement):
    """
    Outputs produced by the Task.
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


class Task(DomainResource):
    """
    A task to be performed.
    """

    _abstract = False
    _type = "Task"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/Task"

    identifier: Optional[ListType[Identifier]] = Field(
        description="Task Instance Identifier",
        default=None,
    )
    instantiatesCanonical: Optional[fhir.canonical] = Field(
        description="Formal definition of task",
        default=None,
    )
    instantiatesUri: Optional[fhir.uri] = Field(
        description="Formal definition of task",
        default=None,
    )
    basedOn: Optional[ListType[Reference]] = Field(
        description="Request fulfilled by this task",
        default=None,
    )
    groupIdentifier: Optional[Identifier] = Field(
        description="Requisition or grouper id",
        default=None,
    )
    partOf: Optional[ListType[Reference]] = Field(
        description="Composite task",
        default=None,
    )
    status: fhir.code = Field(
        description="draft | requested | received | accepted | +",
    )
    statusReason: Optional[CodeableReference] = Field(
        description="Reason for current status",
        default=None,
    )
    businessStatus: Optional[CodeableConcept] = Field(
        description='E.g. "Specimen collected", "IV prepped"',
        default=None,
    )
    intent: fhir.code = Field(
        description="unknown | proposal | plan | order | original-order | reflex-order | filler-order | instance-order | option",
    )
    priority: Optional[fhir.code] = Field(
        description="routine | urgent | asap | stat",
        default=None,
    )
    doNotPerform: Optional[fhir.boolean] = Field(
        description="True if Task is prohibiting action",
        default=None,
    )
    code: Optional[CodeableConcept] = Field(
        description="Task Type",
        default=None,
    )
    description: Optional[fhir.string] = Field(
        description="Human-readable explanation of task",
        default=None,
    )
    focus: Optional[Reference] = Field(
        description="What task is acting on",
        default=None,
    )
    for_: Optional[Reference] = Field(
        description="Beneficiary of the Task",
        default=None,
        alias="for",
    )
    encounter: Optional[Reference] = Field(
        description="Healthcare event during which this task originated",
        default=None,
    )
    requestedPeriod: Optional[Period] = Field(
        description="When the task should be performed",
        default=None,
    )
    executionPeriod: Optional[Period] = Field(
        description="Start and end time of execution",
        default=None,
    )
    authoredOn: Optional[fhir.dateTime] = Field(
        description="Task Creation date",
        default=None,
    )
    lastModified: Optional[fhir.dateTime] = Field(
        description="Task Last Modified date",
        default=None,
    )
    requester: Optional[Reference] = Field(
        description="Who is asking for task to be done",
        default=None,
    )
    requestedPerformer: Optional[ListType[CodeableReference]] = Field(
        description="Who should perform Task",
        default=None,
    )
    owner: Optional[Reference] = Field(
        description="Responsible individual",
        default=None,
    )
    performer: Optional[ListType[TaskPerformer]] = Field(
        description="Who or what performed the task",
        default=None,
    )
    location: Optional[Reference] = Field(
        description="Where task occurs",
        default=None,
    )
    reason: Optional[ListType[CodeableReference]] = Field(
        description="Why task is needed",
        default=None,
    )
    insurance: Optional[ListType[Reference]] = Field(
        description="Associated insurance coverage",
        default=None,
    )
    note: Optional[ListType[Annotation]] = Field(
        description="Comments made about the task",
        default=None,
    )
    relevantHistory: Optional[ListType[Reference]] = Field(
        description="Key events in history of the Task",
        default=None,
    )
    restriction: Optional[TaskRestriction] = Field(
        description="Constraints on fulfillment tasks",
        default=None,
    )
    input: Optional[ListType[TaskInput]] = Field(
        description="Information used to perform task",
        default=None,
    )
    output: Optional[ListType[TaskOutput]] = Field(
        description="Information produced as part of task",
        default=None,
    )

    @model_validator(mode="after")
    def FHIR_inv_1_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="lastModified.exists().not() or authoredOn.exists().not() or lastModified >= authoredOn",
            human="Last modified date must be greater than or equal to authored-on date.",
            key="inv-1",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_tsk_1_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="restriction.exists() implies code.coding.where(code='fulfill' and system='http://hl7.org/fhir/CodeSystem/task-code').exists() and focus.exists()",
            human="Task.restriction is only allowed if the Task is seeking fulfillment and a focus is specified.",
            key="tsk-1",
            severity="error",
        )
