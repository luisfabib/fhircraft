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
    Coding,
    ContactDetail,
    UsageContext,
    BackboneElement,
)
from .resource import Resource
from .domain_resource import DomainResource


class CompartmentDefinitionResource(BackboneElement):
    """
    Information about how a resource is related to the compartment.
    """

    code: fhir.code = Field(
        description="Name of resource type",
    )
    param: Optional[ListType[fhir.string]] = Field(
        description="Search Parameter Name, or chained parameters",
        default=None,
    )
    documentation: Optional[fhir.string] = Field(
        description="Additional documentation about the resource and compartment",
        default=None,
    )
    startParam: Optional[fhir.uri] = Field(
        description="Search Param for interpreting $everything.start",
        default=None,
    )
    endParam: Optional[fhir.uri] = Field(
        description="Search Param for interpreting $everything.end",
        default=None,
    )


class CompartmentDefinition(DomainResource):
    """
    A compartment definition that defines how resources are accessed on a server.
    """

    _abstract = False
    _type = "CompartmentDefinition"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/CompartmentDefinition"

    url: fhir.uri = Field(
        description="canonical identifier for this compartment definition, represented as a URI (globally unique)",
    )
    version: Optional[fhir.string] = Field(
        description="Business version of the compartment definition",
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
    name: fhir.string = Field(
        description="Name for this compartment definition (computer friendly)",
    )
    title: Optional[fhir.string] = Field(
        description="Name for this compartment definition (human friendly)",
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
        description="Natural language description of the compartment definition",
        default=None,
    )
    useContext: Optional[ListType[UsageContext]] = Field(
        description="The context that the content is intended to support",
        default=None,
    )
    purpose: Optional[fhir.markdown] = Field(
        description="Why this compartment definition is defined",
        default=None,
    )
    code: fhir.code = Field(
        description="Patient | Encounter | RelatedPerson | Practitioner | Device | EpisodeOfCare",
    )
    search: fhir.boolean = Field(
        description="Whether the search syntax is supported",
    )
    resource: Optional[ListType[CompartmentDefinitionResource]] = Field(
        description="How a resource is related to the compartment",
        default=None,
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

    @model_validator(mode="after")
    def FHIR_cnl_0_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="name.exists() implies name.matches('^[A-Z]([A-Za-z0-9_]){1,254}$')",
            human="Name should be usable as an identifier for the module by machine processing applications such as code generation",
            key="cnl-0",
            severity="warning",
        )
