from typing import Optional, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

from pydantic import Field

import fhircraft.fhir.resources.datatypes.R4B.primitive as fhir
from fhircraft.fhir.resources.datatypes.R4B.complex import Element, Reference

class Annotation(Element):
    """
    Text node with attribution
    """

    _type = "Annotation"

    author: Annotated[
        Optional[
            Union[
                Reference,
                fhir.string,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Individual responsible for the annotation",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        authorReference: Optional[Reference] = None
        authorString: Optional[fhir.string] = None
    time: Optional[fhir.dateTime] = Field(
        description="When the annotation was made",
        default=None,
    )
    text: fhir.markdown = Field(
        description="The annotation  - text content (as markdown)",
    )

