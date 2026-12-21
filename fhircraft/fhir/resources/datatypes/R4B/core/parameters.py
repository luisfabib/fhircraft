from pydantic import Field, model_validator

NoneType = type(None)

from typing import List as ListType, Optional, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

import fhircraft.fhir.resources.validators as fhir_validators
import fhircraft.fhir.resources.datatypes.R4B.primitive as fhir
from fhircraft.fhir.resources.datatypes.R4B.complex import (
    Address,
    Age,
    Annotation,
    Attachment,
    BackboneElement,
    CodeableConcept,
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
    Meta,
    Money,
    ParameterDefinition,
    Period,
    Quantity,
    Range,
    Ratio,
    Reference,
    RelatedArtifact,
    SampledData,
    Signature,
    Timing,
    TriggerDefinition,
    UsageContext,
)
from .resource import Resource
from .domain_resource import DomainResource


class ParametersParameter(BackboneElement):
    """
    A parameter passed to or received from the operation.
    """

    name: fhir.string = Field(
        description="Name from the definition",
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
                Address,
                Age,
                Annotation,
                Attachment,
                CodeableConcept,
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
                Reference,
                SampledData,
                Signature,
                Timing,
                ContactDetail,
                Contributor,
                DataRequirement,
                Expression,
                ParameterDefinition,
                RelatedArtifact,
                TriggerDefinition,
                UsageContext,
                Dosage,
                Meta,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="If parameter is a data type",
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
        valueAddress: Optional[Address] = None
        valueAge: Optional[Age] = None
        valueAnnotation: Optional[Annotation] = None
        valueAttachment: Optional[Attachment] = None
        valueCodeableConcept: Optional[CodeableConcept] = None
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
        valueReference: Optional[Reference] = None
        valueSampledData: Optional[SampledData] = None
        valueSignature: Optional[Signature] = None
        valueTiming: Optional[Timing] = None
        valueContactDetail: Optional[ContactDetail] = None
        valueContributor: Optional[Contributor] = None
        valueDataRequirement: Optional[DataRequirement] = None
        valueExpression: Optional[Expression] = None
        valueParameterDefinition: Optional[ParameterDefinition] = None
        valueRelatedArtifact: Optional[RelatedArtifact] = None
        valueTriggerDefinition: Optional[TriggerDefinition] = None
        valueUsageContext: Optional[UsageContext] = None
        valueDosage: Optional[Dosage] = None
        valueMeta: Optional[Meta] = None
    resource: Optional[Resource] = Field(
        description="If parameter is a whole resource",
        default=None,
    )
    part: Optional[ListType["ParametersParameter"]] = Field(
        description="Named part of a multi-part parameter",
        default=None,
    )


class Parameters(Resource):
    """
    This resource is a non-persisted resource used to pass information into and back from an [operation](https://hl7.org/fhir/R4B/operations.html). It has no other use, and there is no RESTful endpoint associated with it.
    """

    _abstract = False
    _type = "Parameters"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/Parameters"

    parameter: Optional[ListType[ParametersParameter]] = Field(
        description="Operation Parameter",
        default=None,
    )

    @model_validator(mode="after")
    def FHIR_inv_1_constraint_validator(self):
        return fhir_validators.validate_element_constraint(
            self,
            elements=("parameter",),
            expression="(part.exists() and value.empty() and resource.empty()) or (part.empty() and (value.exists() xor resource.exists()))",
            human="A parameter must have one and only one of (value, resource, part)",
            key="inv-1",
            severity="error",
        )
