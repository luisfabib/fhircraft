from typing import List, Optional, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

from pydantic import Field, model_validator
import fhircraft.fhir.resources.datatypes.R5.primitive as fhir
from fhircraft.fhir.resources.validators import (
    validate_element_constraint,
    validate_model_constraint,
)

from fhircraft.fhir.resources.datatypes.R5.complex import (
    Address,
    Age,
    Annotation,
    Attachment,
    BackboneType,
    CodeableConcept,
    CodeableReference,
    Coding,
    ContactDetail,
    ContactPoint,
    Count,
    DataRequirement,
    Dosage,
    Element,
    Expression,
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
    Distance,
    Duration,
    HumanName,
    Identifier,
    Meta,
    ParameterDefinition,
    RelatedArtifact,
    TriggerDefinition,
    UsageContext,
    ExtendedContactDetail,
    Availability,
)


class ElementDefinitionSlicingDiscriminator(Element):
    """
    Designates which child elements are used to discriminate between the slices when processing an instance. If one or more discriminators are provided, the value of the child elements in the instance data SHALL completely distinguish which slice the element in the resource matches based on the allowed values for those elements in each of the slices.
    """

    _type = "ElementDefinitionSlicingDiscriminator"

    type: fhir.code = Field(
        description="value | exists | type | profile | position",
    )
    path: fhir.string = Field(
        description="Path to element value",
    )


class ElementDefinitionSlicing(Element):
    """
    Indicates that the element is sliced into a set of alternative definitions (i.e. in a structure definition, there are multiple different constraints on a single element in the base resource). Slicing can be used in any resource that has cardinality ..* on the base resource, or any resource with a choice of types. The set of slices is any elements that come after this in the element sequence that have the same path, until a shorter path occurs (the shorter path terminates the set).
    """

    _type = "ElementDefinitionSlicing"

    discriminator: Optional[List[ElementDefinitionSlicingDiscriminator]] = Field(
        description="Element values that are used to distinguish the slices",
        default=None,
    )
    description: Optional[fhir.string] = Field(
        description="Text description of how slicing works (or not)",
        default=None,
    )
    ordered: Optional[fhir.boolean] = Field(
        description="If elements must be in same order as slices",
        default=None,
    )
    rules: fhir.code = Field(
        description="closed | open | openAtEnd",
    )


class ElementDefinitionBase(Element):
    """
    Information about the base definition of the element, provided to make it unnecessary for tools to trace the deviation of the element through the derived and related profiles. When the element definition is not the original definition of an element - e.g. either in a constraint on another type, or for elements from a super type in a snap shot - then the information in provided in the element definition may be different to the base definition. On the original definition of the element, it will be same.
    """

    _type = "ElementDefinitionBase"

    path: fhir.string = Field(
        description="Path that identifies the base element",
    )
    min: fhir.unsignedInt = Field(
        description="Min cardinality of the base element",
    )
    max: fhir.string = Field(
        description="Max cardinality of the base element",
    )


class ElementDefinitionType(Element):
    """
    The data type or resource that the value of this element is permitted to be.
    """

    _type = "ElementDefinitionType"

    code: fhir.uri = Field(
        description="Data type or Resource (reference to definition)",
    )
    profile: Optional[List[fhir.canonical]] = Field(
        description="Profiles (StructureDefinition or IG) - one must apply",
        default=None,
    )
    targetProfile: Optional[List[fhir.canonical]] = Field(
        description="Profile (StructureDefinition or IG) on the Reference/canonical target - one must apply",
        default=None,
    )
    aggregation: Optional[List[fhir.code]] = Field(
        description="contained | referenced | bundled - how aggregated",
        default=None,
    )
    versioning: Optional[fhir.code] = Field(
        description="either | independent | specific",
        default=None,
    )


