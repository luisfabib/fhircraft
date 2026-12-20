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
    CodeableConcept,
    Reference,
    Period,
    BackboneElement,
    Coding,
    Attachment,
    Quantity,
    Money,
    Timing,
    Annotation,
    Signature,
)
from .resource import Resource
from .domain_resource import DomainResource


class ContractContentDefinition(BackboneElement):
    """
    Precusory content developed with a focus and intent of supporting the formation a Contract instance, which may be associated with and transformable into a Contract.
    """

    type: CodeableConcept = Field(
        description="Content structure and use",
    )
    subType: Optional[CodeableConcept] = Field(
        description="Detailed Content Type Definition",
        default=None,
    )
    publisher: Optional[Reference] = Field(
        description="Publisher Entity",
        default=None,
    )
    publicationDate: Optional[fhir.dateTime] = Field(
        description="When published",
        default=None,
    )
    publicationStatus: fhir.code = Field(
        description="amended | appended | cancelled | disputed | entered-in-error | executable | executed | negotiable | offered | policy | rejected | renewed | revoked | resolved | terminated",
    )
    copyright: Optional[fhir.markdown] = Field(
        description="Publication Ownership",
        default=None,
    )


class ContractTermSecurityLabel(BackboneElement):
    """
    Security labels that protect the handling of information about the term and its elements, which may be specifically identified..
    """

    number: Optional[ListType[fhir.unsignedInt]] = Field(
        description="Link to Security Labels",
        default=None,
    )
    classification: Coding = Field(
        description="Confidentiality Protection",
    )
    category: Optional[ListType[Coding]] = Field(
        description="Applicable Policy",
        default=None,
    )
    control: Optional[ListType[Coding]] = Field(
        description="Handling Instructions",
        default=None,
    )


class ContractTermOfferParty(BackboneElement):
    """
    Offer Recipient.
    """

    reference: ListType[Reference] = Field(
        description="Referenced entity",
        min_length=1,
    )
    role: CodeableConcept = Field(
        description="Participant engagement type",
    )


