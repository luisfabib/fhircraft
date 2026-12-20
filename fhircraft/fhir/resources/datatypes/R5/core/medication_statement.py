from pydantic import Field
from typing import Optional, List as ListType, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

NoneType = type(None)



import fhircraft.fhir.resources.datatypes.R5.primitive as fhir
from fhircraft.fhir.resources.datatypes.R5.complex import (
    Element,
    Meta,
    Narrative,
    Extension,
    Identifier,
    Reference,
    CodeableConcept,
    CodeableReference,
    Period,
    Timing,
    Annotation,
    Dosage,
    BackboneElement,
)
from .resource import Resource
from .domain_resource import DomainResource


class MedicationStatementAdherence(BackboneElement):
    """
    Indicates whether the medication is or is not being consumed or administered.
    """

    code: CodeableConcept = Field(
        description="Type of adherence",
    )
    reason: Optional[CodeableConcept] = Field(
        description="Details of the reason for the current use of the medication",
        default=None,
    )


class MedicationStatement(DomainResource):
    """
        A record of a medication that is being consumed by a patient.   A MedicationStatement may indicate that the patient may be taking the medication now or has taken the medication in the past or will be taking the medication in the future.  The source of this information can be the patient, significant other (such as a family member or spouse), or a clinician.  A common scenario where this information is captured is during the history taking process during a patient visit or stay.   The medication information may come from sources such as the patient's memory, from a prescription bottle,  or from a list of medications the patient, clinician or other party maintains.

    The primary difference between a medicationstatement and a medicationadministration is that the medication administration has complete administration information and is based on actual administration information from the person who administered the medication.  A medicationstatement is often, if not always, less specific.  There is no required date/time when the medication was administered, in fact we only know that a source has reported the patient is taking this medication, where details such as time, quantity, or rate or even medication product may be incomplete or missing or less precise.  As stated earlier, the Medication Statement information may come from the patient's memory, from a prescription bottle or from a list of medications the patient, clinician or other party maintains.  Medication administration is more formal and is not missing detailed information.
    """

    _abstract = False
    _type = "MedicationStatement"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/MedicationStatement"

    identifier: Optional[ListType[Identifier]] = Field(
        description="External identifier",
        default=None,
    )
    partOf: Optional[ListType[Reference]] = Field(
        description="Part of referenced event",
        default=None,
    )
    status: fhir.code = Field(
        description="recorded | entered-in-error | draft",
    )
    category: Optional[ListType[CodeableConcept]] = Field(
        description="Type of medication statement",
        default=None,
    )
    medication: CodeableReference = Field(
        description="What medication was taken",
    )
    subject: Reference = Field(
        description="Who is/was taking  the medication",
    )
    encounter: Optional[Reference] = Field(
        description="Encounter associated with MedicationStatement",
        default=None,
    )
    effective: Annotated[
        Optional[
            Union[
                fhir.dateTime,
                Period,
                Timing,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="The date/time or interval when the medication is/was/will be taken",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        effectiveDateTime: Optional[fhir.dateTime] = None
        effectivePeriod: Optional[Period] = None
        effectiveTiming: Optional[Timing] = None
    dateAsserted: Optional[fhir.dateTime] = Field(
        description="When the usage was asserted?",
        default=None,
    )
    informationSource: Optional[ListType[Reference]] = Field(
        description="Person or organization that provided the information about the taking of this medication",
        default=None,
    )
    derivedFrom: Optional[ListType[Reference]] = Field(
        description="Link to information used to derive the MedicationStatement",
        default=None,
    )
    reason: Optional[ListType[CodeableReference]] = Field(
        description="Reason for why the medication is being/was taken",
        default=None,
    )
    note: Optional[ListType[Annotation]] = Field(
        description="Further information about the usage",
        default=None,
    )
    relatedClinicalInformation: Optional[ListType[Reference]] = Field(
        description="Link to information relevant to the usage of a medication",
        default=None,
    )
    renderedDosageInstruction: Optional[fhir.markdown] = Field(
        description="Full representation of the dosage instructions",
        default=None,
    )
    dosage: Optional[ListType[Dosage]] = Field(
        description="Details of how medication is/was taken or should be taken",
        default=None,
    )
    adherence: Optional[MedicationStatementAdherence] = Field(
        description="Indicates whether the medication is or is not being consumed or administered",
        default=None,
    )

