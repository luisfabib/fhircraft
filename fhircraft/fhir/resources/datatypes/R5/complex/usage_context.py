from typing import List, Optional, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

from pydantic import Field

import fhircraft.fhir.resources.datatypes.R5.primitive as fhir
from fhircraft.fhir.resources.datatypes.R5.complex import (
    DataType,
    Coding,
    CodeableConcept,
    Quantity,
    Range,
    Reference,
)


class UsageContext(DataType):
    """
    Describes the context of use for a conformance or knowledge resource
    """

    _type = "UsageContext"

    code: Coding = Field(
        description="Type of context being specified",
    )
    value: Annotated[
        Optional[
            Union[
                CodeableConcept,
                Quantity,
                Range,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Value that defines the context",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        valueCodeableConcept: Optional[CodeableConcept] = None
        valueQuantity: Optional[Quantity] = None
        valueRange: Optional[Range] = None
        valueReference: Optional[Reference] = None

