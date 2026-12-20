import fhircraft.fhir.resources.validators as fhir_validators
from pydantic import Field, model_validator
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
    CodeableReference,
    Ratio,
    RatioRange,
)
from .resource import Resource
from .domain_resource import DomainResource


class IngredientManufacturer(BackboneElement):
    """
    The organization(s) that manufacture this ingredient. Can be used to indicate:         1) Organizations we are aware of that manufacture this ingredient         2) Specific Manufacturer(s) currently being used         3) Set of organisations allowed to manufacture this ingredient for this product         Users must be clear on the application of context relevant to their use case.
    """

    role: Optional[fhir.code] = Field(
        description="allowed | possible | actual",
        default=None,
    )
    manufacturer: Reference = Field(
        description="An organization that manufactures this ingredient",
    )


class IngredientSubstanceStrengthReferenceStrength(BackboneElement):
    """
    Strength expressed in terms of a reference substance. For when the ingredient strength is additionally expressed as equivalent to the strength of some other closely related substance (e.g. salt vs. base). Reference strength represents the strength (quantitative composition) of the active moiety of the active substance. There are situations when the active substance and active moiety are different, therefore both a strength and a reference strength are needed.
    """

    substance: Optional[CodeableReference] = Field(
        description="Relevant reference substance",
        default=None,
    )
    strength: Annotated[
        Optional[
            Union[
                Ratio,
                RatioRange,
            ]
        ],
        TypeChoice(required=True),
    ] = Field(
        description="Strength expressed in terms of a reference substance",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        strengthRatio: Optional[Ratio] = None
        strengthRatioRange: Optional[RatioRange] = None
    measurementPoint: Optional[fhir.string] = Field(
        description="When strength is measured at a particular point or distance",
        default=None,
    )
    country: Optional[ListType[CodeableConcept]] = Field(
        description="Where the strength range applies",
        default=None,
    )


class IngredientSubstanceStrength(BackboneElement):
    """
    The quantity of substance in the unit of presentation, or in the volume (or mass) of the single pharmaceutical product or manufactured item. The allowed repetitions do not represent different strengths, but are different representations - mathematically equivalent - of a single strength.
    """

    presentation: Annotated[
        Optional[
            Union[
                Ratio,
                RatioRange,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="The quantity of substance in the unit of presentation",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        presentationRatio: Optional[Ratio] = None
        presentationRatioRange: Optional[RatioRange] = None
    textPresentation: Optional[fhir.string] = Field(
        description="Text of either the whole presentation strength or a part of it (rest being in Strength.presentation as a ratio)",
        default=None,
    )
    concentration: Annotated[
        Optional[
            Union[
                Ratio,
                RatioRange,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="The strength per unitary volume (or mass)",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        concentrationRatio: Optional[Ratio] = None
        concentrationRatioRange: Optional[RatioRange] = None
    textConcentration: Optional[fhir.string] = Field(
        description="Text of either the whole concentration strength or a part of it (rest being in Strength.concentration as a ratio)",
        default=None,
    )
    measurementPoint: Optional[fhir.string] = Field(
        description="When strength is measured at a particular point or distance",
        default=None,
    )
    country: Optional[ListType[CodeableConcept]] = Field(
        description="Where the strength range applies",
        default=None,
    )
    referenceStrength: Optional[
        ListType[IngredientSubstanceStrengthReferenceStrength]
    ] = Field(
        description="Strength expressed in terms of a reference substance",
        default=None,
    )


class IngredientSubstance(BackboneElement):
    """
    The substance that comprises this ingredient.
    """

    code: CodeableReference = Field(
        description="A code or full resource that represents the ingredient substance",
    )
    strength: Optional[ListType[IngredientSubstanceStrength]] = Field(
        description="The quantity of substance, per presentation, or per volume or mass, and type of quantity",
        default=None,
    )


class Ingredient(DomainResource):
    """
    An ingredient of a manufactured item or pharmaceutical product.
    """

    _abstract = False
    _type = "Ingredient"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/Ingredient"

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
    identifier: Optional[Identifier] = Field(
        description="An identifier or code by which the ingredient can be referenced",
        default=None,
    )
    status: fhir.code = Field(
        description="draft | active | retired | unknown",
    )
    for_: Optional[ListType[Reference]] = Field(
        description="The product which this ingredient is a constituent part of",
        default=None,
        alias="for",
    )
    role: CodeableConcept = Field(
        description="Purpose of the ingredient within the product, e.g. active, inactive",
    )
    function: Optional[ListType[CodeableConcept]] = Field(
        description="Precise action within the drug product, e.g. antioxidant, alkalizing agent",
        default=None,
    )
    allergenicIndicator: Optional[fhir.boolean] = Field(
        description="If the ingredient is a known or suspected allergen",
        default=None,
    )
    manufacturer: Optional[ListType[IngredientManufacturer]] = Field(
        description="An organization that manufactures this ingredient",
        default=None,
    )
    substance: IngredientSubstance = Field(
        description="The substance that comprises this ingredient",
    )

    @model_validator(mode="after")
    def FHIR_ing_1_constraint_validator(self):
        return fhir_validators.validate_model_constraint(
            self,
            expression="(Ingredient.allergenicIndicator.where(value='true').count() + Ingredient.substance.code.reference.count())  < 2",
            human="If an ingredient is noted as an allergen (allergenicIndicator) then its substance should be a code. If the substance is a SubstanceDefinition, then the allegen information should be documented in that resource",
            key="ing-1",
            severity="error",
        )
