import fhircraft.fhir.resources.validators as fhir_validators
from pydantic import Field, model_validator
from typing import Optional, List as ListType, Literal, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

NoneType = type(None)


import fhircraft.fhir.resources.datatypes.R4.primitive as fhir
from fhircraft.fhir.resources.datatypes.R4.complex import (
    Element,
    Meta,
    Narrative,
    Extension,
    Identifier,
    Reference,
    BackboneElement,
    Attachment,
    Coding,
    Quantity,
)
from .resource import Resource
from .domain_resource import DomainResource


class QuestionnaireResponseItemAnswer(BackboneElement):
    """
    The respondent's answer(s) to the question.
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
        TypeChoice(),
    ] = Field(
        description="Single-valued answer to the question",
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
    item: Optional[ListType["QuestionnaireResponseItem"]] = Field(
        description="Nested groups and questions",
        default=None,
    )


class QuestionnaireResponseItem(BackboneElement):
    """
    A group or question item from the original questionnaire for which answers are provided.
    """

    linkId: fhir.string = Field(
        description="Pointer to specific item from Questionnaire",
    )
    definition: Optional[fhir.uri] = Field(
        description="ElementDefinition - details for the item",
        default=None,
    )
    text: Optional[fhir.string] = Field(
        description="Name for group or question text",
        default=None,
    )
    answer: Optional[ListType[QuestionnaireResponseItemAnswer]] = Field(
        description="The response(s) to the question",
        default=None,
    )
    item: Optional[ListType["QuestionnaireResponseItem"]] = Field(
        description="Nested questionnaire response items",
        default=None,
    )


class QuestionnaireResponse(DomainResource):
    """
    A structured set of questions and their answers. The questions are ordered and grouped into coherent subsets, corresponding to the structure of the grouping of the questionnaire being responded to.
    """

    _abstract = False
    _type = "QuestionnaireResponse"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/QuestionnaireResponse"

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
    identifier: Optional[Identifier] = Field(
        description="Unique id for this set of answers",
        default=None,
    )
    basedOn: Optional[ListType[Reference]] = Field(
        description="Request fulfilled by this QuestionnaireResponse",
        default=None,
    )
    partOf: Optional[ListType[Reference]] = Field(
        description="Part of this action",
        default=None,
    )
    questionnaire: Optional[fhir.canonical] = Field(
        description="Form being answered",
        default=None,
    )
    status: fhir.code = Field(
        description="in-progress | completed | amended | entered-in-error | stopped",
    )
    subject: Optional[Reference] = Field(
        description="The subject of the questions",
        default=None,
    )
    encounter: Optional[Reference] = Field(
        description="Encounter created as part of",
        default=None,
    )
    authored: Optional[fhir.dateTime] = Field(
        description="Date the answers were gathered",
        default=None,
    )
    author: Optional[Reference] = Field(
        description="Person who received and recorded the answers",
        default=None,
    )
    source: Optional[Reference] = Field(
        description="The person who answered the questions",
        default=None,
    )
    item: Optional[ListType[QuestionnaireResponseItem]] = Field(
        description="Groups and questions",
        default=None,
    )

    @model_validator(mode="after")
    def FHIR_qrs_1_constraint_validator(self):
        return fhir_validators.validate_element_constraint(
            self,
            elements=("item",),
            expression="(answer.exists() and item.exists()).not()",
            human="Nested item can't be beneath both item and answer",
            key="qrs-1",
            severity="error",
        )
