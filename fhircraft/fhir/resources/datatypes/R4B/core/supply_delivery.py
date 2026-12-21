from pydantic import Field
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
    Reference,
    CodeableConcept,
    BackboneElement,
    Quantity,
    Period,
    Timing,
)
from .resource import Resource
from .domain_resource import DomainResource

class SupplyDeliverySuppliedItem(BackboneElement):
    """
    The item that is being delivered or has been supplied.
    """

    quantity: Optional[Quantity] = Field(
        description="Amount dispensed",
        default=None,
    )
    item: Annotated[
        Optional[
            Union[
                CodeableConcept,
                Reference,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Medication, Substance, or Device supplied",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        itemCodeableConcept: Optional[CodeableConcept] = None
        itemReference: Optional[Reference] = None

class SupplyDelivery(DomainResource):
    """
    Record of delivery of what is supplied.
    """

    _abstract = False
    _type = "SupplyDelivery"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/SupplyDelivery"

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
    identifier: Optional[ListType[Identifier]] = Field(
        description="External identifier",
        default=None,
    )
    basedOn: Optional[ListType[Reference]] = Field(
        description="Fulfills plan, proposal or order",
        default=None,
    )
    partOf: Optional[ListType[Reference]] = Field(
        description="Part of referenced event",
        default=None,
    )
    status: Optional[fhir.code] = Field(
        description="in-progress | completed | abandoned | entered-in-error",
        default=None,
    )
    patient: Optional[Reference] = Field(
        description="Patient for whom the item is supplied",
        default=None,
    )
    type: Optional[CodeableConcept] = Field(
        description="Category of dispense event",
        default=None,
    )
    suppliedItem: Optional[SupplyDeliverySuppliedItem] = Field(
        description="The item that is delivered or supplied",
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
        description="When event occurred",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        occurrenceDateTime: Optional[fhir.dateTime] = None
        occurrencePeriod: Optional[Period] = None
        occurrenceTiming: Optional[Timing] = None
    supplier: Optional[Reference] = Field(
        description="Dispenser",
        default=None,
    )
    destination: Optional[Reference] = Field(
        description="Where the Supply was sent",
        default=None,
    )
    receiver: Optional[ListType[Reference]] = Field(
        description="Who collected the Supply",
        default=None,
    )

