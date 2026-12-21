from typing import List, Optional, TYPE_CHECKING, Annotated, Union
from fhircraft.fhir.resources.base import TypeChoice

from pydantic import Field, model_validator

import fhircraft.fhir.resources.validators as fhir_validators
import fhircraft.fhir.resources.datatypes.R4B.primitive as fhir
from fhircraft.fhir.resources.datatypes.R4B.complex import Element

if TYPE_CHECKING:
    from fhircraft.fhir.resources.datatypes.R4B.complex import (
        Address,
        Age,
        Annotation,
        Attachment,
        CodeableConcept,
        CodeableReference,
        Coding,
        ContactDetail,
        ContactPoint,
        Contributor,
        Count,
        DataRequirement,
        Distance,
        Dosage,
        Duration,
        Element,
        Expression,
        HumanName,
        Identifier,
        Money,
        ParameterDefinition,
        Period,
        Quantity,
        Range,
        Ratio,
        RatioRange,
        Reference,
        RelatedArtifact,
        SampledData,
        Signature,
        Timing,
        TriggerDefinition,
        UsageContext,
    )


class Extension(Element):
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
                "Contributor",
                "DataRequirement",
                "Expression",
                "ParameterDefinition",
                "RelatedArtifact",
                "TriggerDefinition",
                "UsageContext",
                "Dosage",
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
        valueContributor: Optional["Contributor"] = None
        valueDataRequirement: Optional["DataRequirement"] = None
        valueExpression: Optional["Expression"] = None
        valueParameterDefinition: Optional["ParameterDefinition"] = None
        valueRelatedArtifact: Optional["RelatedArtifact"] = None
        valueTriggerDefinition: Optional["TriggerDefinition"] = None
        valueUsageContext: Optional["UsageContext"] = None
        valueDosage: Optional["Dosage"] = None

    @model_validator(mode="after")
    def FHIR_ext_1_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="extension.exists() != value.exists()",
            human="Must have either extensions or value[x], not both",
            key="ext-1",
            severity="error",
        )
