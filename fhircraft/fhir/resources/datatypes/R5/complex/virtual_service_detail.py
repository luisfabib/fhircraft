from typing import List, Optional, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

from pydantic import Field

import fhircraft.fhir.resources.datatypes.R5.primitive as fhir
from fhircraft.fhir.resources.datatypes.R5.complex import (
    DataType,
    Element,
    ExtendedContactDetail,
    Coding,
    ContactPoint,
)

class VirtualServiceDetail(DataType):
    """
    Virtual Service Contact Details
    """

    _type = "VirtualServiceDetail"

    channelType: Optional[Coding] = Field(
        description="Channel Type",
        default=None,
    )
    address: Annotated[
        Optional[
            Union[
                fhir.url,
                fhir.string,
                ContactPoint,
                "ExtendedContactDetail",
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Contact address/number",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        addressUrl: Optional[fhir.url] = None
        addressString: Optional[fhir.string] = None
        addressContactPoint: Optional[ContactPoint] = None
        addressExtendedContactDetail: Optional["ExtendedContactDetail"] = None
    additionalInfo: Optional[List[fhir.url]] = Field(
        description="Address to see alternative connection details",
        default=None,
    )
    maxParticipants: Optional[fhir.positiveInt] = Field(
        description="Maximum number of participants supported by the virtual service",
        default=None,
    )
    sessionKey: Optional[fhir.string] = Field(
        description="Session Key required by the virtual service",
        default=None,
    )

