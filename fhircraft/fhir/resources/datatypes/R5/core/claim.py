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
    CodeableConcept,
    Reference,
    Period,
    BackboneElement,
    Quantity,
    Attachment,
    Address,
    Money,
    CodeableReference,
)
from .resource import Resource
from .domain_resource import DomainResource


class ClaimRelated(BackboneElement):
    """
    Other claims which are related to this claim such as prior submissions or claims for related services or for the same event.
    """

    claim: Optional[Reference] = Field(
        description="Reference to the related claim",
        default=None,
    )
    relationship: Optional[CodeableConcept] = Field(
        description="How the reference claim is related",
        default=None,
    )
    reference: Optional[Identifier] = Field(
        description="File or case reference",
        default=None,
    )


class ClaimPayee(BackboneElement):
    """
    The party to be reimbursed for cost of the products and services according to the terms of the policy.
    """

    type: CodeableConcept = Field(
        description="Category of recipient",
    )
    party: Optional[Reference] = Field(
        description="Recipient reference",
        default=None,
    )


class ClaimEvent(BackboneElement):
    """
    Information code for an event with a corresponding date or period.
    """

    type: CodeableConcept = Field(
        description="Specific event",
    )
    when: Annotated[
        Optional[
            Union[
                fhir.dateTime,
                Period,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="Occurance date or period",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        whenDateTime: Optional[fhir.dateTime] = None
        whenPeriod: Optional[Period] = None


class ClaimCareTeam(BackboneElement):
    """
    The members of the team who provided the products and services.
    """

    sequence: fhir.positiveInt = Field(
        description="Order of care team",
    )
    provider: Reference = Field(
        description="Practitioner or organization",
    )
    responsible: Optional[fhir.boolean] = Field(
        description="Indicator of the lead practitioner",
        default=None,
    )
    role: Optional[CodeableConcept] = Field(
        description="Function within the team",
        default=None,
    )
    specialty: Optional[CodeableConcept] = Field(
        description="Practitioner or provider specialization",
        default=None,
    )


class ClaimSupportingInfo(BackboneElement):
    """
    Additional information codes regarding exceptions, special considerations, the condition, situation, prior or concurrent issues.
    """

    sequence: fhir.positiveInt = Field(
        description="Information instance identifier",
    )
    category: CodeableConcept = Field(
        description="Classification of the supplied information",
    )
    code: Optional[CodeableConcept] = Field(
        description="Type of information",
        default=None,
    )
    timing: Annotated[
        Optional[
            Union[
                fhir.date_,
                Period,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="When it occurred",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        timingDate: Optional[fhir.date_] = None
        timingPeriod: Optional[Period] = None
    value: Annotated[
        Optional[
            Union[
                fhir.boolean,
                fhir.string,
                Quantity,
                Attachment,
                Reference,
                Identifier,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Data to be provided",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        valueBoolean: Optional[fhir.boolean] = None
        valueString: Optional[fhir.string] = None
        valueQuantity: Optional[Quantity] = None
        valueAttachment: Optional[Attachment] = None
        valueReference: Optional[Reference] = None
        valueIdentifier: Optional[Identifier] = None
    reason: Optional[CodeableConcept] = Field(
        description="Explanation for the information",
        default=None,
    )


class ClaimDiagnosis(BackboneElement):
    """
    Information about diagnoses relevant to the claim items.
    """

    sequence: fhir.positiveInt = Field(
        description="Diagnosis instance identifier",
    )
    diagnosis: Annotated[
        Optional[
            Union[
                CodeableConcept,
                Reference,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="Nature of illness or problem",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        diagnosisCodeableConcept: Optional[CodeableConcept] = None
        diagnosisReference: Optional[Reference] = None
    type: Optional[ListType[CodeableConcept]] = Field(
        description="Timing or nature of the diagnosis",
        default=None,
    )
    onAdmission: Optional[CodeableConcept] = Field(
        description="Present on admission",
        default=None,
    )


class ClaimProcedure(BackboneElement):
    """
    Procedures performed on the patient relevant to the billing items with the claim.
    """

    sequence: fhir.positiveInt = Field(
        description="Procedure instance identifier",
    )
    type: Optional[ListType[CodeableConcept]] = Field(
        description="Category of Procedure",
        default=None,
    )
    date: Optional[fhir.dateTime] = Field(
        description="When the procedure was performed",
        default=None,
    )
    procedure: Annotated[
        Optional[
            Union[
                CodeableConcept,
                Reference,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="Specific clinical procedure",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        procedureCodeableConcept: Optional[CodeableConcept] = None
        procedureReference: Optional[Reference] = None
    udi: Optional[ListType[Reference]] = Field(
        description="Unique device identifier",
        default=None,
    )


class ClaimInsurance(BackboneElement):
    """
    Financial instruments for reimbursement for the health care products and services specified on the claim.
    """

    sequence: fhir.positiveInt = Field(
        description="Insurance instance identifier",
    )
    focal: fhir.boolean = Field(
        description="Coverage to be used for adjudication",
    )
    identifier: Optional[Identifier] = Field(
        description="Pre-assigned Claim number",
        default=None,
    )
    coverage: Reference = Field(
        description="Insurance information",
    )
    businessArrangement: Optional[fhir.string] = Field(
        description="Additional provider contract number",
        default=None,
    )
    preAuthRef: Optional[ListType[fhir.string]] = Field(
        description="Prior authorization reference number",
        default=None,
    )
    claimResponse: Optional[Reference] = Field(
        description="Adjudication results",
        default=None,
    )


class ClaimAccident(BackboneElement):
    """
    Details of an accident which resulted in injuries which required the products and services listed in the claim.
    """

    date: fhir.date_ = Field(
        description="When the incident occurred",
    )
    type: Optional[CodeableConcept] = Field(
        description="The nature of the accident",
        default=None,
    )
    location: Annotated[
        Optional[
            Union[
                Address,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Where the event occurred",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        locationAddress: Optional[Address] = None
        locationReference: Optional[Reference] = None


class ClaimItemBodySite(BackboneElement):
    """
    Physical location where the service is performed or applies.
    """

    site: ListType[CodeableReference] = Field(
        description="Location",
        min_length=1,
    )
    subSite: Optional[ListType[CodeableConcept]] = Field(
        description="Sub-location",
        default=None,
    )


class ClaimItemDetailSubDetail(BackboneElement):
    """
    A claim detail line. Either a simple (a product or service) or a 'group' of sub-details which are simple items.
    """

    sequence: fhir.positiveInt = Field(
        description="Item instance identifier",
    )
    traceNumber: Optional[ListType[Identifier]] = Field(
        description="Number for tracking",
        default=None,
    )
    revenue: Optional[CodeableConcept] = Field(
        description="Revenue or cost center code",
        default=None,
    )
    category: Optional[CodeableConcept] = Field(
        description="Benefit classification",
        default=None,
    )
    productOrService: Optional[CodeableConcept] = Field(
        description="Billing, service, product, or drug code",
        default=None,
    )
    productOrServiceEnd: Optional[CodeableConcept] = Field(
        description="End of a range of codes",
        default=None,
    )
    modifier: Optional[ListType[CodeableConcept]] = Field(
        description="Service/Product billing modifiers",
        default=None,
    )
    programCode: Optional[ListType[CodeableConcept]] = Field(
        description="Program the product or service is provided under",
        default=None,
    )
    patientPaid: Optional[Money] = Field(
        description="Paid by the patient",
        default=None,
    )
    quantity: Optional[Quantity] = Field(
        description="Count of products or services",
        default=None,
    )
    unitPrice: Optional[Money] = Field(
        description="Fee, charge or cost per item",
        default=None,
    )
    factor: Optional[fhir.decimal] = Field(
        description="Price scaling factor",
        default=None,
    )
    tax: Optional[Money] = Field(
        description="Total tax",
        default=None,
    )
    net: Optional[Money] = Field(
        description="Total item cost",
        default=None,
    )
    udi: Optional[ListType[Reference]] = Field(
        description="Unique device identifier",
        default=None,
    )


class ClaimItemDetail(BackboneElement):
    """
    A claim detail line. Either a simple (a product or service) or a 'group' of sub-details which are simple items.
    """

    sequence: fhir.positiveInt = Field(
        description="Item instance identifier",
    )
    traceNumber: Optional[ListType[Identifier]] = Field(
        description="Number for tracking",
        default=None,
    )
    revenue: Optional[CodeableConcept] = Field(
        description="Revenue or cost center code",
        default=None,
    )
    category: Optional[CodeableConcept] = Field(
        description="Benefit classification",
        default=None,
    )
    productOrService: Optional[CodeableConcept] = Field(
        description="Billing, service, product, or drug code",
        default=None,
    )
    productOrServiceEnd: Optional[CodeableConcept] = Field(
        description="End of a range of codes",
        default=None,
    )
    modifier: Optional[ListType[CodeableConcept]] = Field(
        description="Service/Product billing modifiers",
        default=None,
    )
    programCode: Optional[ListType[CodeableConcept]] = Field(
        description="Program the product or service is provided under",
        default=None,
    )
    patientPaid: Optional[Money] = Field(
        description="Paid by the patient",
        default=None,
    )
    quantity: Optional[Quantity] = Field(
        description="Count of products or services",
        default=None,
    )
    unitPrice: Optional[Money] = Field(
        description="Fee, charge or cost per item",
        default=None,
    )
    factor: Optional[fhir.decimal] = Field(
        description="Price scaling factor",
        default=None,
    )
    tax: Optional[Money] = Field(
        description="Total tax",
        default=None,
    )
    net: Optional[Money] = Field(
        description="Total item cost",
        default=None,
    )
    udi: Optional[ListType[Reference]] = Field(
        description="Unique device identifier",
        default=None,
    )
    subDetail: Optional[ListType[ClaimItemDetailSubDetail]] = Field(
        description="Product or service provided",
        default=None,
    )


class ClaimItem(BackboneElement):
    """
    A claim line. Either a simple  product or service or a 'group' of details which can each be a simple items or groups of sub-details.
    """

    sequence: fhir.positiveInt = Field(
        description="Item instance identifier",
    )
    traceNumber: Optional[ListType[Identifier]] = Field(
        description="Number for tracking",
        default=None,
    )
    careTeamSequence: Optional[ListType[fhir.positiveInt]] = Field(
        description="Applicable careTeam members",
        default=None,
    )
    diagnosisSequence: Optional[ListType[fhir.positiveInt]] = Field(
        description="Applicable diagnoses",
        default=None,
    )
    procedureSequence: Optional[ListType[fhir.positiveInt]] = Field(
        description="Applicable procedures",
        default=None,
    )
    informationSequence: Optional[ListType[fhir.positiveInt]] = Field(
        description="Applicable exception and supporting information",
        default=None,
    )
    revenue: Optional[CodeableConcept] = Field(
        description="Revenue or cost center code",
        default=None,
    )
    category: Optional[CodeableConcept] = Field(
        description="Benefit classification",
        default=None,
    )
    productOrService: Optional[CodeableConcept] = Field(
        description="Billing, service, product, or drug code",
        default=None,
    )
    productOrServiceEnd: Optional[CodeableConcept] = Field(
        description="End of a range of codes",
        default=None,
    )
    request: Optional[ListType[Reference]] = Field(
        description="Request or Referral for Service",
        default=None,
    )
    modifier: Optional[ListType[CodeableConcept]] = Field(
        description="Product or service billing modifiers",
        default=None,
    )
    programCode: Optional[ListType[CodeableConcept]] = Field(
        description="Program the product or service is provided under",
        default=None,
    )
    serviced: Annotated[
        Optional[
            Union[
                fhir.date_,
                Period,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Date or dates of service or product delivery",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        servicedDate: Optional[fhir.date_] = None
        servicedPeriod: Optional[Period] = None
    location: Annotated[
        Optional[
            Union[
                CodeableConcept,
                Address,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Place of service or where product was supplied",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        locationCodeableConcept: Optional[CodeableConcept] = None
        locationAddress: Optional[Address] = None
        locationReference: Optional[Reference] = None
    patientPaid: Optional[Money] = Field(
        description="Paid by the patient",
        default=None,
    )
    quantity: Optional[Quantity] = Field(
        description="Count of products or services",
        default=None,
    )
    unitPrice: Optional[Money] = Field(
        description="Fee, charge or cost per item",
        default=None,
    )
    factor: Optional[fhir.decimal] = Field(
        description="Price scaling factor",
        default=None,
    )
    tax: Optional[Money] = Field(
        description="Total tax",
        default=None,
    )
    net: Optional[Money] = Field(
        description="Total item cost",
        default=None,
    )
    udi: Optional[ListType[Reference]] = Field(
        description="Unique device identifier",
        default=None,
    )
    bodySite: Optional[ListType[ClaimItemBodySite]] = Field(
        description="Anatomical location",
        default=None,
    )
    encounter: Optional[ListType[Reference]] = Field(
        description="Encounters associated with the listed treatments",
        default=None,
    )
    detail: Optional[ListType[ClaimItemDetail]] = Field(
        description="Product or service provided",
        default=None,
    )


class Claim(DomainResource):
    """
    A provider issued list of professional services and products which have been provided, or are to be provided, to a patient which is sent to an insurer for reimbursement.
    """

    _abstract = False
    _type = "Claim"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/Claim"

    identifier: Optional[ListType[Identifier]] = Field(
        description="Business Identifier for claim",
        default=None,
    )
    traceNumber: Optional[ListType[Identifier]] = Field(
        description="Number for tracking",
        default=None,
    )
    status: fhir.code = Field(
        description="active | cancelled | draft | entered-in-error",
    )
    type: CodeableConcept = Field(
        description="Category or discipline",
    )
    subType: Optional[CodeableConcept] = Field(
        description="More granular claim type",
        default=None,
    )
    use: fhir.code = Field(
        description="claim | preauthorization | predetermination",
    )
    patient: Reference = Field(
        description="The recipient of the products and services",
    )
    billablePeriod: Optional[Period] = Field(
        description="Relevant time frame for the claim",
        default=None,
    )
    created: fhir.dateTime = Field(
        description="Resource creation date",
    )
    enterer: Optional[Reference] = Field(
        description="Author of the claim",
        default=None,
    )
    insurer: Optional[Reference] = Field(
        description="Target",
        default=None,
    )
    provider: Optional[Reference] = Field(
        description="Party responsible for the claim",
        default=None,
    )
    priority: Optional[CodeableConcept] = Field(
        description="Desired processing urgency",
        default=None,
    )
    fundsReserve: Optional[CodeableConcept] = Field(
        description="For whom to reserve funds",
        default=None,
    )
    related: Optional[ListType[ClaimRelated]] = Field(
        description="Prior or corollary claims",
        default=None,
    )
    prescription: Optional[Reference] = Field(
        description="Prescription authorizing services and products",
        default=None,
    )
    originalPrescription: Optional[Reference] = Field(
        description="Original prescription if superseded by fulfiller",
        default=None,
    )
    payee: Optional[ClaimPayee] = Field(
        description="Recipient of benefits payable",
        default=None,
    )
    referral: Optional[Reference] = Field(
        description="Treatment referral",
        default=None,
    )
    encounter: Optional[ListType[Reference]] = Field(
        description="Encounters associated with the listed treatments",
        default=None,
    )
    facility: Optional[Reference] = Field(
        description="Servicing facility",
        default=None,
    )
    diagnosisRelatedGroup: Optional[CodeableConcept] = Field(
        description="Package billing code",
        default=None,
    )
    event: Optional[ListType[ClaimEvent]] = Field(
        description="Event information",
        default=None,
    )
    careTeam: Optional[ListType[ClaimCareTeam]] = Field(
        description="Members of the care team",
        default=None,
    )
    supportingInfo: Optional[ListType[ClaimSupportingInfo]] = Field(
        description="Supporting information",
        default=None,
    )
    diagnosis: Optional[ListType[ClaimDiagnosis]] = Field(
        description="Pertinent diagnosis information",
        default=None,
    )
    procedure: Optional[ListType[ClaimProcedure]] = Field(
        description="Clinical procedures performed",
        default=None,
    )
    insurance: Optional[ListType[ClaimInsurance]] = Field(
        description="Patient insurance information",
        default=None,
    )
    accident: Optional[ClaimAccident] = Field(
        description="Details of the event",
        default=None,
    )
    patientPaid: Optional[Money] = Field(
        description="Paid by the patient",
        default=None,
    )
    item: Optional[ListType[ClaimItem]] = Field(
        description="Product or service provided",
        default=None,
    )
    total: Optional[Money] = Field(
        description="Total claim cost",
        default=None,
    )
