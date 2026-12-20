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
    CodeableReference,
    Annotation,
    DataRequirement,
)
from .resource import Resource
from .domain_resource import DomainResource

class GuidanceResponse(DomainResource):
    """
    A guidance response is the formal response to a guidance request, including any output parameters returned by the evaluation, as well as the description of any proposed actions to be taken.
    """

    _abstract = False
    _type = "GuidanceResponse"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/GuidanceResponse"

    requestIdentifier: Optional[Identifier] = Field(
        description="The identifier of the request associated with this response, if any",
        default=None,
    )
    identifier: Optional[ListType[Identifier]] = Field(
        description="Business identifier",
        default=None,
    )
    module: Annotated[
        Optional[
            Union[
                fhir.uri,
                fhir.canonical,
                CodeableConcept,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="What guidance was requested",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        moduleUri: Optional[fhir.uri] = None
        moduleCanonical: Optional[fhir.canonical] = None
        moduleCodeableConcept: Optional[CodeableConcept] = None
    status: fhir.code = Field(
        description="success | data-requested | data-required | in-progress | failure | entered-in-error",
    )
    subject: Optional[Reference] = Field(
        description="Patient the request was performed for",
        default=None,
    )
    encounter: Optional[Reference] = Field(
        description="Encounter during which the response was returned",
        default=None,
    )
    occurrenceDateTime: Optional[fhir.dateTime] = Field(
        description="When the guidance response was processed",
        default=None,
    )
    performer: Optional[Reference] = Field(
        description="Device returning the guidance",
        default=None,
    )
    reason: Optional[ListType[CodeableReference]] = Field(
        description="Why guidance is needed",
        default=None,
    )
    note: Optional[ListType[Annotation]] = Field(
        description="Additional notes about the response",
        default=None,
    )
    evaluationMessage: Optional[Reference] = Field(
        description="Messages resulting from the evaluation of the artifact or artifacts",
        default=None,
    )
    outputParameters: Optional[Reference] = Field(
        description="The output parameters of the evaluation, if any",
        default=None,
    )
    result: Optional[ListType[Reference]] = Field(
        description="Proposed actions, if any",
        default=None,
    )
    dataRequirement: Optional[ListType[DataRequirement]] = Field(
        description="Additional required data",
        default=None,
    )

