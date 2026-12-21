from typing import List, Optional, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

from pydantic import Field, model_validator

import fhircraft.fhir.resources.validators as fhir_validators
import fhircraft.fhir.resources.datatypes.R5.primitive as fhir
from fhircraft.fhir.resources.datatypes.R5.complex import (
    BackboneType,
    Element,
    SimpleQuantity,
    Ratio,
    CodeableConcept,
    Range,
    Timing,
)

class DosageDoseAndRate(BackboneType):
    """
    Amount of medication administered
    """

    _type = "BackboneType"

    type: Optional[CodeableConcept] = Field(
        description="The kind of dose or rate specified",
        default=None,
    )
    dose: Annotated[
        Optional[
            Union[
                Range,
                SimpleQuantity,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Amount of medication per dose",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        doseRange: Optional[Range] = None
        doseQuantity: Optional[SimpleQuantity] = None
    rate: Annotated[
        Optional[
            Union[
                Ratio,
                Range,
                SimpleQuantity,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Amount of medication per unit of time",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        rateRatio: Optional[Ratio] = None
        rateRange: Optional[Range] = None
        rateQuantity: Optional[SimpleQuantity] = None

class Dosage(BackboneType):
    """
    How the medication is/was taken or should be taken
    """

    _type = "Dosage"

    sequence: Optional[fhir.integer] = Field(
        description="The order of the dosage instructions",
        default=None,
    )
    text: Optional[fhir.string] = Field(
        description="Free text dosage instructions e.g. SIG",
        default=None,
    )
    additionalInstruction: Optional[List[CodeableConcept]] = Field(
        description='Supplemental instruction or warnings to the patient - e.g. "with meals", "may cause drowsiness"',
        default=None,
    )
    patientInstruction: Optional[fhir.string] = Field(
        description="Patient or consumer oriented instructions",
        default=None,
    )
    timing: Optional["Timing"] = Field(
        description="When medication should be administered",
        default=None,
    )
    asNeeded: Optional[fhir.boolean] = Field(
        description='Take "as needed"',
        default=None,
    )
    asNeededFor: Optional[List[CodeableConcept]] = Field(
        description='Take "as needed" (for x)',
        default=None,
    )
    site: Optional[CodeableConcept] = Field(
        description="Body site to administer to",
        default=None,
    )
    route: Optional[CodeableConcept] = Field(
        description="How drug should enter body",
        default=None,
    )
    method: Optional[CodeableConcept] = Field(
        description="Technique for administering medication",
        default=None,
    )
    doseAndRate: Optional[List[DosageDoseAndRate]] = Field(
        description="Amount of medication administered, to be administered or typical amount to be administered",
        default=None,
    )
    maxDosePerPeriod: Optional[List["Ratio"]] = Field(
        description="Upper limit on medication per unit of time",
        default=None,
    )
    maxDosePerAdministration: Optional[SimpleQuantity] = Field(
        description="Upper limit on medication per administration",
        default=None,
    )
    maxDosePerLifetime: Optional[SimpleQuantity] = Field(
        description="Upper limit on medication per lifetime of the patient",
        default=None,
    )

    @model_validator(mode="after")
    def FHIR_dos_1_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="asNeededFor.empty() or asNeeded.empty() or asNeeded",
            human="AsNeededFor can only be set if AsNeeded is empty or true",
            key="dos-1",
            severity="error",
        )
