from pydantic import Field
from typing import Optional, List as ListType, Literal, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

NoneType = type(None)


import fhircraft.fhir.resources.datatypes.R4B.primitive as fhir
from fhircraft.fhir.resources.datatypes.R4B.complex import (
    Element,
    Meta,
    Narrative,
    Extension,
    Identifier,
    Reference,
    CodeableConcept,
)
from .resource import Resource
from .domain_resource import DomainResource


class ImmunizationEvaluation(DomainResource):
    """
    Describes a comparison of an immunization event against published recommendations to determine if the administration is "valid" in relation to those  recommendations.
    """

    _abstract = False
    _type = "ImmunizationEvaluation"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/ImmunizationEvaluation"

    contained: Optional[ListType[Resource]] = Field(
        description="Contained, inline Resources",
        default=None,
    )
    extension: Optional[ListType[Extension]] = Field(
        description="Additional content defined by implementations",
        default=None,
    )
    modifierExtension: Optional[ListType[Extension]] = Field(
        description="Extensions that cannot be ignored",
        default=None,
    )
    identifier: Optional[ListType[Identifier]] = Field(
        description="Business identifier",
        default=None,
    )
    status: fhir.code = Field(
        description="completed | entered-in-error",
    )
    patient: Reference = Field(
        description="Who this evaluation is for",
    )
    date: Optional[fhir.dateTime] = Field(
        description="Date evaluation was performed",
        default=None,
    )
    authority: Optional[Reference] = Field(
        description="Who is responsible for publishing the recommendations",
        default=None,
    )
    targetDisease: CodeableConcept = Field(
        description="Evaluation target disease",
    )
    immunizationEvent: Reference = Field(
        description="Immunization being evaluated",
    )
    doseStatus: CodeableConcept = Field(
        description="Status of the dose relative to published recommendations",
    )
    doseStatusReason: Optional[ListType[CodeableConcept]] = Field(
        description="Reason for the dose status",
        default=None,
    )
    description: Optional[fhir.string] = Field(
        description="Evaluation notes",
        default=None,
    )
    series: Optional[fhir.string] = Field(
        description="Name of vaccine series",
        default=None,
    )
    doseNumber: Annotated[
        Optional[
            Union[
                fhir.positiveInt,
                fhir.string,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Dose number within series",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        doseNumberPositiveInt: Optional[fhir.positiveInt] = None
        doseNumberString: Optional[fhir.string] = None
    seriesDoses: Annotated[
        Optional[
            Union[
                fhir.positiveInt,
                fhir.string,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Recommended number of doses for immunity",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        seriesDosesPositiveInt: Optional[fhir.positiveInt] = None
        seriesDosesString: Optional[fhir.string] = None

