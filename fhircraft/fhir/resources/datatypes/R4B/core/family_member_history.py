import fhircraft.fhir.resources.validators as fhir_validators
from pydantic import Field, model_validator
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
    CodeableConcept,
    Reference,
    Period,
    Age,
    Range,
    Annotation,
    BackboneElement,
)
from .resource import Resource
from .domain_resource import DomainResource


class FamilyMemberHistoryCondition(BackboneElement):
    """
    The significant Conditions (or condition) that the family member had. This is a repeating section to allow a system to represent more than one condition per resource, though there is nothing stopping multiple resources - one per condition.
    """

    code: CodeableConcept = Field(
        description="Condition suffered by relation",
    )
    outcome: Optional[CodeableConcept] = Field(
        description="deceased | permanent disability | etc.",
        default=None,
    )
    contributedToDeath: Optional[fhir.boolean] = Field(
        description="Whether the condition contributed to the cause of death",
        default=None,
    )
    onset: Annotated[
        Optional[
            Union[
                Age,
                Range,
                Period,
                fhir.string,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="When condition first manifested",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        onsetAge: Optional[Age] = None
        onsetRange: Optional[Range] = None
        onsetPeriod: Optional[Period] = None
        onsetString: Optional[fhir.string] = None
    note: Optional[ListType[Annotation]] = Field(
        description="Extra information about condition",
        default=None,
    )


class FamilyMemberHistory(DomainResource):
    """
    Significant health conditions for a person related to the patient relevant in the context of care for the patient.
    """

    _abstract = False
    _type = "FamilyMemberHistory"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/FamilyMemberHistory"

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
        description="External id_(s) for this record",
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
    status: fhir.code = Field(
        description="partial | completed | entered-in-error | health-unknown",
    )
    dataAbsentReason: Optional[CodeableConcept] = Field(
        description="subject-unknown | withheld | unable-to-obtain | deferred",
        default=None,
    )
    patient: Reference = Field(
        description="Patient history is about",
    )
    date: Optional[fhir.dateTime] = Field(
        description="When history was recorded or last updated",
        default=None,
    )
    name: Optional[fhir.string] = Field(
        description="The family member described",
        default=None,
    )
    relationship: CodeableConcept = Field(
        description="Relationship to the subject",
    )
    sex: Optional[CodeableConcept] = Field(
        description="male | female | other | unknown",
        default=None,
    )
    born: Annotated[
        Optional[
            Union[
                Period,
                fhir.date_,
                fhir.string,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="(approximate) date of birth",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        bornPeriod: Optional[Period] = None
        bornDate: Optional[fhir.date_] = None
        bornString: Optional[fhir.string] = None
    age: Annotated[
        Optional[
            Union[
                Age,
                Range,
                fhir.string,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="(approximate) age",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        ageAge: Optional[Age] = None
        ageRange: Optional[Range] = None
        ageString: Optional[fhir.string] = None
    estimatedAge: Optional[fhir.boolean] = Field(
        description="Age is estimated?",
        default=None,
    )
    deceased: Annotated[
        Optional[
            Union[
                fhir.boolean,
                Age,
                Range,
                fhir.date_,
                fhir.string,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Dead? How old/when?",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        deceasedBoolean: Optional[fhir.boolean] = None
        deceasedAge: Optional[Age] = None
        deceasedRange: Optional[Range] = None
        deceasedDate: Optional[fhir.date_] = None
        deceasedString: Optional[fhir.string] = None
    reasonCode: Optional[ListType[CodeableConcept]] = Field(
        description="Why was family member history performed?",
        default=None,
    )
    reasonReference: Optional[ListType[Reference]] = Field(
        description="Why was family member history performed?",
        default=None,
    )
    note: Optional[ListType[Annotation]] = Field(
        description="General note about related person",
        default=None,
    )
    condition: Optional[ListType[FamilyMemberHistoryCondition]] = Field(
        description="Condition that the related person had",
        default=None,
    )

    @model_validator(mode="after")
    def FHIR_fhs_1_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="age.empty() or born.empty()",
            human="Can have age[x] or born[x], but not both",
            key="fhs-1",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_fhs_2_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="age.exists() or estimatedAge.empty()",
            human="Can only have estimatedAge if age[x] is present",
            key="fhs-2",
            severity="error",
        )
