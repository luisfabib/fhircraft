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
    BackboneElement,
    CodeableConcept,
    Period,
    Timing,
    Quantity,
    Range,
    Ratio,
    SampledData,
    Attachment,
    Annotation,
)
from .resource import Resource
from .domain_resource import DomainResource


class ObservationTriggeredBy(BackboneElement):
    """
    Identifies the observation(s) that triggered the performance of this observation.
    """

    observation: Reference = Field(
        description="Triggering observation",
    )
    type: fhir.code = Field(
        description="reflex | repeat | re-run",
    )
    reason: Optional[fhir.string] = Field(
        description="Reason that the observation was triggered",
        default=None,
    )


class ObservationReferenceRange(BackboneElement):
    """
    Guidance on how to interpret the value by comparison to a normal or recommended range.  Multiple reference ranges are interpreted as an "OR".   In other words, to represent two distinct target populations, two `referenceRange` elements would be used.
    """

    low: Optional[Quantity] = Field(
        description="Low Range, if relevant",
        default=None,
    )
    high: Optional[Quantity] = Field(
        description="High Range, if relevant",
        default=None,
    )
    normalValue: Optional[CodeableConcept] = Field(
        description="Normal value, if relevant",
        default=None,
    )
    type: Optional[CodeableConcept] = Field(
        description="Reference range qualifier",
        default=None,
    )
    appliesTo: Optional[ListType[CodeableConcept]] = Field(
        description="Reference range population",
        default=None,
    )
    age: Optional[Range] = Field(
        description="Applicable age range, if relevant",
        default=None,
    )
    text: Optional[fhir.markdown] = Field(
        description="Text based reference range in an observation",
        default=None,
    )


class ObservationComponentReferenceRange(BackboneElement):
    """
    Guidance on how to interpret the value by comparison to a normal or recommended range.
    """

    low: Optional[Quantity] = Field(
        description="Low Range, if relevant",
        default=None,
    )
    high: Optional[Quantity] = Field(
        description="High Range, if relevant",
        default=None,
    )
    normalValue: Optional[CodeableConcept] = Field(
        description="Normal value, if relevant",
        default=None,
    )
    type: Optional[CodeableConcept] = Field(
        description="Reference range qualifier",
        default=None,
    )
    appliesTo: Optional[ListType[CodeableConcept]] = Field(
        description="Reference range population",
        default=None,
    )
    age: Optional[Range] = Field(
        description="Applicable age range, if relevant",
        default=None,
    )
    text: Optional[fhir.markdown] = Field(
        description="Text based reference range in an observation",
        default=None,
    )


