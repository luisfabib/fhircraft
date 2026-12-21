from typing import Optional, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

from pydantic import Field

import fhircraft.fhir.resources.datatypes.R4B.primitive as fhir
from fhircraft.fhir.resources.datatypes.R4B.complex import (
    BackboneElement,
    CodeableConcept,
    Range,
)

class Population(BackboneElement):
    """
    A definition of a set of people that apply to some clinically related context, for example people contraindicated for a certain medication
    """

    _type = "Population"

    age: Annotated[
        Optional[
            Union[
                Range,
                CodeableConcept,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="The age of the specific population",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        ageRange: Optional[Range] = None
        ageCodeableConcept: Optional[CodeableConcept] = None
    gender: Optional[CodeableConcept] = Field(
        description="The gender of the specific population",
        default=None,
    )
    race: Optional[CodeableConcept] = Field(
        description="Race of the specific population",
        default=None,
    )
    physiologicalCondition: Optional[CodeableConcept] = Field(
        description="The existing physiological conditions of the specific population to which this applies",
        default=None,
    )

