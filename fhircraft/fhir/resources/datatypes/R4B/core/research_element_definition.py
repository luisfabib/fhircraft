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
    ContactDetail,
    UsageContext,
    Period,
    RelatedArtifact,
    BackboneElement,
    Expression,
    DataRequirement,
    Duration,
    Timing,
)
from .resource import Resource
from .domain_resource import DomainResource


class ResearchElementDefinitionCharacteristic(BackboneElement):
    """
    A characteristic that defines the members of the research element. Multiple characteristics are applied with "and" semantics.
    """

    definition: Annotated[
        Optional[
            Union[
                CodeableConcept,
                fhir.canonical,
                Expression,
                DataRequirement,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="What code or expression defines members?",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        definitionCodeableConcept: Optional[CodeableConcept] = None
        definitionCanonical: Optional[fhir.canonical] = None
        definitionExpression: Optional[Expression] = None
        definitionDataRequirement: Optional[DataRequirement] = None
    usageContext: Optional[ListType[UsageContext]] = Field(
        description="What code/value pairs define members?",
        default=None,
    )
    exclude: Optional[fhir.boolean] = Field(
        description="Whether the characteristic includes or excludes members",
        default=None,
    )
    unitOfMeasure: Optional[CodeableConcept] = Field(
        description="What unit is the outcome described in?",
        default=None,
    )
    studyEffectiveDescription: Optional[fhir.string] = Field(
        description="What time period does the study cover",
        default=None,
    )
    studyEffective: Annotated[
        Optional[
            Union[
                fhir.dateTime,
                Period,
                Duration,
                Timing,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="What time period does the study cover",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        studyEffectiveDateTime: Optional[fhir.dateTime] = None
        studyEffectivePeriod: Optional[Period] = None
        studyEffectiveDuration: Optional[Duration] = None
        studyEffectiveTiming: Optional[Timing] = None
    studyEffectiveTimeFromStart: Optional[Duration] = Field(
        description="Observation time from study start",
        default=None,
    )
    studyEffectiveGroupMeasure: Optional[fhir.code] = Field(
        description="mean | median | mean-of-mean | mean-of-median | median-of-mean | median-of-median",
        default=None,
    )
    participantEffectiveDescription: Optional[fhir.string] = Field(
        description="What time period do participants cover",
        default=None,
    )
    participantEffective: Annotated[
        Optional[
            Union[
                fhir.dateTime,
                Period,
                Duration,
                Timing,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="What time period do participants cover",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        participantEffectiveDateTime: Optional[fhir.dateTime] = None
        participantEffectivePeriod: Optional[Period] = None
        participantEffectiveDuration: Optional[Duration] = None
        participantEffectiveTiming: Optional[Timing] = None
    participantEffectiveTimeFromStart: Optional[Duration] = Field(
        description="Observation time from study start",
        default=None,
    )
    participantEffectiveGroupMeasure: Optional[fhir.code] = Field(
        description="mean | median | mean-of-mean | mean-of-median | median-of-mean | median-of-median",
        default=None,
    )


class ResearchElementDefinition(DomainResource):
    """
    The ResearchElementDefinition resource describes a "PICO" element that knowledge (evidence, assertion, recommendation) is about.
    """

    _abstract = False
    _type = "ResearchElementDefinition"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/ResearchElementDefinition"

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
    url: Optional[fhir.uri] = Field(
        description="canonical identifier for this research element definition, represented as a URI (globally unique)",
        default=None,
    )
    identifier: Optional[ListType[Identifier]] = Field(
        description="Additional identifier for the research element definition",
        default=None,
    )
    version: Optional[fhir.string] = Field(
        description="Business version of the research element definition",
        default=None,
    )
    name: Optional[fhir.string] = Field(
        description="Name for this research element definition (computer friendly)",
        default=None,
    )
    title: Optional[fhir.string] = Field(
        description="Name for this research element definition (human friendly)",
        default=None,
    )
    shortTitle: Optional[fhir.string] = Field(
        description="Title for use in informal contexts",
        default=None,
    )
    subtitle: Optional[fhir.string] = Field(
        description="Subordinate title of the ResearchElementDefinition",
        default=None,
    )
    status: fhir.code = Field(
        description="draft | active | retired | unknown",
    )
    experimental: Optional[fhir.boolean] = Field(
        description="For testing purposes, not real usage",
        default=None,
    )
    subject: Annotated[
        Optional[
            Union[
                CodeableConcept,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="E.g. Patient, Practitioner, RelatedPerson, Organization, Location, Device",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        subjectCodeableConcept: Optional[CodeableConcept] = None
        subjectReference: Optional[Reference] = None
    date: Optional[fhir.dateTime] = Field(
        description="Date last changed",
        default=None,
    )
    publisher: Optional[fhir.string] = Field(
        description="Name of the publisher (organization or individual)",
        default=None,
    )
    contact: Optional[ListType[ContactDetail]] = Field(
        description="Contact details for the publisher",
        default=None,
    )
    description: Optional[fhir.markdown] = Field(
        description="Natural language description of the research element definition",
        default=None,
    )
    comment: Optional[ListType[fhir.string]] = Field(
        description="Used for footnotes or explanatory notes",
        default=None,
    )
    useContext: Optional[ListType[UsageContext]] = Field(
        description="The context that the content is intended to support",
        default=None,
    )
    jurisdiction: Optional[ListType[CodeableConcept]] = Field(
        description="Intended jurisdiction for research element definition (if applicable)",
        default=None,
    )
    purpose: Optional[fhir.markdown] = Field(
        description="Why this research element definition is defined",
        default=None,
    )
    usage: Optional[fhir.string] = Field(
        description="Describes the clinical usage of the ResearchElementDefinition",
        default=None,
    )
    copyright: Optional[fhir.markdown] = Field(
        description="Use and/or publishing restrictions",
        default=None,
    )
    approvalDate: Optional[fhir.date_] = Field(
        description="When the research element definition was approved by publisher",
        default=None,
    )
    lastReviewDate: Optional[fhir.date_] = Field(
        description="When the research element definition was last reviewed",
        default=None,
    )
    effectivePeriod: Optional[Period] = Field(
        description="When the research element definition is expected to be used",
        default=None,
    )
    topic: Optional[ListType[CodeableConcept]] = Field(
        description="The category of the ResearchElementDefinition, such as Education, Treatment, Assessment, etc.",
        default=None,
    )
    author: Optional[ListType[ContactDetail]] = Field(
        description="Who authored the content",
        default=None,
    )
    editor: Optional[ListType[ContactDetail]] = Field(
        description="Who edited the content",
        default=None,
    )
    reviewer: Optional[ListType[ContactDetail]] = Field(
        description="Who reviewed the content",
        default=None,
    )
    endorser: Optional[ListType[ContactDetail]] = Field(
        description="Who endorsed the content",
        default=None,
    )
    relatedArtifact: Optional[ListType[RelatedArtifact]] = Field(
        description="Additional documentation, citations, etc.",
        default=None,
    )
    library: Optional[ListType[fhir.canonical]] = Field(
        description="Logic used by the ResearchElementDefinition",
        default=None,
    )
    type: fhir.code = Field(
        description="population | exposure | outcome",
    )
    variableType: Optional[fhir.code] = Field(
        description="dichotomous | continuous | descriptive",
        default=None,
    )
    characteristic: ListType[ResearchElementDefinitionCharacteristic] = Field(
        description="What defines the members of the research element",
        min_length=1,
    )

    @model_validator(mode="after")
    def FHIR_red_0_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="name.exists() implies name.matches('[A-Z]([A-Za-z0-9_]){0,254}')",
            human="Name should be usable as an identifier for the module by machine processing applications such as code generation",
            key="red-0",
            severity="warning",
        )