class ElementDefinitionExample(Element):
    """
    A sample value for this element demonstrating the type of information that would typically be found in the element.
    """

    _type = "ElementDefinitionExample"

    label: fhir.string = Field(
        description="Describes the purpose of this example",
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
        description="Value of Example (one of allowed types)",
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


class ElementDefinitionConstraint(Element):
    """
    Formal constraints such as co-occurrence and other constraints that can be computationally evaluated within the context of the instance.
    """

    _type = "ElementDefinitionConstraint"

    key: fhir.id_ = Field(
        description="Target of \u0027condition\u0027 reference above",
    )
    requirements: Optional[fhir.markdown] = Field(
        description="Why this constraint is necessary or appropriate",
        default=None,
    )
    severity: fhir.code = Field(
        description="error | warning",
    )
    suppress: Optional[fhir.boolean] = Field(
        description="Suppress warning or hint in profile",
        default=None,
    )
    human: fhir.string = Field(
        description="Human description of constraint",
    )
    expression: Optional[fhir.string] = Field(
        description="FHIRPath expression of constraint",
        default=None,
    )
    source: Optional[fhir.canonical] = Field(
        description="Reference to original source of constraint",
        default=None,
    )


class ElementDefinitionBindingAdditional(Element):
    """
    Additional bindings that help applications implementing this element. Additional bindings do not replace the main binding but provide more information and/or context.
    """

    _type = "ElementDefinitionBindingAdditional"

    purpose: fhir.code = Field(
        description="maximum | minimum | required | extensible | candidate | current | preferred | ui | starter | component",
    )
    valueSet: fhir.canonical = Field(
        description="The value set for the additional binding",
    )
    documentation: Optional[fhir.markdown] = Field(
        description="Documentation of the purpose of use of the binding",
        default=None,
    )
    shortDoco: Optional[fhir.string] = Field(
        description="Concise documentation - for summary tables",
        default=None,
    )
    usage: Optional[List[UsageContext]] = Field(
        description="Qualifies the usage - jurisdiction, gender, workflow status etc.",
        default=None,
    )
    any: Optional[fhir.boolean] = Field(
        description="Whether binding can applies to all repeats, or just one",
        default=None,
    )


class ElementDefinitionBinding(Element):
    """
    Binds to a value set if this element is coded (code, Coding, CodeableConcept, Quantity), or the data types (string, uri).
    """

    _type = "ElementDefinitionBinding"

    strength: fhir.code = Field(
        description="required | extensible | preferred | example",
    )
    description: Optional[fhir.markdown] = Field(
        description="Intended use of codes in the bound value set",
        default=None,
    )
    valueSet: Optional[fhir.canonical] = Field(
        description="Source of value set",
        default=None,
    )
    additional: Optional[List[ElementDefinitionBindingAdditional]] = Field(
        description="Additional Bindings - more rules about the binding",
        default=None,
    )


class ElementDefinitionMapping(Element):
    """
    Identifies a concept from an external specification that roughly corresponds to this element.
    """

    _type = "ElementDefinitionMapping"

    identity: fhir.id_ = Field(
        description="Reference to mapping declaration",
    )
    language: Optional[fhir.code] = Field(
        description="Computable language of mapping",
        default=None,
    )
    map: fhir.string = Field(
        description="Details of the mapping",
    )
    comment: Optional[fhir.markdown] = Field(
        description="Comments about the mapping or its use",
        default=None,
    )


class ElementDefinition(BackboneType):
    """
    ElementDefinition Type: Captures constraints on each element within the resource, profile, or extension.
    """

    _type = "ElementDefinition"

    path: fhir.string = Field(
        description="Path of the element in the hierarchy of elements",
    )
    representation: Optional[List[fhir.code]] = Field(
        description="xmlAttr | xmlText | typeAttr | cdaText | xhtml",
        default=None,
    )
    sliceName: Optional[fhir.string] = Field(
        description="Name for this particular element (in a set of slices)",
        default=None,
    )
    sliceIsConstraining: Optional[fhir.boolean] = Field(
        description="If this slice definition constrains an inherited slice definition (or not)",
        default=None,
    )
    label: Optional[fhir.string] = Field(
        description="Name for element to display with or prompt for element",
        default=None,
    )
    code: Optional[List[Coding]] = Field(
        description="Corresponding codes in terminologies",
        default=None,
    )
    slicing: Optional[ElementDefinitionSlicing] = Field(
        description="This element is sliced - slices follow",
        default=None,
    )
    short: Optional[fhir.string] = Field(
        description="Concise definition for space-constrained presentation",
        default=None,
    )
    definition: Optional[fhir.markdown] = Field(
        description="Full formal definition as narrative text",
        default=None,
    )
    comment: Optional[fhir.markdown] = Field(
        description="Comments about the use of this element",
        default=None,
    )
    requirements: Optional[fhir.markdown] = Field(
        description="Why this resource has been created",
        default=None,
    )
    alias: Optional[List[fhir.string]] = Field(
        description="Other names",
        default=None,
    )
    min: Optional[fhir.unsignedInt] = Field(
        description="Minimum Cardinality",
        default=None,
    )
    max: Optional[fhir.string] = Field(
        description="Maximum Cardinality (a number or *)",
        default=None,
    )
    base: Optional[ElementDefinitionBase] = Field(
        description="Base definition information for tools",
        default=None,
    )
    contentReference: Optional[fhir.uri] = Field(
        description="Reference to definition of content for the element",
        default=None,
    )
    type: Optional[List[ElementDefinitionType]] = Field(
        description="Data type and Profile for this element",
        default=None,
    )
    defaultValue: Annotated[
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
        TypeChoice(),
    ] = Field(
        description="Specified value if missing from instance",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        defaultValueBase64Binary: Optional[fhir.base64Binary] = None
        defaultValueBoolean: Optional[fhir.boolean] = None
        defaultValueCanonical: Optional[fhir.canonical] = None
        defaultValueCode: Optional[fhir.code] = None
        defaultValueDate: Optional[fhir.date_] = None
        defaultValueDateTime: Optional[fhir.dateTime] = None
        defaultValueDecimal: Optional[fhir.decimal] = None
        defaultValueId: Optional[fhir.id_] = None
        defaultValueInstant: Optional[fhir.instant] = None
        defaultValueInteger: Optional[fhir.integer] = None
        defaultValueInteger64: Optional[fhir.integer64] = None
        defaultValueMarkdown: Optional[fhir.markdown] = None
        defaultValueOid: Optional[fhir.oid] = None
        defaultValuePositiveInt: Optional[fhir.positiveInt] = None
        defaultValueString: Optional[fhir.string] = None
        defaultValueTime: Optional[fhir.time_] = None
        defaultValueUnsignedInt: Optional[fhir.unsignedInt] = None
        defaultValueUri: Optional[fhir.uri] = None
        defaultValueUrl: Optional[fhir.url] = None
        defaultValueUuid: Optional[fhir.uuid] = None
        defaultValueAddress: Optional[Address] = None
        defaultValueAge: Optional[Age] = None
        defaultValueAnnotation: Optional[Annotation] = None
        defaultValueAttachment: Optional[Attachment] = None
        defaultValueCodeableConcept: Optional[CodeableConcept] = None
        defaultValueCodeableReference: Optional[CodeableReference] = None
        defaultValueCoding: Optional[Coding] = None
        defaultValueContactPoint: Optional[ContactPoint] = None
        defaultValueCount: Optional[Count] = None
        defaultValueDistance: Optional[Distance] = None
        defaultValueDuration: Optional[Duration] = None
        defaultValueHumanName: Optional[HumanName] = None
        defaultValueIdentifier: Optional[Identifier] = None
        defaultValueMoney: Optional[Money] = None
        defaultValuePeriod: Optional[Period] = None
        defaultValueQuantity: Optional[Quantity] = None
        defaultValueRange: Optional[Range] = None
        defaultValueRatio: Optional[Ratio] = None
        defaultValueRatioRange: Optional[RatioRange] = None
        defaultValueReference: Optional[Reference] = None
        defaultValueSampledData: Optional[SampledData] = None
        defaultValueSignature: Optional[Signature] = None
        defaultValueTiming: Optional[Timing] = None
        defaultValueContactDetail: Optional[ContactDetail] = None
        defaultValueDataRequirement: Optional[DataRequirement] = None
        defaultValueExpression: Optional[Expression] = None
        defaultValueParameterDefinition: Optional[ParameterDefinition] = None
        defaultValueRelatedArtifact: Optional[RelatedArtifact] = None
        defaultValueTriggerDefinition: Optional[TriggerDefinition] = None
        defaultValueUsageContext: Optional[UsageContext] = None
        defaultValueAvailability: Optional[Availability] = None
        defaultValueExtendedContactDetail: Optional[ExtendedContactDetail] = None
        defaultValueDosage: Optional[Dosage] = None
        defaultValueMeta: Optional[Meta] = None
    meaningWhenMissing: Optional[fhir.markdown] = Field(
        description="Implicit meaning when this element is missing",
        default=None,
    )
    orderMeaning: Optional[fhir.string] = Field(
        description="What the order of the elements means",
        default=None,
    )
    fixed: Annotated[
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
        TypeChoice(),
    ] = Field(
        description="Value must be exactly this",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        fixedBase64Binary: Optional[fhir.base64Binary] = None
        fixedBoolean: Optional[fhir.boolean] = None
        fixedCanonical: Optional[fhir.canonical] = None
        fixedCode: Optional[fhir.code] = None
        fixedDate: Optional[fhir.date_] = None
        fixedDateTime: Optional[fhir.dateTime] = None
        fixedDecimal: Optional[fhir.decimal] = None
        fixedId: Optional[fhir.id_] = None
        fixedInstant: Optional[fhir.instant] = None
        fixedInteger: Optional[fhir.integer] = None
        fixedInteger64: Optional[fhir.integer64] = None
        fixedMarkdown: Optional[fhir.markdown] = None
        fixedOid: Optional[fhir.oid] = None
        fixedPositiveInt: Optional[fhir.positiveInt] = None
        fixedString: Optional[fhir.string] = None
        fixedTime: Optional[fhir.time_] = None
        fixedUnsignedInt: Optional[fhir.unsignedInt] = None
        fixedUri: Optional[fhir.uri] = None
        fixedUrl: Optional[fhir.url] = None
        fixedUuid: Optional[fhir.uuid] = None
        fixedAddress: Optional[Address] = None
        fixedAge: Optional[Age] = None
        fixedAnnotation: Optional[Annotation] = None
        fixedAttachment: Optional[Attachment] = None
        fixedCodeableConcept: Optional[CodeableConcept] = None
        fixedCodeableReference: Optional[CodeableReference] = None
        fixedCoding: Optional[Coding] = None
        fixedContactPoint: Optional[ContactPoint] = None
        fixedCount: Optional[Count] = None
        fixedDistance: Optional[Distance] = None
        fixedDuration: Optional[Duration] = None
        fixedHumanName: Optional[HumanName] = None
        fixedIdentifier: Optional[Identifier] = None
        fixedMoney: Optional[Money] = None
        fixedPeriod: Optional[Period] = None
        fixedQuantity: Optional[Quantity] = None
        fixedRange: Optional[Range] = None
        fixedRatio: Optional[Ratio] = None
        fixedRatioRange: Optional[RatioRange] = None
        fixedReference: Optional[Reference] = None
        fixedSampledData: Optional[SampledData] = None
        fixedSignature: Optional[Signature] = None
        fixedTiming: Optional[Timing] = None
        fixedContactDetail: Optional[ContactDetail] = None
        fixedDataRequirement: Optional[DataRequirement] = None
        fixedExpression: Optional[Expression] = None
        fixedParameterDefinition: Optional[ParameterDefinition] = None
        fixedRelatedArtifact: Optional[RelatedArtifact] = None
        fixedTriggerDefinition: Optional[TriggerDefinition] = None
        fixedUsageContext: Optional[UsageContext] = None
        fixedAvailability: Optional[Availability] = None
        fixedExtendedContactDetail: Optional[ExtendedContactDetail] = None
        fixedDosage: Optional[Dosage] = None
        fixedMeta: Optional[Meta] = None
    pattern: Annotated[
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
        TypeChoice(),
    ] = Field(
        description="Value must have at least these property values",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        patternBase64Binary: Optional[fhir.base64Binary] = None
        patternBoolean: Optional[fhir.boolean] = None
        patternCanonical: Optional[fhir.canonical] = None
        patternCode: Optional[fhir.code] = None
        patternDate: Optional[fhir.date_] = None
        patternDateTime: Optional[fhir.dateTime] = None
        patternDecimal: Optional[fhir.decimal] = None
        patternId: Optional[fhir.id_] = None
        patternInstant: Optional[fhir.instant] = None
        patternInteger: Optional[fhir.integer] = None
        patternInteger64: Optional[fhir.integer64] = None
        patternMarkdown: Optional[fhir.markdown] = None
        patternOid: Optional[fhir.oid] = None
        patternPositiveInt: Optional[fhir.positiveInt] = None
        patternString: Optional[fhir.string] = None
        patternTime: Optional[fhir.time_] = None
        patternUnsignedInt: Optional[fhir.unsignedInt] = None
        patternUri: Optional[fhir.uri] = None
        patternUrl: Optional[fhir.url] = None
        patternUuid: Optional[fhir.uuid] = None
        patternAddress: Optional[Address] = None
        patternAge: Optional[Age] = None
        patternAnnotation: Optional[Annotation] = None
        patternAttachment: Optional[Attachment] = None
        patternCodeableConcept: Optional[CodeableConcept] = None
        patternCodeableReference: Optional[CodeableReference] = None
        patternCoding: Optional[Coding] = None
        patternContactPoint: Optional[ContactPoint] = None
        patternCount: Optional[Count] = None
        patternDistance: Optional[Distance] = None
        patternDuration: Optional[Duration] = None
        patternHumanName: Optional[HumanName] = None
        patternIdentifier: Optional[Identifier] = None
        patternMoney: Optional[Money] = None
        patternPeriod: Optional[Period] = None
        patternQuantity: Optional[Quantity] = None
        patternRange: Optional[Range] = None
        patternRatio: Optional[Ratio] = None
        patternRatioRange: Optional[RatioRange] = None
        patternReference: Optional[Reference] = None
        patternSampledData: Optional[SampledData] = None
        patternSignature: Optional[Signature] = None
        patternTiming: Optional[Timing] = None
        patternContactDetail: Optional[ContactDetail] = None
        patternDataRequirement: Optional[DataRequirement] = None
        patternExpression: Optional[Expression] = None
        patternParameterDefinition: Optional[ParameterDefinition] = None
        patternRelatedArtifact: Optional[RelatedArtifact] = None
        patternTriggerDefinition: Optional[TriggerDefinition] = None
        patternUsageContext: Optional[UsageContext] = None
        patternAvailability: Optional[Availability] = None
        patternExtendedContactDetail: Optional[ExtendedContactDetail] = None
        patternDosage: Optional[Dosage] = None
        patternMeta: Optional[Meta] = None
    example: Optional[List[ElementDefinitionExample]] = Field(
        description="Example value (as defined for type)",
        default=None,
    )
    minValue: Annotated[
        Optional[
            Union[
                fhir.date_,
                fhir.dateTime,
                fhir.instant,
                fhir.time_,
                fhir.decimal,
                fhir.integer,
                fhir.integer64,
                fhir.positiveInt,
                fhir.unsignedInt,
                Quantity,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Minimum Allowed Value (for some types)",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        minValueDate: Optional[fhir.date_] = None
        minValueDateTime: Optional[fhir.dateTime] = None
        minValueInstant: Optional[fhir.instant] = None
        minValueTime: Optional[fhir.time_] = None
        minValueDecimal: Optional[fhir.decimal] = None
        minValueInteger: Optional[fhir.integer] = None
        minValueInteger64: Optional[fhir.integer64] = None
        minValuePositiveInt: Optional[fhir.positiveInt] = None
        minValueUnsignedInt: Optional[fhir.unsignedInt] = None
        minValueQuantity: Optional[Quantity] = None
    maxValue: Annotated[
        Optional[
            Union[
                fhir.date_,
                fhir.dateTime,
                fhir.instant,
                fhir.time_,
                fhir.decimal,
                fhir.integer,
                fhir.integer64,
                fhir.positiveInt,
                fhir.unsignedInt,
                Quantity,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Maximum Allowed Value (for some types)",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        maxValueDate: Optional[fhir.date_] = None
        maxValueDateTime: Optional[fhir.dateTime] = None
        maxValueInstant: Optional[fhir.instant] = None
        maxValueTime: Optional[fhir.time_] = None
        maxValueDecimal: Optional[fhir.decimal] = None
        maxValueInteger: Optional[fhir.integer] = None
        maxValueInteger64: Optional[fhir.integer64] = None
        maxValuePositiveInt: Optional[fhir.positiveInt] = None
        maxValueUnsignedInt: Optional[fhir.unsignedInt] = None
        maxValueQuantity: Optional[Quantity] = None
    maxLength: Optional[fhir.integer] = Field(
        description="Max length for string type data",
        default=None,
    )
    condition: Optional[List[fhir.id_]] = Field(
        description="Reference to invariant about presence",
        default=None,
    )
    constraint: Optional[List[ElementDefinitionConstraint]] = Field(
        description="Condition that must evaluate to True",
        default=None,
    )
    mustHaveValue: Optional[fhir.boolean] = Field(
        description="For primitives, that a value must be present - not replaced by an extension",
        default=None,
    )
    valueAlternatives: Optional[List[fhir.canonical]] = Field(
        description="Extensions that are allowed to replace a primitive value",
        default=None,
    )
    mustSupport: Optional[fhir.boolean] = Field(
        description="If the element must be supported (discouraged - see obligations)",
        default=None,
    )
    isModifier: Optional[fhir.boolean] = Field(
        description="If this modifies the meaning of other elements",
        default=None,
    )
    isModifierReason: Optional[fhir.string] = Field(
        description="Reason that this element is marked as a modifier",
        default=None,
    )
    isSummary: Optional[fhir.boolean] = Field(
        description="Include when _summary = True?",
        default=None,
    )
    binding: Optional[ElementDefinitionBinding] = Field(
        description="ValueSet details if this is coded",
        default=None,
    )
    mapping: Optional[List[ElementDefinitionMapping]] = Field(
        description="Map element to another set of definitions",
        default=None,
    )

    @model_validator(mode="after")
    def FHIR_eld_3_constraint_validator(self):
        return validate_element_constraint(
            self,
            elements=("max",),
            expression="empty() or ($this = '*') or (toInteger() >= 0)",
            human='Max SHALL be a number or "*"',
            key="eld-3",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_4_constraint_validator(self):
        return validate_element_constraint(
            self,
            elements=("type",),
            expression="aggregation.empty() or (code = 'Reference') or (code = 'canonical') or (code = 'CodeableReference')",
            human="Aggregation may only be specified if one of the allowed types for the element is a reference",
            key="eld-4",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_17_constraint_validator(self):
        return validate_element_constraint(
            self,
            elements=("type",),
            expression="(code='Reference' or code = 'canonical' or code = 'CodeableReference') or targetProfile.empty()",
            human="targetProfile is only allowed if the type is Reference or canonical",
            key="eld-17",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_21_constraint_validator(self):
        return validate_element_constraint(
            self,
            elements=("constraint",),
            expression="expression.exists()",
            human="Constraints should have an expression or else validators will not be able to enforce them",
            key="eld-21",
            severity="warning",
        )

    @model_validator(mode="after")
    def FHIR_eld_26_constraint_validator(self):
        return validate_element_constraint(
            self,
            elements=("constraint",),
            expression="(severity = 'error') implies suppress.empty()",
            human="Errors cannot be suppressed",
            key="eld-26",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_12_constraint_validator(self):
        return validate_element_constraint(
            self,
            elements=("binding",),
            expression="valueSet.exists() implies (valueSet.startsWith('http:') or valueSet.startsWith('https') or valueSet.startsWith('urn:') or valueSet.startsWith('#'))",
            human="ValueSet SHALL start with http:// or https:// or urn: or #",
            key="eld-12",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_23_constraint_validator(self):
        return validate_element_constraint(
            self,
            elements=("binding",),
            expression="description.exists() or valueSet.exists()",
            human="binding SHALL have either description or valueSet",
            key="eld-23",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_2_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="min.empty() or max.empty() or (max = '*') or iif(max != '*', min <= max.toInteger())",
            human="Min <= Max",
            key="eld-2",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_5_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="contentReference.empty() or (type.empty() and defaultValue.empty() and fixed.empty() and pattern.empty() and example.empty() and minValue.empty() and maxValue.empty() and maxLength.empty() and binding.empty())",
            human="if the element definition has a contentReference, it cannot have type, defaultValue, fixed, pattern, example, minValue, maxValue, maxLength, or binding",
            key="eld-5",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_6_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="fixed.empty() or (type.count()  <= 1)",
            human="Fixed value may only be specified if there is one type",
            key="eld-6",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_7_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="pattern.empty() or (type.count() <= 1)",
            human="Pattern may only be specified if there is one type",
            key="eld-7",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_8_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="pattern.empty() or fixed.empty()",
            human="Pattern and fixed are mutually exclusive",
            key="eld-8",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_11_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="binding.empty() or type.code.empty() or type.select(code.contains(':')).exists() or type.select((code = 'code') or (code = 'Coding') or (code='CodeableConcept') or (code = 'Quantity') or (code = 'string') or (code = 'uri') or (code = 'Duration')).exists()",
            human="Binding can only be present for coded elements, string, and uri if using FHIR-defined types",
            key="eld-11",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_13_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="type.select(code).isDistinct()",
            human="Types must be unique by code",
            key="eld-13",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_14_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="constraint.select(key).isDistinct()",
            human="Constraints must be unique by key",
            key="eld-14",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_15_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="defaultValue.empty() or meaningWhenMissing.empty()",
            human="default value and meaningWhenMissing are mutually exclusive",
            key="eld-15",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_16_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="sliceName.empty() or sliceName.matches('^[a-zA-Z0-9\\/\\-_\\[\\]\\@]+$')",
            human='sliceName must be composed of proper tokens separated by "/"',
            key="eld-16",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_18_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="(isModifier.exists() and isModifier) implies isModifierReason.exists()",
            human="Must have a modifier reason if isModifier = True",
            key="eld-18",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_19_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="""path.matches('^[^\\s\\.,:;\\\'"\\/|?!@#$%&*()\\[\\]{}]{1,64}(\\.[^\\s\\.,:;\\\'"\\/|?!@#$%&*()\\[\\]{}]{1,64}(\\[x\\])?(\\:[^\\s\\.]+)?)*$')""",
            human="Element path SHALL be expressed as a set of '.'-separated components with each component restricted to a maximum of 64 characters and with some limits on the allowed choice of characters",
            key="eld-19",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_20_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="""path.matches('^[A-Za-z][A-Za-z0-9]{0,63}(\\.[a-z][A-Za-z0-9]{0,63}(\\[x])?)*$')""",
            human="The first component of the path should be UpperCamelCase.  Additional components (following a '.') should be lowerCamelCase.  If this syntax is not adhered to, code generation tools may be broken. Logical models may be less concerned about this implication.",
            key="eld-20",
            severity="warning",
        )

    @model_validator(mode="after")
    def FHIR_eld_22_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="sliceIsConstraining.exists() implies sliceName.exists()",
            human="sliceIsConstraining can only appear if slicename is present",
            key="eld-22",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_eld_24_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="fixed.exists().not()",
            human="pattern[x] should be used rather than fixed[x]",
            key="eld-24",
            severity="warning",
        )

    @model_validator(mode="after")
    def FHIR_eld_25_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="orderMeaning.empty() implies slicing.where(rules='openAtEnd' or ordered).exists().not()",
            human="Order has no meaning (and cannot be asserted to have meaning), so enforcing rules on order is improper",
            key="eld-25",
            severity="warning",
        )

    @model_validator(mode="after")
    def FHIR_eld_27_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="mapping.select(identity).isDistinct()",
            human="Mappings SHOULD be unique by key",
            key="eld-27",
            severity="warning",
        )

    @model_validator(mode="after")
    def FHIR_eld_28_constraint_validator(self):
        return validate_model_constraint(
            self,
            expression="mustHaveValue.value implies valueAlternatives.empty()",
            human="Can't have valueAlternatives if mustHaveValue is True",
            key="eld-28",
            severity="error",
        )
