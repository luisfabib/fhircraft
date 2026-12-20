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
    CodeableConcept,
    Reference,
    Ratio,
    BackboneElement,
)
from .resource import Resource
from .domain_resource import DomainResource


class MedicationIngredient(BackboneElement):
    """
    Identifies a particular constituent of interest in the product.
    """

    item: Annotated[
        Optional[
            Union[
                CodeableConcept,
                Reference,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="The actual ingredient or content",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        itemCodeableConcept: Optional[CodeableConcept] = None
        itemReference: Optional[Reference] = None
    isActive: Optional[fhir.boolean] = Field(
        description="Active ingredient indicator",
        default=None,
    )
    strength: Optional[Ratio] = Field(
        description="Quantity of ingredient present",
        default=None,
    )


class MedicationBatch(BackboneElement):
    """
    Information that only applies to packages (not products).
    """

    lotNumber: Optional[fhir.string] = Field(
        description="Identifier assigned to batch",
        default=None,
    )
    expirationDate: Optional[fhir.dateTime] = Field(
        description="When batch will expire",
        default=None,
    )


class Medication(DomainResource):
    """
    This resource is primarily used for the identification and definition of a medication for the purposes of prescribing, dispensing, and administering a medication as well as for making statements about medication use.
    """

    _abstract = False
    _type = "Medication"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/Medication"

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
        description="Business identifier for this medication",
        default=None,
    )
    code: Optional[CodeableConcept] = Field(
        description="Codes that identify this medication",
        default=None,
    )
    status: Optional[fhir.code] = Field(
        description="active | inactive | entered-in-error",
        default=None,
    )
    manufacturer: Optional[Reference] = Field(
        description="Manufacturer of the item",
        default=None,
    )
    form: Optional[CodeableConcept] = Field(
        description="powder | tablets | capsule +",
        default=None,
    )
    amount: Optional[Ratio] = Field(
        description="Amount of drug in package",
        default=None,
    )
    ingredient: Optional[ListType[MedicationIngredient]] = Field(
        description="Active or inactive ingredient",
        default=None,
    )
    batch: Optional[MedicationBatch] = Field(
        description="Details about packaged medications",
        default=None,
    )
