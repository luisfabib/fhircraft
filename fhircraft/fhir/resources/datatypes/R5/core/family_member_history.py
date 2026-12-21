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
    CodeableConcept,
    Reference,
    BackboneElement,
    Period,
    Age,
    Range,
    CodeableReference,
    Annotation,
)
from .resource import Resource
from .domain_resource import DomainResource


class FamilyMemberHistoryParticipant(BackboneElement):
    """
    Indicates who or what participated in the activities related to the family member history and how they were involved.
    """

    function: Optional[CodeableConcept] = Field(
        description="Type of involvement",
        default=None,
    )
    actor: Reference = Field(
        description="Who or what participated in the activities related to the family member history",
    )


class FamilyMemberHistoryCondition(BackboneElement):
    """
    The significant Conditions (or condition) that the family member had. This is a repeating section to allow a system to represent more than one condition per resource, though there is nothing stopping multiple resources - one per condition.
    """

    code: CodeableConcept = Field(
        description="Condition suffered by relation",
    )
    outcome: Optional[CodeableConcept] = Field(
        description="deceased | permanent disability | etc",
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


class FamilyMemberHistoryProcedure(BackboneElement):
    """
    The significant Procedures (or procedure) that the family member had. This is a repeating section to allow a system to represent more than one procedure per resource, though there is nothing stopping multiple resources - one per procedure.
    """

    code: CodeableConcept = Field(
        description="Procedures performed on the related person",
    )
    outcome: Optional[CodeableConcept] = Field(
        description="What happened following the procedure",
        default=None,
    )
    contributedToDeath: Optional[fhir.boolean] = Field(
        description="Whether the procedure contributed to the cause of death",
        default=None,
    )
    performed: Annotated[
        Optional[
            Union[
                Age,
                Range,
                Period,
                fhir.string,
                fhir.dateTime,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="When the procedure was performed",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        performedAge: Optional[Age] = None
        performedRange: Optional[Range] = None
        performedPeriod: Optional[Period] = None
        performedString: Optional[fhir.string] = None
        performedDateTime: Optional[fhir.dateTime] = None
    note: Optional[ListType[Annotation]] = Field(
        description="Extra information about the procedure",
        default=None,
    )


class FamilyMemberHistory(DomainResource):
    """
    Significant health conditions for a person related to the patient relevant in the context of care for the patient.
    """

    _abstract = False
    _type = "FamilyMemberHistory"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/FamilyMemberHistory"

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
    participant: Optional[ListType[FamilyMemberHistoryParticipant]] = Field(
        description="Who or what participated in the activities related to the family member history and how they were involved",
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
    reason: Optional[ListType[CodeableReference]] = Field(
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
    procedure: Optional[ListType[FamilyMemberHistoryProcedure]] = Field(
        description="Procedures that the related person had",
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

    @model_validator(mode="after")
    def FHIR_fhs_3_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="age.empty() or deceased.empty()",
            human="Can have age[x] or deceased[x], but not both",
            key="fhs-3",
            severity="error",
        )
