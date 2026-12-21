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
    Quantity,
    Range,
    Duration,
    TriggerDefinition,
    Expression,
    DataRequirement,
    Age,
    Timing,
)
from .resource import Resource
from .domain_resource import DomainResource


class PlanDefinitionGoalTarget(BackboneElement):
    """
    Indicates what should be done and within what timeframe.
    """

    measure: Optional[CodeableConcept] = Field(
        description="The parameter whose value is to be tracked",
        default=None,
    )
    detail: Annotated[
        Optional[
            Union[
                Quantity,
                Range,
                CodeableConcept,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="The target value to be achieved",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        detailQuantity: Optional[Quantity] = None
        detailRange: Optional[Range] = None
        detailCodeableConcept: Optional[CodeableConcept] = None
    due: Optional[Duration] = Field(
        description="Reach goal within",
        default=None,
    )


class PlanDefinitionGoal(BackboneElement):
    """
    A goal describes an expected outcome that activities within the plan are intended to achieve. For example, weight loss, restoring an activity of daily living, obtaining herd immunity via immunization, meeting a process improvement objective, meeting the acceptance criteria for a test as specified by a quality specification, etc.
    """

    category: Optional[CodeableConcept] = Field(
        description="E.g. Treatment, dietary, behavioral",
        default=None,
    )
    description: CodeableConcept = Field(
        description="code or text describing the goal",
    )
    priority: Optional[CodeableConcept] = Field(
        description="high-priority | medium-priority | low-priority",
        default=None,
    )
    start: Optional[CodeableConcept] = Field(
        description="When goal pursuit begins",
        default=None,
    )
    addresses: Optional[ListType[CodeableConcept]] = Field(
        description="What does the goal address",
        default=None,
    )
    documentation: Optional[ListType[RelatedArtifact]] = Field(
        description="Supporting documentation for the goal",
        default=None,
    )
    target: Optional[ListType[PlanDefinitionGoalTarget]] = Field(
        description="Target outcome for the goal",
        default=None,
    )


class PlanDefinitionActionCondition(BackboneElement):
    """
    An expression that describes applicability criteria or start/stop conditions for the action.
    """

    kind: fhir.code = Field(
        description="applicability | start | stop",
    )
    expression: Optional[Expression] = Field(
        description="boolean-valued expression",
        default=None,
    )


class PlanDefinitionActionRelatedAction(BackboneElement):
    """
    A relationship to another action such as "before" or "30-60 minutes after start of".
    """

    actionId: fhir.id_ = Field(
        description="What action is this related to",
    )
    relationship: fhir.code = Field(
        description="before-start | before | before-end | concurrent-with-start | concurrent | concurrent-with-end | after-start | after | after-end",
    )
    offset: Annotated[
        Optional[
            Union[
                Duration,
                Range,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="time offset for the relationship",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        offsetDuration: Optional[Duration] = None
        offsetRange: Optional[Range] = None


class PlanDefinitionActionParticipant(BackboneElement):
    """
    Indicates who should participate in performing the action described.
    """

    type: fhir.code = Field(
        description="patient | practitioner | related-person | device",
    )
    role: Optional[CodeableConcept] = Field(
        description="E.g. Nurse, Surgeon, Parent",
        default=None,
    )


class PlanDefinitionActionDynamicValue(BackboneElement):
    """
    Customizations that should be applied to the statically defined resource. For example, if the dosage of a medication must be computed based on the patient's weight, a customization would be used to specify an expression that calculated the weight, and the path on the resource that would contain the result.
    """

    path: Optional[fhir.string] = Field(
        description="The path to the element to be set dynamically",
        default=None,
    )
    expression: Optional[Expression] = Field(
        description="An expression that provides the dynamic value for the customization",
        default=None,
    )


class PlanDefinitionAction(BackboneElement):
    """
    An action or group of actions to be taken as part of the plan. For example, in clinical care, an action would be to prescribe a particular indicated medication, or perform a particular test as appropriate. In pharmaceutical quality, an action would be the test that needs to be performed on a drug product as defined in the quality specification.
    """

    prefix: Optional[fhir.string] = Field(
        description="User-visible prefix for the action (e.g. 1. or A.)",
        default=None,
    )
    title: Optional[fhir.string] = Field(
        description="User-visible title",
        default=None,
    )
    description: Optional[fhir.string] = Field(
        description="Brief description of the action",
        default=None,
    )
    textEquivalent: Optional[fhir.string] = Field(
        description="Static text equivalent of the action, used if the dynamic aspects cannot be interpreted by the receiving system",
        default=None,
    )
    priority: Optional[fhir.code] = Field(
        description="routine | urgent | asap | stat",
        default=None,
    )
    code: Optional[ListType[CodeableConcept]] = Field(
        description="code representing the meaning of the action or sub-actions",
        default=None,
    )
    reason: Optional[ListType[CodeableConcept]] = Field(
        description="Why the action should be performed",
        default=None,
    )
    documentation: Optional[ListType[RelatedArtifact]] = Field(
        description="Supporting documentation for the intended performer of the action",
        default=None,
    )
    goalId: Optional[ListType[fhir.id_]] = Field(
        description="What goals this action supports",
        default=None,
    )
    subject: Annotated[
        Optional[
            Union[
                CodeableConcept,
                Reference,
                fhir.canonical,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Type of individual the action is focused on",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        subjectCodeableConcept: Optional[CodeableConcept] = None
        subjectReference: Optional[Reference] = None
        subjectCanonical: Optional[fhir.canonical] = None
    trigger: Optional[ListType[TriggerDefinition]] = Field(
        description="When the action should be triggered",
        default=None,
    )
    condition: Optional[ListType[PlanDefinitionActionCondition]] = Field(
        description="Whether or not the action is applicable",
        default=None,
    )
    input: Optional[ListType[DataRequirement]] = Field(
        description="Input data requirements",
        default=None,
    )
    output: Optional[ListType[DataRequirement]] = Field(
        description="Output data definition",
        default=None,
    )
    relatedAction: Optional[ListType[PlanDefinitionActionRelatedAction]] = Field(
        description="Relationship to another action",
        default=None,
    )
    timing: Annotated[
        Optional[
            Union[
                fhir.dateTime,
                Age,
                Period,
                Duration,
                Range,
                Timing,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="When the action should take place",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        timingDateTime: Optional[fhir.dateTime] = None
        timingAge: Optional[Age] = None
        timingPeriod: Optional[Period] = None
        timingDuration: Optional[Duration] = None
        timingRange: Optional[Range] = None
        timingTiming: Optional[Timing] = None
    participant: Optional[ListType[PlanDefinitionActionParticipant]] = Field(
        description="Who should participate in the action",
        default=None,
    )
    type: Optional[CodeableConcept] = Field(
        description="create | update | remove | fire-event",
        default=None,
    )
    groupingBehavior: Optional[fhir.code] = Field(
        description="visual-group | logical-group | sentence-group",
        default=None,
    )
    selectionBehavior: Optional[fhir.code] = Field(
        description="any | all | all-or-none | exactly-one | at-most-one | one-or-more",
        default=None,
    )
    requiredBehavior: Optional[fhir.code] = Field(
        description="must | could | must-unless-documented",
        default=None,
    )
    precheckBehavior: Optional[fhir.code] = Field(
        description="yes | no",
        default=None,
    )
    cardinalityBehavior: Optional[fhir.code] = Field(
        description="single | multiple",
        default=None,
    )
    definition: Annotated[
        Optional[
            Union[
                fhir.canonical,
                fhir.uri,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Description of the activity to be performed",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        definitionCanonical: Optional[fhir.canonical] = None
        definitionUri: Optional[fhir.uri] = None
    transform: Optional[fhir.canonical] = Field(
        description="Transform to apply the template",
        default=None,
    )
    dynamicValue: Optional[ListType[PlanDefinitionActionDynamicValue]] = Field(
        description="Dynamic aspects of the definition",
        default=None,
    )
    action: Optional[ListType["PlanDefinitionAction"]] = Field(
        description="A sub-action",
        default=None,
    )


class PlanDefinition(DomainResource):
    """
    This resource allows for the definition of various types of plans as a sharable, consumable, and executable artifact. The resource is general enough to support the description of a broad range of clinical and non-clinical artifacts such as clinical decision support rules, order sets, protocols, and drug quality specifications.
    """

    _abstract = False
    _type = "PlanDefinition"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/PlanDefinition"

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
        description="canonical identifier for this plan definition, represented as a URI (globally unique)",
        default=None,
    )
    identifier: Optional[ListType[Identifier]] = Field(
        description="Additional identifier for the plan definition",
        default=None,
    )
    version: Optional[fhir.string] = Field(
        description="Business version of the plan definition",
        default=None,
    )
    name: Optional[fhir.string] = Field(
        description="Name for this plan definition (computer friendly)",
        default=None,
    )
    title: Optional[fhir.string] = Field(
        description="Name for this plan definition (human friendly)",
        default=None,
    )
    subtitle: Optional[fhir.string] = Field(
        description="Subordinate title of the plan definition",
        default=None,
    )
    type: Optional[CodeableConcept] = Field(
        description="order-set | clinical-protocol | eca-rule | workflow-definition",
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
                fhir.canonical,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Type of individual the plan definition is focused on",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        subjectCodeableConcept: Optional[CodeableConcept] = None
        subjectReference: Optional[Reference] = None
        subjectCanonical: Optional[fhir.canonical] = None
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
        description="Natural language description of the plan definition",
        default=None,
    )
    useContext: Optional[ListType[UsageContext]] = Field(
        description="The context that the content is intended to support",
        default=None,
    )
    jurisdiction: Optional[ListType[CodeableConcept]] = Field(
        description="Intended jurisdiction for plan definition (if applicable)",
        default=None,
    )
    purpose: Optional[fhir.markdown] = Field(
        description="Why this plan definition is defined",
        default=None,
    )
    usage: Optional[fhir.string] = Field(
        description="Describes the clinical usage of the plan",
        default=None,
    )
    copyright: Optional[fhir.markdown] = Field(
        description="Use and/or publishing restrictions",
        default=None,
    )
    approvalDate: Optional[fhir.date_] = Field(
        description="When the plan definition was approved by publisher",
        default=None,
    )
    lastReviewDate: Optional[fhir.date_] = Field(
        description="When the plan definition was last reviewed",
        default=None,
    )
    effectivePeriod: Optional[Period] = Field(
        description="When the plan definition is expected to be used",
        default=None,
    )
    topic: Optional[ListType[CodeableConcept]] = Field(
        description="E.g. Education, Treatment, Assessment",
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
        description="Additional documentation, citations",
        default=None,
    )
    library: Optional[ListType[fhir.canonical]] = Field(
        description="Logic used by the plan definition",
        default=None,
    )
    goal: Optional[ListType[PlanDefinitionGoal]] = Field(
        description="What the plan is trying to accomplish",
        default=None,
    )
    action: Optional[ListType[PlanDefinitionAction]] = Field(
        description="Action defined by the plan",
        default=None,
    )

    @model_validator(mode="after")
    def FHIR_cnl_0_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="name.exists() implies name.matches('[A-Z]([A-Za-z0-9_]){0,254}')",
            human="Name should be usable as an identifier for the module by machine processing applications such as code generation",
            key="cnl-0",
            severity="warning",
        )
