from typing import List, Optional, TYPE_CHECKING, Annotated, Union
from fhircraft.fhir.resources.base import TypeChoice

from pydantic import Field

import fhircraft.fhir.resources.datatypes.R4.primitive as fhir
from fhircraft.fhir.resources.base import FHIRBaseModel
from fhircraft.fhir.resources.datatypes.R4.complex import Element, Reference

class Annotation(Element):
    """
    Text node with attribution
    """

    _type = "Annotation"

    author: Annotated[
        Optional[
            Union[
                "Reference",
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
        authorReference: Optional["Reference"] = None
        authorString: Optional[fhir.string] = None
    time: Optional[fhir.dateTime] = Field(
        description="When the annotation was made",
        default=None,
    )
    text: fhir.markdown = Field(
        description="The annotation  - text content (as markdown)",
    )