class ObservationComponent(BackboneElement):
    """
    Some observations have multiple component observations.  These component observations are expressed as separate code value pairs that share the same attributes.  Examples include systolic and diastolic component observations for blood pressure measurement and multiple component observations for genetics observations.
    """

    code: CodeableConcept = Field(
        description="Type of component observation (code / type)",
    )
    value: Annotated[
        Optional[
            Union[
                Quantity,
                CodeableConcept,
                fhir.string,
                fhir.boolean,
                fhir.integer,
                Range,
                Ratio,
                SampledData,
                fhir.time_,
                fhir.dateTime,
                Period,
                Attachment,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Actual component result",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        valueQuantity: Optional[Quantity] = None
        valueCodeableConcept: Optional[CodeableConcept] = None
        valueString: Optional[fhir.string] = None
        valueBoolean: Optional[fhir.boolean] = None
        valueInteger: Optional[fhir.integer] = None
        valueRange: Optional[Range] = None
        valueRatio: Optional[Ratio] = None
        valueSampledData: Optional[SampledData] = None
        valueTime: Optional[fhir.time_] = None
        valueDateTime: Optional[fhir.dateTime] = None
        valuePeriod: Optional[Period] = None
        valueAttachment: Optional[Attachment] = None
        valueReference: Optional[Reference] = None
    dataAbsentReason: Optional[CodeableConcept] = Field(
        description="Why the component result is missing",
        default=None,
    )
    interpretation: Optional[ListType[CodeableConcept]] = Field(
        description="High, low, normal, etc",
        default=None,
    )
    referenceRange: Optional[ListType[ObservationComponentReferenceRange]] = Field(
        description="Provides guide for interpretation of component result",
        default=None,
    )


class Observation(DomainResource):
    """
    Measurements and simple assertions made about a patient, device or other subject.
    """

    _abstract = False
    _type = "Observation"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/Observation"

    identifier: Optional[ListType[Identifier]] = Field(
        description="Business Identifier for observation",
        default=None,
    )
    instantiates: Annotated[
        Optional[
            Union[
                fhir.canonical,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Instantiates FHIR ObservationDefinition",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        instantiatesCanonical: Optional[fhir.canonical] = None
        instantiatesReference: Optional[Reference] = None
    basedOn: Optional[ListType[Reference]] = Field(
        description="Fulfills plan, proposal or order",
        default=None,
    )
    triggeredBy: Optional[ListType[ObservationTriggeredBy]] = Field(
        description="Triggering observation(s)",
        default=None,
    )
    partOf: Optional[ListType[Reference]] = Field(
        description="Part of referenced event",
        default=None,
    )
    status: fhir.code = Field(
        description="registered | preliminary | final | amended +",
    )
    category: Optional[ListType[CodeableConcept]] = Field(
        description="Classification of  type of observation",
        default=None,
    )
    code: CodeableConcept = Field(
        description="Type of observation (code / type)",
    )
    subject: Optional[Reference] = Field(
        description="Who and/or what the observation is about",
        default=None,
    )
    focus: Optional[ListType[Reference]] = Field(
        description="What the observation is about, when it is not about the subject of record",
        default=None,
    )
    encounter: Optional[Reference] = Field(
        description="Healthcare event during which this observation is made",
        default=None,
    )
    effective: Annotated[
        Optional[
            Union[
                fhir.dateTime,
                Period,
                Timing,
                fhir.instant,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Clinically relevant time/time-period for observation",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        effectiveDateTime: Optional[fhir.dateTime] = None
        effectivePeriod: Optional[Period] = None
        effectiveTiming: Optional[Timing] = None
        effectiveInstant: Optional[fhir.instant] = None
    issued: Optional[fhir.instant] = Field(
        description="Date/time this version was made available",
        default=None,
    )
    performer: Optional[ListType[Reference]] = Field(
        description="Who is responsible for the observation",
        default=None,
    )
    value: Annotated[
        Optional[
            Union[
                Quantity,
                CodeableConcept,
                fhir.string,
                fhir.boolean,
                fhir.integer,
                Range,
                Ratio,
                SampledData,
                fhir.time_,
                fhir.dateTime,
                Period,
                Attachment,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Actual result",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        valueQuantity: Optional[Quantity] = None
        valueCodeableConcept: Optional[CodeableConcept] = None
        valueString: Optional[fhir.string] = None
        valueBoolean: Optional[fhir.boolean] = None
        valueInteger: Optional[fhir.integer] = None
        valueRange: Optional[Range] = None
        valueRatio: Optional[Ratio] = None
        valueSampledData: Optional[SampledData] = None
        valueTime: Optional[fhir.time_] = None
        valueDateTime: Optional[fhir.dateTime] = None
        valuePeriod: Optional[Period] = None
        valueAttachment: Optional[Attachment] = None
        valueReference: Optional[Reference] = None
    dataAbsentReason: Optional[CodeableConcept] = Field(
        description="Why the result is missing",
        default=None,
    )
    interpretation: Optional[ListType[CodeableConcept]] = Field(
        description="High, low, normal, etc",
        default=None,
    )
    note: Optional[ListType[Annotation]] = Field(
        description="Comments about the observation",
        default=None,
    )
    bodySite: Optional[CodeableConcept] = Field(
        description="Observed body part",
        default=None,
    )
    bodyStructure: Optional[Reference] = Field(
        description="Observed body structure",
        default=None,
    )
    method: Optional[CodeableConcept] = Field(
        description="How it was done",
        default=None,
    )
    specimen: Optional[Reference] = Field(
        description="Specimen used for this observation",
        default=None,
    )
    device: Optional[Reference] = Field(
        description="A reference to the device that generates the measurements or the device settings for the device",
        default=None,
    )
    referenceRange: Optional[ListType[ObservationReferenceRange]] = Field(
        description="Provides guide for interpretation",
        default=None,
    )
    hasMember: Optional[ListType[Reference]] = Field(
        description="Related resource that belongs to the Observation group",
        default=None,
    )
    derivedFrom: Optional[ListType[Reference]] = Field(
        description="Related resource from which the observation is made",
        default=None,
    )
    component: Optional[ListType[ObservationComponent]] = Field(
        description="Component results",
        default=None,
    )

    @model_validator(mode="after")
    def FHIR_obs_3_constraint_validator(self):
        return fhir_validators.validate_element_constraint(
            self,
            elements=("referenceRange",),
            expression="low.exists() or high.exists() or text.exists()",
            human="Must have at least a low or a high or text",
            key="obs-3",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_obs_6_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="dataAbsentReason.empty() or value.empty()",
            human="dataAbsentReason SHALL only be present if Observation.value[x] is not present",
            key="obs-6",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_obs_7_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="value.empty() or component.code.where(coding.intersect(%resource.code.coding).exists()).empty()",
            human="If Observation.component.code is the same as Observation.code, then Observation.value SHALL NOT be present (the Observation.component.value[x] holds the value).",
            key="obs-7",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_obs_8_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="bodySite.exists() implies bodyStructure.empty()",
            human="bodyStructure SHALL only be present if Observation.bodySite is not present",
            key="obs-8",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_obs_9_constraint_validator(self):
        return fhir_validators.validate_element_constraint(
            self,
            elements=("specimen",),
            expression="(reference.resolve().exists() and reference.resolve() is Group) implies reference.resolve().member.entity.resolve().all($this is Specimen)",
            human="If Observation.specimen is a reference to Group, the group can only have specimens",
            key="obs-9",
            severity="error",
        )
