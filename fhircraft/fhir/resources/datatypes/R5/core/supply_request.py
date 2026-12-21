from pydantic import Field
from typing import Optional, List as ListType, Annotated, Union, TYPE_CHECKING
from fhircraft.fhir.resources.base import TypeChoice

NoneType = type(None)



import fhircraft.fhir.resources.datatypes.R5.primitive as fhir
from fhircraft.fhir.resources.datatypes.R5.complex import (
    Element,
    Meta,
    Narrative,
    Extension,
    Identifier,
    Reference,
    CodeableConcept,
    CodeableReference,
    Quantity,
    BackboneElement,
    Range,
    Period,
    Timing,
)
from .resource import Resource
from .domain_resource import DomainResource


class SupplyRequestParameter(BackboneElement):
    """
    Specific parameters for the ordered item.  For example, the size of the indicated item.
    """

    code: Optional[CodeableConcept] = Field(
        description="Item detail",
        default=None,
    )
    value: Annotated[
        Optional[
            Union[
                CodeableConcept,
                Quantity,
                Range,
                fhir.boolean,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Value of detail",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        valueCodeableConcept: Optional[CodeableConcept] = None
        valueQuantity: Optional[Quantity] = None
        valueRange: Optional[Range] = None
        valueBoolean: Optional[fhir.boolean] = None


class SupplyRequest(DomainResource):
    """
    A record of a non-patient specific request for a medication, substance, device, certain types of biologically derived product, and nutrition product used in the healthcare setting.
    """

    _abstract = False
    _type = "SupplyRequest"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/SupplyRequest"

    identifier: Optional[ListType[Identifier]] = Field(
        description="Business Identifier for SupplyRequest",
        default=None,
    )
    status: Optional[fhir.code] = Field(
        description="draft | active | suspended +",
        default=None,
    )
    basedOn: Optional[ListType[Reference]] = Field(
        description="What other request is fulfilled by this supply request",
        default=None,
    )
    category: Optional[CodeableConcept] = Field(
        description="The kind of supply (central, non-stock, etc.)",
        default=None,
    )
    priority: Optional[fhir.code] = Field(
        description="routine | urgent | asap | stat",
        default=None,
    )
    deliverFor: Optional[Reference] = Field(
        description="The patient for who the supply request is for",
        default=None,
    )
    item: CodeableReference = Field(
        description="Medication, Substance, or Device requested to be supplied",
    )
    quantity: Quantity = Field(
        description="The requested amount of the item indicated",
    )
    parameter: Optional[ListType[SupplyRequestParameter]] = Field(
        description="Ordered item details",
        default=None,
    )
    occurrence: Annotated[
        Optional[
            Union[
                fhir.dateTime,
                Period,
                Timing,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="When the request should be fulfilled",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        occurrenceDateTime: Optional[fhir.dateTime] = None
        occurrencePeriod: Optional[Period] = None
        occurrenceTiming: Optional[Timing] = None
    authoredOn: Optional[fhir.dateTime] = Field(
        description="When the request was made",
        default=None,
    )
    requester: Optional[Reference] = Field(
        description="Individual making the request",
        default=None,
    )
    supplier: Optional[ListType[Reference]] = Field(
        description="Who is intended to fulfill the request",
        default=None,
    )
    reason: Optional[ListType[CodeableReference]] = Field(
        description="The reason why the supply item was requested",
        default=None,
    )
    deliverFrom: Optional[Reference] = Field(
        description="The origin of the supply",
        default=None,
    )
    deliverTo: Optional[Reference] = Field(
        description="The destination of the supply",
        default=None,
    )

