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
    BackboneElement,
    CodeableConcept,
    Quantity,
    RelatedArtifact,
)
from .resource import Resource
from .domain_resource import DomainResource


class ArtifactAssessmentContent(BackboneElement):
    """
    A component comment, classifier, or rating of the artifact.
    """

    informationType: Optional[fhir.code] = Field(
        description="comment | classifier | rating | container | response | change-request",
        default=None,
    )
    summary: Optional[fhir.markdown] = Field(
        description="Brief summary of the content",
        default=None,
    )
    type: Optional[CodeableConcept] = Field(
        description="What type of content",
        default=None,
    )
    classifier: Optional[ListType[CodeableConcept]] = Field(
        description="Rating, classifier, or assessment",
        default=None,
    )
    quantity: Optional[Quantity] = Field(
        description="Quantitative rating",
        default=None,
    )
    author: Optional[Reference] = Field(
        description="Who authored the content",
        default=None,
    )
    path: Optional[ListType[fhir.uri]] = Field(
        description="What the comment is directed to",
        default=None,
    )
    relatedArtifact: Optional[ListType[RelatedArtifact]] = Field(
        description="Additional information",
        default=None,
    )
    freeToShare: Optional[fhir.boolean] = Field(
        description="Acceptable to publicly share the resource content",
        default=None,
    )
    component: Optional[ListType["ArtifactAssessmentContent"]] = Field(
        description="Contained content",
        default=None,
    )


class ArtifactAssessment(DomainResource):
    """
    This Resource provides one or more comments, classifiers or ratings about a Resource and supports attribution and rights management metadata for the added content.
    """

    _abstract = False
    _type = "ArtifactAssessment"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/ArtifactAssessment"

    identifier: Optional[ListType[Identifier]] = Field(
        description="Additional identifier for the artifact assessment",
        default=None,
    )
    title: Optional[fhir.string] = Field(
        description="A short title for the assessment for use in displaying and selecting",
        default=None,
    )
    citeAs: Annotated[
        Optional[
            Union[
                Reference,
                fhir.markdown,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="How to cite the comment or rating",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        citeAsReference: Optional[Reference] = None
        citeAsMarkdown: Optional[fhir.markdown] = None
    date: Optional[fhir.dateTime] = Field(
        description="Date last changed",
        default=None,
    )
    copyright: Optional[fhir.markdown] = Field(
        description="Use and/or publishing restrictions",
        default=None,
    )
    approvalDate: Optional[fhir.date_] = Field(
        description="When the artifact assessment was approved by publisher",
        default=None,
    )
    lastReviewDate: Optional[fhir.date_] = Field(
        description="When the artifact assessment was last reviewed by the publisher",
        default=None,
    )
    artifact: Annotated[
        Optional[
            Union[
                Reference,
                fhir.canonical,
                fhir.uri,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="The artifact assessed, commented upon or rated",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        artifactReference: Optional[Reference] = None
        artifactCanonical: Optional[fhir.canonical] = None
        artifactUri: Optional[fhir.uri] = None
    content: Optional[ListType[ArtifactAssessmentContent]] = Field(
        description="Comment, classifier, or rating content",
        default=None,
    )
    workflowStatus: Optional[fhir.code] = Field(
        description="submitted | triaged | waiting-for-input | resolved-no-change | resolved-change-required | deferred | duplicate | applied | published | entered-in-error",
        default=None,
    )
    disposition: Optional[fhir.code] = Field(
        description="unresolved | not-persuasive | persuasive | persuasive-with-modification | not-persuasive-with-modification",
        default=None,
    )

