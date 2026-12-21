from typing import Optional, TYPE_CHECKING, Annotated, Union
from fhircraft.fhir.resources.base import TypeChoice

from pydantic import Field, model_validator

import fhircraft.fhir.resources.validators as fhir_validators
import fhircraft.fhir.resources.datatypes.R5.primitive as fhir
from fhircraft.fhir.resources.datatypes.R5.complex import DataType

if TYPE_CHECKING:
    from fhircraft.fhir.resources.datatypes.R5.complex import (
        DataType,
        Address,
        Element,
        Age,
        Annotation,
        Attachment,
        CodeableConcept,
        CodeableReference,
        Coding,
        ContactDetail,
        ContactPoint,
        DataRequirement,
        Dosage,
        Expression,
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
        ParameterDefinition,
        RelatedArtifact,
        TriggerDefinition,
        UsageContext,
        Availability,
        ExtendedContactDetail,
        Meta,
    )


class Extension(DataType):
    """
    Optional Extensions Element
    """

    _type = "Extension"

    url: str = Field(
        description="identifies the meaning of the extension",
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
                "Address",
                "Age",
                "Annotation",
                "Attachment",
                "CodeableConcept",
                "CodeableReference",
                "Coding",
                "ContactPoint",
                "Count",
                "Distance",
                "Duration",
                "HumanName",
                "Identifier",
                "Money",
                "Period",
                "Quantity",
                "Range",
                "Ratio",
                "RatioRange",
                "Reference",
                "SampledData",
                "Signature",
                "Timing",
                "ContactDetail",
                "DataRequirement",
                "Expression",
                "ParameterDefinition",
                "RelatedArtifact",
                "TriggerDefinition",
                "UsageContext",
                "Availability",
                "ExtendedContactDetail",
                "Dosage",
                "Meta",
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Value of extension",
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
        valueAddress: Optional["Address"] = None
        valueAge: Optional["Age"] = None
        valueAnnotation: Optional["Annotation"] = None
        valueAttachment: Optional["Attachment"] = None
        valueCodeableConcept: Optional["CodeableConcept"] = None
        valueCodeableReference: Optional["CodeableReference"] = None
        valueCoding: Optional["Coding"] = None
        valueContactPoint: Optional["ContactPoint"] = None
        valueCount: Optional["Count"] = None
        valueDistance: Optional["Distance"] = None
        valueDuration: Optional["Duration"] = None
        valueHumanName: Optional["HumanName"] = None
        valueIdentifier: Optional["Identifier"] = None
        valueMoney: Optional["Money"] = None
        valuePeriod: Optional["Period"] = None
        valueQuantity: Optional["Quantity"] = None
        valueRange: Optional["Range"] = None
        valueRatio: Optional["Ratio"] = None
        valueRatioRange: Optional["RatioRange"] = None
        valueReference: Optional["Reference"] = None
        valueSampledData: Optional["SampledData"] = None
        valueSignature: Optional["Signature"] = None
        valueTiming: Optional["Timing"] = None
        valueContactDetail: Optional["ContactDetail"] = None
        valueDataRequirement: Optional["DataRequirement"] = None
        valueExpression: Optional["Expression"] = None
        valueParameterDefinition: Optional["ParameterDefinition"] = None
        valueRelatedArtifact: Optional["RelatedArtifact"] = None
        valueTriggerDefinition: Optional["TriggerDefinition"] = None
        valueUsageContext: Optional["UsageContext"] = None
        valueAvailability: Optional["Availability"] = None
        valueExtendedContactDetail: Optional["ExtendedContactDetail"] = None
        valueDosage: Optional["Dosage"] = None
        valueMeta: Optional["Meta"] = None

    @model_validator(mode="after")
    def FHIR_ext_1_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="extension.exists() != value.exists()",
            human="Must have either extensions or value[x], not both",
            key="ext-1",
            severity="error",
        )

