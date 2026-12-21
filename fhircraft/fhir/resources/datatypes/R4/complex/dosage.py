from typing import List, Optional, TYPE_CHECKING, Annotated, Union
from fhircraft.fhir.resources.base import TypeChoice

from pydantic import Field

import fhircraft.fhir.resources.datatypes.R4.primitive as fhir
from fhircraft.fhir.resources.base import FHIRBaseModel

from .codeable_concept import CodeableConcept
from .element import Element
from .backbone_element import BackboneElement
from .simple_quantity import SimpleQuantity
from .range import Range
from .ratio import Ratio
from .timing import Timing

class DosageDoseAndRate(BackboneElement):
    """
    Amount of medication administered
    """

    _type = "BackboneElement"

    type: Optional[CodeableConcept] = Field(
        description="The kind of dose or rate specified",
        default=None,
    )
    dose: Annotated[
        Optional[
            Union[
                Range,
                SimpleQuantity,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Amount of medication per dose",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        doseRange: Optional[Range] = None
        doseQuantity: Optional[SimpleQuantity] = None
    rate: Annotated[
        Optional[
            Union[
                Ratio,
                Range,
                SimpleQuantity,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="Amount of medication per unit of time",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        rateRatio: Optional[Ratio] = None
        rateRange: Optional[Range] = None
        rateQuantity: Optional[SimpleQuantity] = None

class Dosage(BackboneElement):
    """
    How the medication is/was taken or should be taken
    """

    _type = "BackboneElement"

    sequence: Optional[fhir.integer] = Field(
        description="The order of the dosage instructions",
        default=None,
    )
    text: Optional[fhir.string] = Field(
        description="Free text dosage instructions e.g. SIG",
        default=None,
    )
    additionalInstruction: Optional[List[CodeableConcept]] = Field(
        description='Supplemental instruction or warnings to the patient - e.g. "with meals", "may cause drowsiness"',
        default=None,
    )
    patientInstruction: Optional[fhir.string] = Field(
        description="Patient or consumer oriented instructions",
        default=None,
    )
    timing: Optional[Timing] = Field(
        description="When medication should be administered",
        default=None,
    )
    asNeeded: Annotated[
        Optional[
            Union[
                fhir.boolean,
                CodeableConcept,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description='Take "as needed" (for x)',
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        asNeededBoolean: Optional[fhir.boolean] = None
        asNeededCodeableConcept: Optional[CodeableConcept] = None
    site: Optional[CodeableConcept] = Field(
        description="Body site to administer to",
        default=None,
    )
    route: Optional[CodeableConcept] = Field(
        description="How drug should enter body",
        default=None,
    )
    method: Optional[CodeableConcept] = Field(
        description="Technique for administering medication",
        default=None,
    )
    doseAndRate: Optional[List[DosageDoseAndRate]] = Field(
        description="Amount of medication administered",
        default=None,
    )
    maxDosePerPeriod: Optional[Ratio] = Field(
        description="Upper limit on medication per unit of time",
        default=None,
    )
    maxDosePerAdministration: Optional[SimpleQuantity] = Field(
        description="Upper limit on medication per administration",
        default=None,
    )
    maxDosePerLifetime: Optional[SimpleQuantity] = Field(
        description="Upper limit on medication per lifetime of the patient",
        default=None,
    )

