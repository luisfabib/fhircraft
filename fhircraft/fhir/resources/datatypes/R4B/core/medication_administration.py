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
    Reference,
    CodeableConcept,
    Period,
    BackboneElement,
    Annotation,
    Quantity,
    Ratio,
)
from .resource import Resource
from .domain_resource import DomainResource

class MedicationAdministrationPerformer(BackboneElement):
    """
    Indicates who or what performed the medication administration and how they were involved.
    """

    function: Optional[CodeableConcept] = Field(
        description="Type of performance",
        default=None,
    )
    actor: Reference = Field(
        description="Who performed the medication administration",
    )

class MedicationAdministrationDosage(BackboneElement):
    """
    Describes the medication dosage information details e.g. dose, rate, site, route, etc.
    """

    text: Optional[fhir.string] = Field(
        description="Free text dosage instructions e.g. SIG",
        default=None,
    )
    site: Optional[CodeableConcept] = Field(
        description="Body site administered to",
        default=None,
    )
    route: Optional[CodeableConcept] = Field(
        description="Path of substance into body",
        default=None,
    )
    method: Optional[CodeableConcept] = Field(
        description="How drug was administered",
        default=None,
    )
    dose: Optional[Quantity] = Field(
        description="Amount of medication per dose",
        default=None,
    )
    rate: Annotated[
        Optional[
            Union[
                Ratio,
                Quantity,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Dose quantity per unit of time",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        rateRatio: Optional[Ratio] = None
        rateQuantity: Optional[Quantity] = None

class MedicationAdministration(DomainResource):
    """
    Describes the event of a patient consuming or otherwise being administered a medication.  This may be as simple as swallowing a tablet or it may be a long running infusion.  Related resources tie this event to the authorizing prescription, and the specific encounter between patient and health care practitioner.
    """

    _abstract = False
    _type = "MedicationAdministration"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/MedicationAdministration"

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
        description="External identifier",
        default=None,
    )
    instantiates: Optional[ListType[fhir.uri]] = Field(
        description="Instantiates protocol or definition",
        default=None,
    )
    partOf: Optional[ListType[Reference]] = Field(
        description="Part of referenced event",
        default=None,
    )
    status: fhir.code = Field(
        description="in-progress | not-done | on-hold | completed | entered-in-error | stopped | unknown",
    )
    statusReason: Optional[ListType[CodeableConcept]] = Field(
        description="Reason administration not performed",
        default=None,
    )
    category: Optional[CodeableConcept] = Field(
        description="Type of medication usage",
        default=None,
    )
    medication: Annotated[
        Optional[
            Union[
                CodeableConcept,
                Reference,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="What was administered",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        medicationCodeableConcept: Optional[CodeableConcept] = None
        medicationReference: Optional[Reference] = None
    subject: Reference = Field(
        description="Who received medication",
    )
    context: Optional[Reference] = Field(
        description="Encounter or Episode of Care administered as part of",
        default=None,
    )
    supportingInformation: Optional[ListType[Reference]] = Field(
        description="Additional information to support administration",
        default=None,
    )
    effective: Annotated[
        Optional[
            Union[
                fhir.dateTime,
                Period,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="Start and end time of administration",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        effectiveDateTime: Optional[fhir.dateTime] = None
        effectivePeriod: Optional[Period] = None
    performer: Optional[ListType[MedicationAdministrationPerformer]] = Field(
        description="Who performed the medication administration and what they did",
        default=None,
    )
    reasonCode: Optional[ListType[CodeableConcept]] = Field(
        description="Reason administration performed",
        default=None,
    )
    reasonReference: Optional[ListType[Reference]] = Field(
        description="Condition or observation that supports why the medication was administered",
        default=None,
    )
    request: Optional[Reference] = Field(
        description="Request administration performed against",
        default=None,
    )
    device: Optional[ListType[Reference]] = Field(
        description="Device used to administer",
        default=None,
    )
    note: Optional[ListType[Annotation]] = Field(
        description="Information about the administration",
        default=None,
    )
    dosage: Optional[MedicationAdministrationDosage] = Field(
        description="Details of how medication was taken",
        default=None,
    )
    eventHistory: Optional[ListType[Reference]] = Field(
        description="A list of events of interest in the lifecycle",
        default=None,
    )

    @model_validator(mode="after")
    def FHIR_mad_1_constraint_validator(self):
        return fhir_validators.validate_element_constraint(
            self,
            elements=("dosage",),
            expression="dose.exists() or rate.exists()",
            human="SHALL have at least one of dosage.dose or dosage.rate[x]",
            key="mad-1",
            severity="error",
        )

