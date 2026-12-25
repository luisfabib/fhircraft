import math
from decimal import Decimal as PythonDecimal
from typing import Any
import xml.etree.ElementTree as xml

from pydantic import (
    BaseModel,
    Field,
    SerializationInfo,
    model_serializer,
    model_validator,
)

from fhircraft.fhir.resources.base.models import FHIRBaseModel, json_number
from fhircraft.fhir.resources.base.mixins.xml import XML_NAMESPACE
from fhircraft.utils import get_all_models_from_field


class FHIRPrimitiveModel(FHIRBaseModel):
    """
    Base class for FHIR primitive types.

    FHIR primitives are represented as Pydantic models with a single `value` field that holds the actual primitive value.
    This design allows us to attach extensions to primitive values while still treating them as simple types in most contexts.
    """

    _kind = "primitive-type"

    value: Any | None = Field(default=None, description="The actual value")

    @model_serializer
    def _serialize_root_value(self) -> Any:
        if isinstance(self, FHIRPrimitiveModel):
            return self.value
        return self

    def _serialize_as_json(self, name: str) -> dict:
        serialized = dict()
        if self.value:
            serialized[name] = self.value
        if self.id or self.extension:
            serialized[f"_{name}"] = {}
            if self.id is not None:
                serialized[f"_{name}"]["id"] = self.id
            if self.extension is not None:
                serialized[f"_{name}"]["extension"] = [
                    ext.model_dump() for ext in self.extension
                ]
        return serialized

    def _serialize_as_xml(self, name: str, **kwargs) -> xml.Element:
        attributes = {}
        if self.value is not None:
            attributes["value"] = self._lexical_value()
        if getattr(self, "id", None) is not None:
            attributes["id"] = self.id
        primitive = xml.Element(f"{{{XML_NAMESPACE}}}{name}", attrib=attributes)
        for ext in self.extension or []:
            primitive.append(ext._serialize_as_xml("extension", **kwargs))
        return primitive

    @classmethod
    def _parse_xml_to_dict(cls, element: xml.Element) -> dict:
        element_name = element.tag.split("}", 1)[-1]  # Remove namespace
        # Collect extensions if present using the correct Extension type from the field
        extensions = []
        extension_field = cls.model_fields.get("extension")
        if extension_field is not None:
            extension_type = next(get_all_models_from_field(extension_field), None)
            if extension_type is not None and issubclass(extension_type, FHIRBaseModel):
                for ext_element in element.findall(f"{{{XML_NAMESPACE}}}extension"):
                    ext_result = extension_type._parse_xml_to_dict(ext_element)
                    ext_data = ext_result.get("extension")
                    if ext_data is not None:
                        extensions.append(ext_data)
        # Extract the "id" attribute if present
        elem_id = element.attrib.get("id")
        # Extract the "value" attribute if present, converting boolean strings to actual booleans
        value = element.attrib.get("value")
        if value is not None:
            # Convert boolean strings
            if value == "true":
                value = True
            elif value == "false":
                value = False

        deserialized_data = {}
        if value is not None:
            deserialized_data[element_name] = value
        if elem_id is not None or extensions:
            deserialized_data[f"_{element_name}"] = {}
        if elem_id is not None:
            deserialized_data[f"_{element_name}"]["id"] = elem_id
        if extensions:
            deserialized_data[f"_{element_name}"]["extension"] = extensions
        return deserialized_data

    @model_validator(mode="before")
    @classmethod
    def coerce_root_value(cls, data: Any) -> Any:
        if isinstance(data, FHIRPrimitiveModel):
            return {"value": data.value}
        elif data is not None and not isinstance(data, (dict, BaseModel)):
            return {"value": data}
        return data

    def __init__(self, __value: Any | None = None, **data):
        if __value is not None:
            data.setdefault("value", __value)
        super().__init__(**data)

    def __getattr__(self, name: str):
        v = self.value
        if v is None:
            raise AttributeError(f"Cannot access '{name}' because value is None")
        return getattr(v, name)

    def __getitem__(self, key):
        v = self.value
        if v is None:
            raise TypeError("Cannot index into None value")
        return v[key]

    def _operand(self, other: Any) -> Any:
        """The plain value to use for `other` in a comparison or arithmetic operation."""
        return other.value if isinstance(other, FHIRPrimitiveModel) else other

    def _lexical_value(self) -> str:
        """The value as written in FHIR XML (and, for numbers, in FHIR JSON)."""
        if isinstance(self.value, bool):
            return str(self.value).lower()
        return str(self.value)

    def __eq__(self, other: Any) -> bool:
        return self.value == self._operand(other)

    def __gt__(self, other):
        return self.value > self._operand(other)  # type: ignore

    def __rgt__(self, other):
        return self.value < self._operand(other)  # type: ignore

    def __lt__(self, other):
        return self.value < self._operand(other)  # type: ignore

    def __rlt__(self, other):
        return self.value > self._operand(other)  # type: ignore

    def __ge__(self, other):
        return self.value >= self._operand(other)  # type: ignore

    def __rge__(self, other):
        return self.value <= self._operand(other)  # type: ignore

    def __le__(self, other):
        return self.value <= self._operand(other)  # type: ignore

    def __rle__(self, other):
        return self.value >= self._operand(other)  # type: ignore

    def __add__(self, other):
        return self.value + self._operand(other)  # type: ignore

    def __radd__(self, other):
        return self._operand(other) + self.value  # type: ignore

    def __sub__(self, other):
        return self.value - self._operand(other)  # type: ignore

    def __rsub__(self, other):
        return self._operand(other) - self.value  # type: ignore

    def __mul__(self, other):
        return self.value * self._operand(other)  # type: ignore

    def __rmul__(self, other):
        return self.value * self._operand(other)  # type: ignore

    def __truediv__(self, other):
        return self.value / self._operand(other)  # type: ignore

    def __rtruediv__(self, other):
        return self._operand(other) / self.value  # type: ignore

    def __mod__(self, other):
        return self.value % self._operand(other)  # type: ignore

    def __rmod__(self, other):
        return self._operand(other) % self.value  # type: ignore

    def __floordiv__(self, other):
        return self.value // self._operand(other)  # type: ignore

    def __rfloordiv__(self, other):
        return self._operand(other) // self.value  # type: ignore

    def __neg__(self):
        return -self.value  # type: ignore

    def __pos__(self):
        return +self.value  # type: ignore

    def __abs__(self):
        return abs(self.value)  # type: ignore

    def __hash__(self) -> int:
        return hash(self.value)

    def __str__(self) -> str:
        return str(self.value) if self.value is not None else ""

    def __repr__(self) -> str:
        return repr(self.value)


