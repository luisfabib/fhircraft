import math
import re
from decimal import Decimal as PythonDecimal
from typing import Annotated, Optional
from pydantic import BeforeValidator, Field, field_validator

from fhircraft.fhir.resources.base import DecimalBase
from fhircraft.fhir.resources.datatypes.R5.complex.primitive_type import PrimitiveType

_DECIMAL_PATTERN = r"^-?(0|[1-9][0-9]*)(\.[0-9]+)?([eE][+-]?[0-9]+)?$"


class Decimal(PrimitiveType, DecimalBase):
    """A rational number."""

    _canonical_url = "http://hl7.org/fhir/StructureDefinition/decimal"
    _type = "decimal"
    _kind = "primitive-type"

    value: Optional[PythonDecimal] = Field(
        default=None,
        description="The actual value",
    )

    @field_validator("value", mode="before")
    @classmethod
    def _parse_decimal(cls, v):
        if isinstance(v, bool):
            raise ValueError(f"Invalid decimal value: {v!r}")
        if isinstance(v, str):
            if not re.match(_DECIMAL_PATTERN, v):
                raise ValueError(f"Invalid decimal string: {v!r}")
            return PythonDecimal(v)
        if isinstance(v, float):
            if not math.isfinite(v):
                raise ValueError(f"Invalid decimal value: {v!r}")
            # The shortest representation (0.1, not 0.1000000000000000055511151231257827)
            return PythonDecimal(repr(v))
        if isinstance(v, PythonDecimal) and not v.is_finite():
            raise ValueError(f"Invalid decimal value: {v!r}")
        return v


decimal = Annotated[
    PythonDecimal | float | Decimal, BeforeValidator(Decimal.model_validate)
]