class ContractTermOfferAnswer(BackboneElement):
    """
    Response to offer text.
    """

    value: Annotated[
        Optional[
            Union[
                fhir.boolean,
                fhir.decimal,
                fhir.integer,
                fhir.date_,
                fhir.dateTime,
                fhir.time_,
                fhir.string,
                fhir.uri,
                Attachment,
                Coding,
                Quantity,
                Reference,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="The actual answer response",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        valueBoolean: Optional[fhir.boolean] = None
        valueDecimal: Optional[fhir.decimal] = None
        valueInteger: Optional[fhir.integer] = None
        valueDate: Optional[fhir.date_] = None
        valueDateTime: Optional[fhir.dateTime] = None
        valueTime: Optional[fhir.time_] = None
        valueString: Optional[fhir.string] = None
        valueUri: Optional[fhir.uri] = None
        valueAttachment: Optional[Attachment] = None
        valueCoding: Optional[Coding] = None
        valueQuantity: Optional[Quantity] = None
        valueReference: Optional[Reference] = None


class ContractTermOffer(BackboneElement):
    """
    The matter of concern in the context of this provision of the agrement.
    """

    identifier: Optional[ListType[Identifier]] = Field(
        description="Offer business ID",
        default=None,
    )
    party: Optional[ListType[ContractTermOfferParty]] = Field(
        description="Offer Recipient",
        default=None,
    )
    topic: Optional[Reference] = Field(
        description="Negotiable offer asset",
        default=None,
    )
    type: Optional[CodeableConcept] = Field(
        description="Contract Offer Type or Form",
        default=None,
    )
    decision: Optional[CodeableConcept] = Field(
        description="Accepting party choice",
        default=None,
    )
    decisionMode: Optional[ListType[CodeableConcept]] = Field(
        description="How decision is conveyed",
        default=None,
    )
    answer: Optional[ListType[ContractTermOfferAnswer]] = Field(
        description="Response to offer text",
        default=None,
    )
    text: Optional[fhir.string] = Field(
        description="Human readable offer text",
        default=None,
    )
    linkId: Optional[ListType[fhir.string]] = Field(
        description="Pointer to text",
        default=None,
    )
    securityLabelNumber: Optional[ListType[fhir.unsignedInt]] = Field(
        description="Offer restriction numbers",
        default=None,
    )


class ContractTermAssetContext(BackboneElement):
    """
    Circumstance of the asset.
    """

    reference: Optional[Reference] = Field(
        description="Creator,custodian or owner",
        default=None,
    )
    code: Optional[ListType[CodeableConcept]] = Field(
        description="Codeable asset context",
        default=None,
    )
    text: Optional[fhir.string] = Field(
        description="Context description",
        default=None,
    )


class ContractTermAssetAnswer(BackboneElement):
    """
    Response to assets.
    """

    value: Annotated[
        Optional[
            Union[
                fhir.boolean,
                fhir.decimal,
                fhir.integer,
                fhir.date_,
                fhir.dateTime,
                fhir.time_,
                fhir.string,
                fhir.uri,
                Attachment,
                Coding,
                Quantity,
                Reference,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="The actual answer response",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        valueBoolean: Optional[fhir.boolean] = None
        valueDecimal: Optional[fhir.decimal] = None
        valueInteger: Optional[fhir.integer] = None
        valueDate: Optional[fhir.date_] = None
        valueDateTime: Optional[fhir.dateTime] = None
        valueTime: Optional[fhir.time_] = None
        valueString: Optional[fhir.string] = None
        valueUri: Optional[fhir.uri] = None
        valueAttachment: Optional[Attachment] = None
        valueCoding: Optional[Coding] = None
        valueQuantity: Optional[Quantity] = None
        valueReference: Optional[Reference] = None


class ContractTermAssetValuedItem(BackboneElement):
    """
    Contract Valued Item List.
    """

    entity: Annotated[
        Optional[
            Union[
                CodeableConcept,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Contract Valued Item Type",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        entityCodeableConcept: Optional[CodeableConcept] = None
        entityReference: Optional[Reference] = None
    identifier: Optional[Identifier] = Field(
        description="Contract Valued Item Number",
        default=None,
    )
    effectiveTime: Optional[fhir.dateTime] = Field(
        description="Contract Valued Item Effective Tiem",
        default=None,
    )
    quantity: Optional[Quantity] = Field(
        description="Count of Contract Valued Items",
        default=None,
    )
    unitPrice: Optional[Money] = Field(
        description="Contract Valued Item fee, charge, or cost",
        default=None,
    )
    factor: Optional[fhir.decimal] = Field(
        description="Contract Valued Item Price Scaling Factor",
        default=None,
    )
    points: Optional[fhir.decimal] = Field(
        description="Contract Valued Item Difficulty Scaling Factor",
        default=None,
    )
    net: Optional[Money] = Field(
        description="Total Contract Valued Item Value",
        default=None,
    )
    payment: Optional[fhir.string] = Field(
        description="Terms of valuation",
        default=None,
    )
    paymentDate: Optional[fhir.dateTime] = Field(
        description="When payment is due",
        default=None,
    )
    responsible: Optional[Reference] = Field(
        description="Who will make payment",
        default=None,
    )
    recipient: Optional[Reference] = Field(
        description="Who will receive payment",
        default=None,
    )
    linkId: Optional[ListType[fhir.string]] = Field(
        description="Pointer to specific item",
        default=None,
    )
    securityLabelNumber: Optional[ListType[fhir.unsignedInt]] = Field(
        description="Security Labels that define affected terms",
        default=None,
    )


class ContractTermAsset(BackboneElement):
    """
    Contract Term Asset List.
    """

    scope: Optional[CodeableConcept] = Field(
        description="Range of asset",
        default=None,
    )
    type: Optional[ListType[CodeableConcept]] = Field(
        description="Asset category",
        default=None,
    )
    typeReference: Optional[ListType[Reference]] = Field(
        description="Associated entities",
        default=None,
    )
    subtype: Optional[ListType[CodeableConcept]] = Field(
        description="Asset sub-category",
        default=None,
    )
    relationship: Optional[Coding] = Field(
        description="Kinship of the asset",
        default=None,
    )
    context: Optional[ListType[ContractTermAssetContext]] = Field(
        description="Circumstance of the asset",
        default=None,
    )
    condition: Optional[fhir.string] = Field(
        description="Quality desctiption of asset",
        default=None,
    )
    periodType: Optional[ListType[CodeableConcept]] = Field(
        description="Asset availability types",
        default=None,
    )
    period: Optional[ListType[Period]] = Field(
        description="time period of the asset",
        default=None,
    )
    usePeriod: Optional[ListType[Period]] = Field(
        description="time period",
        default=None,
    )
    text: Optional[fhir.string] = Field(
        description="Asset clause or question text",
        default=None,
    )
    linkId: Optional[ListType[fhir.string]] = Field(
        description="Pointer to asset text",
        default=None,
    )
    answer: Optional[ListType[ContractTermAssetAnswer]] = Field(
        description="Response to assets",
        default=None,
    )
    securityLabelNumber: Optional[ListType[fhir.unsignedInt]] = Field(
        description="Asset restriction numbers",
        default=None,
    )
    valuedItem: Optional[ListType[ContractTermAssetValuedItem]] = Field(
        description="Contract Valued Item List",
        default=None,
    )


class ContractTermActionSubject(BackboneElement):
    """
    Entity of the action.
    """

    reference: ListType[Reference] = Field(
        description="Entity of the action",
        min_length=1,
    )
    role: Optional[CodeableConcept] = Field(
        description="Role type of the agent",
        default=None,
    )


class ContractTermAction(BackboneElement):
    """
    An actor taking a role in an activity for which it can be assigned some degree of responsibility for the activity taking place.
    """

    doNotPerform: Optional[fhir.boolean] = Field(
        description="True if the term prohibits the  action",
        default=None,
    )
    type: CodeableConcept = Field(
        description="Type or form of the action",
    )
    subject: Optional[ListType[ContractTermActionSubject]] = Field(
        description="Entity of the action",
        default=None,
    )
    intent: CodeableConcept = Field(
        description="Purpose for the Contract Term Action",
    )
    linkId: Optional[ListType[fhir.string]] = Field(
        description="Pointer to specific item",
        default=None,
    )
    status: CodeableConcept = Field(
        description="State of the action",
    )
    context: Optional[Reference] = Field(
        description="Episode associated with action",
        default=None,
    )
    contextLinkId: Optional[ListType[fhir.string]] = Field(
        description="Pointer to specific item",
        default=None,
    )
    occurrence: Annotated[
        Optional[
            Union[
                fhir.dateTime,
                Period,
                Timing,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="When action happens",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        occurrenceDateTime: Optional[fhir.dateTime] = None
        occurrencePeriod: Optional[Period] = None
        occurrenceTiming: Optional[Timing] = None
    requester: Optional[ListType[Reference]] = Field(
        description="Who asked for action",
        default=None,
    )
    requesterLinkId: Optional[ListType[fhir.string]] = Field(
        description="Pointer to specific item",
        default=None,
    )
    performerType: Optional[ListType[CodeableConcept]] = Field(
        description="Kind of service performer",
        default=None,
    )
    performerRole: Optional[CodeableConcept] = Field(
        description="Competency of the performer",
        default=None,
    )
    performer: Optional[Reference] = Field(
        description="Actor that wil execute (or not) the action",
        default=None,
    )
    performerLinkId: Optional[ListType[fhir.string]] = Field(
        description="Pointer to specific item",
        default=None,
    )
    reasonCode: Optional[ListType[CodeableConcept]] = Field(
        description="Why is action (not) needed?",
        default=None,
    )
    reasonReference: Optional[ListType[Reference]] = Field(
        description="Why is action (not) needed?",
        default=None,
    )
    reason: Optional[ListType[fhir.string]] = Field(
        description="Why action is to be performed",
        default=None,
    )
    reasonLinkId: Optional[ListType[fhir.string]] = Field(
        description="Pointer to specific item",
        default=None,
    )
    note: Optional[ListType[Annotation]] = Field(
        description="Comments about the action",
        default=None,
    )
    securityLabelNumber: Optional[ListType[fhir.unsignedInt]] = Field(
        description="Action restriction numbers",
        default=None,
    )


class ContractTerm(BackboneElement):
    """
    One or more Contract Provisions, which may be related and conveyed as a group, and may contain nested groups.
    """

    identifier: Optional[Identifier] = Field(
        description="Contract Term Number",
        default=None,
    )
    issued: Optional[fhir.dateTime] = Field(
        description="Contract Term Issue date time",
        default=None,
    )
    applies: Optional[Period] = Field(
        description="Contract Term Effective time",
        default=None,
    )
    topic: Annotated[
        Optional[
            Union[
                CodeableConcept,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Term Concern",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        topicCodeableConcept: Optional[CodeableConcept] = None
        topicReference: Optional[Reference] = None
    type: Optional[CodeableConcept] = Field(
        description="Contract Term Type or Form",
        default=None,
    )
    subType: Optional[CodeableConcept] = Field(
        description="Contract Term Type specific classification",
        default=None,
    )
    text: Optional[fhir.string] = Field(
        description="Term Statement",
        default=None,
    )
    securityLabel: Optional[ListType[ContractTermSecurityLabel]] = Field(
        description="Protection for the Term",
        default=None,
    )
    offer: ContractTermOffer = Field(
        description="Context of the Contract term",
    )
    asset: Optional[ListType[ContractTermAsset]] = Field(
        description="Contract Term Asset List",
        default=None,
    )
    action: Optional[ListType[ContractTermAction]] = Field(
        description="Entity being ascribed responsibility",
        default=None,
    )
    group: Optional[ListType["ContractTerm"]] = Field(
        description="Nested Contract Term Group",
        default=None,
    )


class ContractSigner(BackboneElement):
    """
    Parties with legal standing in the Contract, including the principal parties, the grantor(s) and grantee(s), which are any person or organization bound by the contract, and any ancillary parties, which facilitate the execution of the contract such as a notary or witness.
    """

    type: Coding = Field(
        description="Contract Signatory Role",
    )
    party: Reference = Field(
        description="Contract Signatory Party",
    )
    signature: ListType[Signature] = Field(
        description="Contract Documentation Signature",
        min_length=1,
    )


class ContractFriendly(BackboneElement):
    """
    The "patient friendly language" versionof the Contract in whole or in parts. "Patient friendly language" means the representation of the Contract and Contract Provisions in a manner that is readily accessible and understandable by a layperson in accordance with best practices for communication styles that ensure that those agreeing to or signing the Contract understand the roles, actions, obligations, responsibilities, and implication of the agreement.
    """

    content: Annotated[
        Optional[
            Union[
                Attachment,
                Reference,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="Easily comprehended representation of this Contract",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        contentAttachment: Optional[Attachment] = None
        contentReference: Optional[Reference] = None


class ContractLegal(BackboneElement):
    """
    List of Legal expressions or representations of this Contract.
    """

    content: Annotated[
        Optional[
            Union[
                Attachment,
                Reference,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="Contract Legal Text",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        contentAttachment: Optional[Attachment] = None
        contentReference: Optional[Reference] = None


class ContractRule(BackboneElement):
    """
    List of Computable Policy Rule Language Representations of this Contract.
    """

    content: Annotated[
        Optional[
            Union[
                Attachment,
                Reference,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="Computable Contract Rules",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        contentAttachment: Optional[Attachment] = None
        contentReference: Optional[Reference] = None


class Contract(DomainResource):
    """
    Legally enforceable, formally recorded unilateral or bilateral directive i.e., a policy or agreement.
    """

    _abstract = False
    _type = "Contract"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/Contract"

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
        description="Contract number",
        default=None,
    )
    url: Optional[fhir.uri] = Field(
        description="Basal definition",
        default=None,
    )
    version: Optional[fhir.string] = Field(
        description="Business edition",
        default=None,
    )
    status: Optional[fhir.code] = Field(
        description="amended | appended | cancelled | disputed | entered-in-error | executable | executed | negotiable | offered | policy | rejected | renewed | revoked | resolved | terminated",
        default=None,
    )
    legalState: Optional[CodeableConcept] = Field(
        description="Negotiation status",
        default=None,
    )
    instantiatesCanonical: Optional[Reference] = Field(
        description="Source Contract Definition",
        default=None,
    )
    instantiatesUri: Optional[fhir.uri] = Field(
        description="External Contract Definition",
        default=None,
    )
    contentDerivative: Optional[CodeableConcept] = Field(
        description="Content derived from the basal information",
        default=None,
    )
    issued: Optional[fhir.dateTime] = Field(
        description="When this Contract was issued",
        default=None,
    )
    applies: Optional[Period] = Field(
        description="Effective time",
        default=None,
    )
    expirationType: Optional[CodeableConcept] = Field(
        description="Contract cessation cause",
        default=None,
    )
    subject: Optional[ListType[Reference]] = Field(
        description="Contract Target Entity",
        default=None,
    )
    authority: Optional[ListType[Reference]] = Field(
        description="Authority under which this Contract has standing",
        default=None,
    )
    domain: Optional[ListType[Reference]] = Field(
        description="A sphere of control governed by an authoritative jurisdiction, organization, or person",
        default=None,
    )
    site: Optional[ListType[Reference]] = Field(
        description="Specific Location",
        default=None,
    )
    name: Optional[fhir.string] = Field(
        description="Computer friendly designation",
        default=None,
    )
    title: Optional[fhir.string] = Field(
        description="Human Friendly name",
        default=None,
    )
    subtitle: Optional[fhir.string] = Field(
        description="Subordinate Friendly name",
        default=None,
    )
    alias: Optional[ListType[fhir.string]] = Field(
        description="Acronym or short name",
        default=None,
    )
    author: Optional[Reference] = Field(
        description="Source of Contract",
        default=None,
    )
    scope: Optional[CodeableConcept] = Field(
        description="Range of Legal Concerns",
        default=None,
    )
    topic: Annotated[
        Optional[
            Union[
                CodeableConcept,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Focus of contract interest",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        topicCodeableConcept: Optional[CodeableConcept] = None
        topicReference: Optional[Reference] = None
    type: Optional[CodeableConcept] = Field(
        description="Legal instrument category",
        default=None,
    )
    subType: Optional[ListType[CodeableConcept]] = Field(
        description="Subtype within the context of type",
        default=None,
    )
    contentDefinition: Optional[ContractContentDefinition] = Field(
        description="Contract precursor content",
        default=None,
    )
    term: Optional[ListType[ContractTerm]] = Field(
        description="Contract Term List",
        default=None,
    )
    supportingInfo: Optional[ListType[Reference]] = Field(
        description="Extra Information",
        default=None,
    )
    relevantHistory: Optional[ListType[Reference]] = Field(
        description="Key event in Contract History",
        default=None,
    )
    signer: Optional[ListType[ContractSigner]] = Field(
        description="Contract Signatory",
        default=None,
    )
    friendly: Optional[ListType[ContractFriendly]] = Field(
        description="Contract Friendly Language",
        default=None,
    )
    legal: Optional[ListType[ContractLegal]] = Field(
        description="Contract Legal Language",
        default=None,
    )
    rule: Optional[ListType[ContractRule]] = Field(
        description="Computable Contract Language",
        default=None,
    )
    legallyBinding: Annotated[
        Optional[
            Union[
                Attachment,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Binding Contract",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        legallyBindingAttachment: Optional[Attachment] = None
        legallyBindingReference: Optional[Reference] = None

