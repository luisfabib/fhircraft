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
    Coding,
    CodeableConcept,
    Reference,
    Identifier,
    BackboneElement,
    Period,
    Range,
    Quantity,
    Ratio,
    Attachment,
)
from .resource import Resource
from .domain_resource import DomainResource


class BiologicallyDerivedProductCollection(BackboneElement):
    """
    How this product was collected.
    """

    collector: Optional[Reference] = Field(
        description="Individual performing collection",
        default=None,
    )
    source: Optional[Reference] = Field(
        description="The patient who underwent the medical procedure to collect the product or the organization that facilitated the collection",
        default=None,
    )
    collected: Annotated[
        Optional[
            Union[
                fhir.dateTime,
                Period,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="time of product collection",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        collectedDateTime: Optional[fhir.dateTime] = None
        collectedPeriod: Optional[Period] = None


class BiologicallyDerivedProductProperty(BackboneElement):
    """
    A property that is specific to this BiologicallyDerviedProduct instance.
    """

    type: CodeableConcept = Field(
        description="code that specifies the property",
    )
    value: Annotated[
        Optional[
            Union[
                fhir.boolean,
                fhir.integer,
                CodeableConcept,
                Period,
                Quantity,
                Range,
                Ratio,
                fhir.string,
                Attachment,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="Property values",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        valueBoolean: Optional[fhir.boolean] = None
        valueInteger: Optional[fhir.integer] = None
        valueCodeableConcept: Optional[CodeableConcept] = None
        valuePeriod: Optional[Period] = None
        valueQuantity: Optional[Quantity] = None
        valueRange: Optional[Range] = None
        valueRatio: Optional[Ratio] = None
        valueString: Optional[fhir.string] = None
        valueAttachment: Optional[Attachment] = None


class BiologicallyDerivedProduct(DomainResource):
    """
    A biological material originating from a biological entity intended to be transplanted or infused into another (possibly the same) biological entity.
    """

    _abstract = False
    _type = "BiologicallyDerivedProduct"
    _canonical_url = (
        "http://hl7.org/fhir/StructureDefinition/BiologicallyDerivedProduct"
    )

    productCategory: Optional[Coding] = Field(
        description="organ | tissue | fluid | cells | biologicalAgent",
        default=None,
    )
    productCode: Optional[CodeableConcept] = Field(
        description="A code that identifies the kind of this biologically derived product",
        default=None,
    )
    parent: Optional[ListType[Reference]] = Field(
        description="The parent biologically-derived product",
        default=None,
    )
    request: Optional[ListType[Reference]] = Field(
        description="Request to obtain and/or infuse this product",
        default=None,
    )
    identifier: Optional[ListType[Identifier]] = Field(
        description="Instance identifier",
        default=None,
    )
    biologicalSourceEvent: Optional[Identifier] = Field(
        description="An identifier that supports traceability to the event during which material in this product from one or more biological entities was obtained or pooled",
        default=None,
    )
    processingFacility: Optional[ListType[Reference]] = Field(
        description="Processing facilities responsible for the labeling and distribution of this biologically derived product",
        default=None,
    )
    division: Optional[fhir.string] = Field(
        description="A unique identifier for an aliquot of a product",
        default=None,
    )
    productStatus: Optional[Coding] = Field(
        description="available | unavailable",
        default=None,
    )
    expirationDate: Optional[fhir.dateTime] = Field(
        description="Date, and where relevant time, of expiration",
        default=None,
    )
    collection: Optional[BiologicallyDerivedProductCollection] = Field(
        description="How this product was collected",
        default=None,
    )
    storageTempRequirements: Optional[Range] = Field(
        description="Product storage temperature requirements",
        default=None,
    )
    property_: Optional[ListType[BiologicallyDerivedProductProperty]] = Field(
        description="A property that is specific to this BiologicallyDerviedProduct instance",
        default=None,
        alias="property",
    )
