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
    Timing,
    Period,
    CodeableConcept,
    Annotation,
)
from .resource import Resource
from .domain_resource import DomainResource

class DeviceUseStatement(DomainResource):
    """
    A record of a device being used by a patient where the record is the result of a report from the patient or another clinician.
    """

    _abstract = False
    _type = "DeviceUseStatement"
    _canonical_url = "http://hl7.org/fhir/StructureDefinition/DeviceUseStatement"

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
        description="External identifier for this record",
        default=None,
    )
    basedOn: Optional[ListType[Reference]] = Field(
        description="Fulfills plan, proposal or order",
        default=None,
    )
    status: fhir.code = Field(
        description="active | completed | entered-in-error +",
    )
    subject: Reference = Field(
        description="Patient using device",
    )
    derivedFrom: Optional[ListType[Reference]] = Field(
        description="Supporting information",
        default=None,
    )
    timing: Annotated[
        Optional[
            Union[
                Timing,
                Period,
                fhir.dateTime,
            ]
        ],
        TypeChoice(),
    ] = Field(
        description="How often  the device was used",
        default=None,
        init=False,
    )
    if TYPE_CHECKING:
        timingTiming: Optional[Timing] = None
        timingPeriod: Optional[Period] = None
        timingDateTime: Optional[fhir.dateTime] = None
    recordedOn: Optional[fhir.dateTime] = Field(
        description="When statement was recorded",
        default=None,
    )
    source: Optional[Reference] = Field(
        description="Who made the statement",
        default=None,
    )
    device: Reference = Field(
        description="Reference to device used",
    )
    reasonCode: Optional[ListType[CodeableConcept]] = Field(
        description="Why device was used",
        default=None,
    )
    reasonReference: Optional[ListType[Reference]] = Field(
        description="Why was DeviceUseStatement performed?",
        default=None,
    )
    bodySite: Optional[CodeableConcept] = Field(
        description="Target body site",
        default=None,
    )
    note: Optional[ListType[Annotation]] = Field(
        description="Addition details (comments, instructions)",
        default=None,
    )