class StringBase(FHIRPrimitiveModel):
    """
    A release-independent base metaclass for FHIR string types
    """

    _kind = "string"
    value: str | None = None


class BooleanBase(FHIRPrimitiveModel):
    """
    A release-independent base metaclass for FHIR boolean types
    """

    _kind = "boolean"
    value: bool | None = None


class DecimalBase(FHIRPrimitiveModel):
    """
    A release-independent base metaclass for FHIR decimal types

    The value is a `decimal.Decimal`, so the precision of the value as written
    (`1.50` has three significant digits) is kept through parsing and serialization.
    """

    _kind = "decimal"
    value: PythonDecimal | None = None

    @model_serializer
    def _serialize_root_value(self, info: SerializationInfo) -> Any:
        if self.value is None or not info.mode_is_json():
            return self.value
        return json_number(self._lexical_value(), self.value)

    def _lexical_value(self) -> str:
        value = self.value
        assert isinstance(value, PythonDecimal)
        # A non-positive exponent is written in fixed-point notation without losing
        # digits; a positive one (1E+3) only keeps its precision in scientific notation.
        # Fixed-point is limited to 28 leading zeros: it would write `1E-999999999`
        # out as a billion characters.
        _, digits, exponent = value.as_tuple()
        if isinstance(exponent, int) and 0 >= exponent >= -(len(digits) + 28):
            return format(value, "f")
        return str(value)

    def _operand(self, other: Any) -> Any:
        other = super()._operand(other)
        if isinstance(other, float) and math.isfinite(other):
            return PythonDecimal(repr(other))
        return other


class DateBase(FHIRPrimitiveModel):
    """
    A release-independent base metaclass for FHIR date types
    """

    _kind = "date"
    value: str | None = None


class DateTimeBase(FHIRPrimitiveModel):
    """
    A release-independent base metaclass for FHIR dateTime types
    """

    _kind = "dateTime"
    value: str | None = None


class TimeBase(FHIRPrimitiveModel):
    """
    A release-independent base metaclass for FHIR time types
    """

    _kind = "time"
    value: str | None = None


class InstantBase(FHIRPrimitiveModel):
    """
    A release-independent base metaclass for FHIR instant types
    """

    _kind = "instant"
    value: str | None = None


class Base64BinaryBase(FHIRPrimitiveModel):
    """
    A release-independent base metaclass for FHIR base64Binary types
    """

    _kind = "base64Binary"
    value: str | None = None


class UriBase(StringBase):
    """
    A release-independent base metaclass for FHIR uri types
    """

    _kind = "uri"


class UrlBase(UriBase):
    """
    A release-independent base metaclass for FHIR url types
    """

    _kind = "url"


class CanonicalBase(UriBase):
    """
    A release-independent base metaclass for FHIR canonical types
    """

    _kind = "canonical"


class OidBase(UriBase):
    """
    A release-independent base metaclass for FHIR oid types
    """

    _kind = "oid"


class UuidBase(UriBase):
    """
    A release-independent base metaclass for FHIR uuid types
    """

    _kind = "uuid"


class CodeBase(StringBase):
    """
    A release-independent base metaclass for FHIR code types
    """

    _kind = "code"


class IdBase(StringBase):
    """
    A release-independent base metaclass for FHIR id types
    """

    _kind = "id"


class MarkdownBase(StringBase):
    """
    A release-independent base metaclass for FHIR markdown types
    """

    _kind = "markdown"


class XhtmlBase(StringBase):
    """
    A release-independent base metaclass for FHIR xhtml types
    """

    _kind = "xhtml"


class IntegerBase(FHIRPrimitiveModel):
    """
    A release-independent base metaclass for FHIR integer types
    """

    _kind = "integer"
    value: int | None = None


class PositiveIntBase(IntegerBase):
    """
    A release-independent base metaclass for FHIR positiveInt types
    """

    _kind = "positiveInt"


class UnsignedIntBase(IntegerBase):
    """
    A release-independent base metaclass for FHIR unsignedInt types
    """

    _kind = "unsignedInt"


class Integer64Base(IntegerBase):
    """
    A release-independent base metaclass for FHIR integer64 types (R5)
    """

    _kind = "integer64"
