from pydantic import Field, model_validator
from typing import Optional, List as ListType, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

NoneType = type(None)

import fhircraft.fhir.resources.validators as fhir_validators


import fhircraft.fhir.resources.datatypes.R5.primitive as fhir
from fhircraft.fhir.resources.datatypes.R5.complex import (
    Element,
    Meta,
    Narrative,
    Extension,
    Identifier,
    Coding,
    ContactDetail,
    UsageContext,
    CodeableConcept,
    Reference,
    BackboneElement,
    CodeableReference,
)
from .resource import Resource
from .domain_resource import DomainResource


class TestPlanDependency(BackboneElement):
    """
    The required criteria to execute the test plan - e.g. preconditions, previous tests...
    """

    description: Optional[fhir.markdown] = Field(
        description="Description of the dependency criterium",
        default=None,
    )
    predecessor: Optional[Reference] = Field(
        description="Link to predecessor test plans",
        default=None,
    )


class TestPlanTestCaseDependency(BackboneElement):
    """
    The required criteria to execute the test case - e.g. preconditions, previous tests.
    """

    description: Optional[fhir.markdown] = Field(
        description="Description of the criteria",
        default=None,
    )
    predecessor: Optional[Reference] = Field(
        description="Link to predecessor test plans",
        default=None,
    )


