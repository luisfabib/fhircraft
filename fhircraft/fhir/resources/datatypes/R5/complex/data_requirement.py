from typing import List, Optional, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

from pydantic import Field, model_validator

import fhircraft.fhir.resources.validators as fhir_validators
import fhircraft.fhir.resources.datatypes.R5.primitive as fhir
from fhircraft.fhir.resources.datatypes.R5.complex import (
    Element,
    Reference,
    CodeableConcept,
    BackboneElement,
    Coding,
    Period,
    Duration,
)


class DataRequirementCodeFilter(BackboneElement):
    """
    What codes are expected
    """

    _type = "BackboneElement"

    path: Optional[fhir.string] = Field(
        description="A code-valued attribute to filter on",
        default=None,
    )
    searchParam: Optional[fhir.string] = Field(
        description="A search parameter defined on the specified type",
        default=None,
    )
    valueSet: Optional[fhir.canonical] = Field(
        description="The valueset for the filter",
        default=None,
    )
    code: Optional[List[Coding]] = Field(
        description="What code is expected",
        default=None,
    )


class DataRequirementDateFilter(BackboneElement):
    """
    What dates/date ranges are expected
    """

    _type = "BackboneElement"

    path: Optional[fhir.string] = Field(
        description="A date-valued attribute to filter on",
        default=None,
    )
    searchParam: Optional[fhir.string] = Field(
        description="A date-valued parameter to search on",
        default=None,
    )
    value: Annotated[
        Optional[
            Union[
                fhir.dateTime,
                Period,
                Duration,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="The value of the filter, as a dateTime",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        valueDateTime: Optional[fhir.dateTime] = None
        valuePeriod: Optional[Period] = None
        valueDuration: Optional[Duration] = None


class DataRequirementValueFilter(BackboneElement):
    """
    What values are expected
    """

    _type = "BackboneElement"

    path: Optional[fhir.string] = Field(
        description="An attribute to filter on",
        default=None,
    )
    searchParam: Optional[fhir.string] = Field(
        description="A parameter to search on",
        default=None,
    )
    value: Annotated[
        Optional[
            Union[
                fhir.dateTime,
                Period,
                Duration,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="The value of the filter, as a dateTime",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        valueDateTime: Optional[fhir.dateTime] = None
        valuePeriod: Optional[Period] = None
        valueDuration: Optional[Duration] = None


class DataRequirementSort(BackboneElement):
    """
    Order of the results
    """

    _type = "BackboneElement"

    path: fhir.string = Field(
        description="The name of the attribute to perform the sort",
    )
    direction: fhir.code = Field(
        description="The direction of the sort, ascending or descending",
    )


class DataRequirement(Element):
    """
    Describes a required data item
    """

    _type = "DataRequirement"

    type: fhir.code = Field(
        description="The type of the required data",
    )
    profile: Optional[List[fhir.canonical]] = Field(
        description="The profile of the required data",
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
    mustSupport: Optional[List[fhir.string]] = Field(
        description="Indicates specific structure elements that are referenced by the knowledge module",
        default=None,
    )
    codeFilter: Optional[List[DataRequirementCodeFilter]] = Field(
        description="What codes are expected",
        default=None,
    )
    dateFilter: Optional[List[DataRequirementDateFilter]] = Field(
        description="What dates/date ranges are expected",
        default=None,
    )
    valueFilter: Optional[List[DataRequirementValueFilter]] = Field(
        description="What values are expected",
        default=None,
    )
    limit: Optional[fhir.positiveInt] = Field(
        description="Number of results",
        default=None,
    )
    sort: Optional[List[DataRequirementSort]] = Field(
        description="Order of the results",
        default=None,
    )

    @model_validator(mode="after")
    def FHIR_drq_1_constraint_validator(self):
        return fhir_validators.validate_element_constraint(
            self,
            elements=("codeFilter",),
            expression="path.exists() xor searchParam.exists()",
            human="Either a path or a searchParam must be provided, but not both",
            key="drq-1",
            severity="error",
        )

    @model_validator(mode="after")
    def FHIR_drq_2_constraint_validator(self):
        return fhir_validators.validate_element_constraint(
            self,
            elements=("dateFilter",),
            expression="path.exists() xor searchParam.exists()",
            human="Either a path or a searchParam must be provided, but not both",
            key="drq-2",
            severity="error",
        )

