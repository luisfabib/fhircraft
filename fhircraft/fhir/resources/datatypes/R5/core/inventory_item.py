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
    CodeableConcept,
    BackboneElement,
    Coding,
    Reference,
    Quantity,
    Ratio,
    Range,
    Annotation,
    Address,
    Duration,
)
from .resource import Resource
from .domain_resource import DomainResource


class InventoryItemName(BackboneElement):
    """
    The item name(s) - the brand name, or common name, functional name, generic name.
    """

    nameType: Coding = Field(
        description="The type of name e.g. \u0027brand-name\u0027, \u0027functional-name\u0027, \u0027common-name\u0027",
    )
    language: fhir.code = Field(
        description="The language used to express the item name",
    )

    name: fhir.string = Field(
        description="The name or designation of the item",
    )


class InventoryItemResponsibleOrganization(BackboneElement):
    """
    Organization(s) responsible for the product.
    """

    role: CodeableConcept = Field(
        description="The role of the organization e.g. manufacturer, distributor, or other",
    )
    organization: Reference = Field(
        description="An organization that is associated with the item",
    )


class InventoryItemDescription(BackboneElement):
    """
    The descriptive characteristics of the inventory item.
    """

    language: Optional[fhir.code] = Field(
        description="The language that is used in the item description",
        default=None,
    )

    description: Optional[fhir.string] = Field(
        description="Textual description of the item",
        default=None,
    )


class InventoryItemAssociation(BackboneElement):
    """
    Association with other items or products.
    """

    associationType: CodeableConcept = Field(
        description="The type of association between the device and the other item",
    )
    relatedItem: Reference = Field(
        description="The related item or product",
    )
    quantity: Ratio = Field(
        description="The quantity of the product in this product",
    )


class InventoryItemCharacteristic(BackboneElement):
    """
    The descriptive or identifying characteristics of the item.
    """

    characteristicType: CodeableConcept = Field(
        description="The characteristic that is being defined",
    )
    value: Annotated[
        Optional[
            Union[
                fhir.string,
                fhir.integer,
                fhir.decimal,
                fhir.boolean,
                fhir.url,
                fhir.dateTime,
                Quantity,
                Range,
                Ratio,
                Annotation,
                Address,
                Duration,
                CodeableConcept,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="The value of the attribute",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        valueString: Optional[fhir.string] = None
        valueInteger: Optional[fhir.integer] = None
        valueDecimal: Optional[fhir.decimal] = None
        valueBoolean: Optional[fhir.boolean] = None
        valueUrl: Optional[fhir.url] = None
        valueDateTime: Optional[fhir.dateTime] = None
        valueQuantity: Optional[Quantity] = None
        valueRange: Optional[Range] = None
        valueRatio: Optional[Ratio] = None
        valueAnnotation: Optional[Annotation] = None
        valueAddress: Optional[Address] = None
        valueDuration: Optional[Duration] = None
        valueCodeableConcept: Optional[CodeableConcept] = None


class InventoryItemInstance(BackboneElement):
    """
    Instances or occurrences of the product.
    """

    identifier: Optional[ListType[Identifier]] = Field(
        description="The identifier for the physical instance, typically a serial number",
        default=None,
    )
    lotNumber: Optional[fhir.string] = Field(
        description="The lot or batch number of the item",
        default=None,
    )
    expiry: Optional[fhir.dateTime] = Field(
        description="The expiry date or date and time for the product",
        default=None,
    )
    subject: Optional[Reference] = Field(
        description="The subject that the item is associated with",
        default=None,
    )
    location: Optional[Reference] = Field(
        description="The location that the item is associated with",
        default=None,
    )


class InventoryItem(DomainResource):
    """
    functional description of an inventory item used in inventory and supply-related workflows.
    """

    _abstract = False
    _type = "InventoryItem"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/InventoryItem"

    identifier: Optional[ListType[Identifier]] = Field(
        description="Business identifier for the inventory item",
        default=None,
    )
    status: fhir.code = Field(
        description="active | inactive | entered-in-error | unknown",
    )
    category: Optional[ListType[CodeableConcept]] = Field(
        description="Category or class of the item",
        default=None,
    )
    code: Optional[ListType[CodeableConcept]] = Field(
        description="code designating the specific type of item",
        default=None,
    )
    name: Optional[ListType[InventoryItemName]] = Field(
        description="The item name(s) - the brand name, or common name, functional name, generic name or others",
        default=None,
    )
    responsibleOrganization: Optional[
        ListType[InventoryItemResponsibleOrganization]
    ] = Field(
        description="Organization(s) responsible for the product",
        default=None,
    )
    description: Optional[InventoryItemDescription] = Field(
        description="Descriptive characteristics of the item",
        default=None,
    )
    inventoryStatus: Optional[ListType[CodeableConcept]] = Field(
        description="The usage status like recalled, in use, discarded",
        default=None,
    )
    baseUnit: Optional[CodeableConcept] = Field(
        description="The base unit of measure - the unit in which the product is used or counted",
        default=None,
    )
    netContent: Optional[Quantity] = Field(
        description="Net content or amount present in the item",
        default=None,
    )
    association: Optional[ListType[InventoryItemAssociation]] = Field(
        description="Association with other items or products",
        default=None,
    )
    characteristic: Optional[ListType[InventoryItemCharacteristic]] = Field(
        description="Characteristic of the item",
        default=None,
    )
    instance: Optional[InventoryItemInstance] = Field(
        description="Instances or occurrences of the product",
        default=None,
    )
    productReference: Optional[Reference] = Field(
        description="Link to a product resource used in clinical workflows",
        default=None,
    )