class TestPlanTestCaseTestRunScript(BackboneElement):
    """
    The test cases in a structured language e.g. gherkin, Postman, or FHIR TestScript.
    """

    language: Optional[CodeableConcept] = Field(
        description="The language for the test cases e.g. \u0027gherkin\u0027, \u0027testscript\u0027",
        default=None,
    )
    source: Annotated[
        Optional[
            Union[
                fhir.string,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="The actual content of the cases - references to TestScripts or externally defined content",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        sourceString: Optional[fhir.string] = None
        sourceReference: Optional[Reference] = None


class TestPlanTestCaseTestRun(BackboneElement):
    """
    The actual test to be executed.
    """

    narrative: Optional[fhir.markdown] = Field(
        description="The narrative description of the tests",
        default=None,
    )
    script: Optional[TestPlanTestCaseTestRunScript] = Field(
        description="The test cases in a structured language e.g. gherkin, Postman, or FHIR TestScript",
        default=None,
    )


class TestPlanTestCaseTestData(BackboneElement):
    """
    The test data used in the test case.
    """

    type: Coding = Field(
        description="The type of test data description, e.g. \u0027synthea\u0027",
    )
    content: Optional[Reference] = Field(
        description="The actual test resources when they exist",
        default=None,
    )
    source: Annotated[
        Optional[
            Union[
                fhir.string,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Pointer to a definition of test resources - narrative or structured e.g. synthetic data generation, etc",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        sourceString: Optional[fhir.string] = None
        sourceReference: Optional[Reference] = None


class TestPlanTestCaseAssertion(BackboneElement):
    """
    The test assertions - the expectations of test results from the execution of the test case.
    """

    type: Optional[ListType[CodeableConcept]] = Field(
        description="Assertion type - for example \u0027informative\u0027 or \u0027required\u0027 ",
        default=None,
    )
    object: Optional[ListType[CodeableReference]] = Field(
        description="The focus or object of the assertion",
        default=None,
    )
    result: Optional[ListType[CodeableReference]] = Field(
        description="The actual result assertion",
        default=None,
    )


class TestPlanTestCase(BackboneElement):
    """
    The individual test cases that are part of this plan, when they they are made explicit.
    """

    sequence: Optional[fhir.integer] = Field(
        description="Sequence of test case in the test plan",
        default=None,
    )
    scope: Optional[ListType[Reference]] = Field(
        description="The scope or artifact covered by the case",
        default=None,
    )
    dependency: Optional[ListType[TestPlanTestCaseDependency]] = Field(
        description="Required criteria to execute the test case",
        default=None,
    )
    testRun: Optional[ListType[TestPlanTestCaseTestRun]] = Field(
        description="The actual test to be executed",
        default=None,
    )
    testData: Optional[ListType[TestPlanTestCaseTestData]] = Field(
        description="The test data used in the test case",
        default=None,
    )
    assertion: Optional[ListType[TestPlanTestCaseAssertion]] = Field(
        description="Test assertions or expectations",
        default=None,
    )


class TestPlan(DomainResource):
    """
    A plan for executing testing on an artifact or specifications
    """

    _abstract = False
    _type = "TestPlan"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/TestPlan"

    url: Optional[fhir.uri] = Field(
        description="canonical identifier for this test plan, represented as a URI (globally unique)",
        default=None,
    )
    identifier: Optional[ListType[Identifier]] = Field(
        description="Business identifier identifier for the test plan",
        default=None,
    )
    version: Optional[fhir.string] = Field(
        description="Business version of the test plan",
        default=None,
    )
    versionAlgorithm: Annotated[
        Optional[
            Union[
                fhir.string,
                Coding,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="How to compare versions",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        versionAlgorithmString: Optional[fhir.string] = None
        versionAlgorithmCoding: Optional[Coding] = None
    name: Optional[fhir.string] = Field(
        description="Name for this test plan (computer friendly)",
        default=None,
    )
    title: Optional[fhir.string] = Field(
        description="Name for this test plan (human friendly)",
        default=None,
    )
    status: fhir.code = Field(
        description="draft | active | retired | unknown",
    )
    experimental: Optional[fhir.boolean] = Field(
        description="For testing purposes, not real usage",
        default=None,
    )
    date: Optional[fhir.dateTime] = Field(
        description="Date last changed",
        default=None,
    )
    publisher: Optional[fhir.string] = Field(
        description="Name of the publisher/steward (organization or individual)",
        default=None,
    )
    contact: Optional[ListType[ContactDetail]] = Field(
        description="Contact details for the publisher",
        default=None,
    )
    description: Optional[fhir.markdown] = Field(
        description="Natural language description of the test plan",
        default=None,
    )
    useContext: Optional[ListType[UsageContext]] = Field(
        description="The context that the content is intended to support",
        default=None,
    )
    jurisdiction: Optional[ListType[CodeableConcept]] = Field(
        description="Intended jurisdiction where the test plan applies (if applicable)",
        default=None,
    )
    purpose: Optional[fhir.markdown] = Field(
        description="Why this test plan is defined",
        default=None,
    )
    copyright: Optional[fhir.markdown] = Field(
        description="Use and/or publishing restrictions",
        default=None,
    )
    copyrightLabel: Optional[fhir.string] = Field(
        description="Copyright holder and year(s)",
        default=None,
    )
    category: Optional[ListType[CodeableConcept]] = Field(
        description="The category of the Test Plan - can be acceptance, unit, performance",
        default=None,
    )
    scope: Optional[ListType[Reference]] = Field(
        description="What is being tested with this Test Plan - a conformance resource, or narrative criteria, or an external reference",
        default=None,
    )
    testTools: Optional[fhir.markdown] = Field(
        description="A description of test tools to be used in the test plan - narrative for now",
        default=None,
    )
    dependency: Optional[ListType[TestPlanDependency]] = Field(
        description="The required criteria to execute the test plan - e.g. preconditions, previous tests",
        default=None,
    )
    exitCriteria: Optional[fhir.markdown] = Field(
        description="The threshold or criteria for the test plan to be considered successfully executed - narrative",
        default=None,
    )
    testCase: Optional[ListType[TestPlanTestCase]] = Field(
        description="The test cases that constitute this plan",
        default=None,
    )

    @model_validator(mode="after")
    def FHIR_cnl_0_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="name.exists() implies name.matches('^[A-Z]([A-Za-z0-9_]){1,254}$')",
            human="Name should be usable as an identifier for the module by machine processing applications such as code generation",
            key="cnl-0",
            severity="warning",
        )

    @model_validator(mode="after")
    def FHIR_cnl_1_constraint_validator(self):
        return fhir_validators.validate_element_constraint(
            self,
            elements=("url",),
            expression="exists() implies matches('^[^|# ]+$')",
            human="URL should not contain | or # - these characters make processing canonical references problematic",
            key="cnl-1",
            severity="warning",
        )
