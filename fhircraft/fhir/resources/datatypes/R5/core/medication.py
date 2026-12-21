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
    Reference,
    Quantity,
    BackboneElement,
    CodeableReference,
    Ratio,
)
from .resource import Resource
from .domain_resource import DomainResource


class MedicationIngredient(BackboneElement):
    """
    Identifies a particular constituent of interest in the product.
    """

    item: CodeableReference = Field(
        description="The ingredient (substance or medication) that the ingredient.strength relates to",
    )
    isActive: Optional[fhir.boolean] = Field(
        description="Active ingredient indicator",
        default=None,
    )
    strength: Annotated[
        Optional[
            Union[
                Ratio,
                CodeableConcept,
                Quantity,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Quantity of ingredient present",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        strengthRatio: Optional[Ratio] = None
        strengthCodeableConcept: Optional[CodeableConcept] = None
        strengthQuantity: Optional[Quantity] = None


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
    This resource is primarily used for the identification and definition of a medication, including ingredients, for the purposes of prescribing, dispensing, and administering a medication as well as for making statements about medication use.
    """

    _abstract = False
    _type = "Medication"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/Medication"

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
    marketingAuthorizationHolder: Optional[Reference] = Field(
        description="Organization that has authorization to market medication",
        default=None,
    )
    doseForm: Optional[CodeableConcept] = Field(
        description="powder | tablets | capsule +",
        default=None,
    )
    totalVolume: Optional[Quantity] = Field(
        description="When the specified product code does not infer a package size, this is the specific amount of drug in the product",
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
    definition: Optional[Reference] = Field(
        description="Knowledge about this medication",
        default=None,
    )
