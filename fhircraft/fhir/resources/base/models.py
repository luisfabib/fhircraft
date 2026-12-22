"""
Core FHIRBaseModel — the abstract Pydantic base class for all FHIR types.
"""

import enum
import json
import re
import secrets
import warnings
from abc import ABC
from contextvars import ContextVar
from copy import copy
from decimal import Decimal as PythonDecimal
from itertools import zip_longest
from typing import (
    TYPE_CHECKING,
    Any,
    ClassVar,
    Iterable,
    Mapping,
    SupportsIndex,
    Union,
    Literal,
    Self,
)

from pydantic.config import ExtraValues
from pydantic import (
    BaseModel,
    ConfigDict,
    GetJsonSchemaHandler,
    ValidationError,
    ValidatorFunctionWrapHandler,
    PrivateAttr,
    model_validator,
    field_validator,
    model_serializer,
    SerializerFunctionWrapHandler,
    SerializationInfo,
)
from pydantic_core import PydanticUndefined

from fhircraft.fhir.path.mixin import FHIRPathMixin
from fhircraft.fhir.resources.base.choice import (
    _ChoiceValue,
    _class_choices,
    assign_type_choice,
    check_type_choice_overrides,
    clear_type_choice,
    construct_type_choices,
    dispatch_type_choices,
    get_type_choices,
    rename_type_choice_errors,
    resolve_type_choice_name,
    type_choice_json_schema,
)
from fhircraft.fhir.resources.base.mixins import (
    FHIRContextMixin,
    FHIRXMLMixin,
    FHIRPolymorphicMixin,
)
from fhircraft.fhir.resources.base.mixins.polymorphic import (
    _get_polymorphic_deserialization_stack,
    _get_polymorphic_serialization_stack,
)

# ---------------------------------------------------------------------------
# FHIR model kind enumeration
# ---------------------------------------------------------------------------


class FHIRModelKind(str, enum.Enum):
    """Enumeration of FHIR StructureDefinition kinds."""

    LOGICAL = "logical"
    PRIMITIVE_TYPE = "primitive-type"
    COMPLEX_TYPE = "complex-type"
    RESOURCE = "resource"


# ---------------------------------------------------------------------------
# Lossless JSON numbers
# ---------------------------------------------------------------------------

#: Set while `FHIRBaseModel.model_dump_json` runs: the token that marks the
#: placeholders of numbers to be written verbatim into the JSON text.
_JSON_NUMBER_TOKEN: ContextVar[str | None] = ContextVar(
    "fhircraft_json_number_token", default=None
)


def json_number(text: str, value: PythonDecimal) -> Any:
    """
    Serialize a decimal for JSON output.

    Pydantic can only write a `decimal.Decimal` to JSON as a string, while FHIR
    JSON requires a number that keeps its precision (`1.50`). Inside
    `FHIRBaseModel.model_dump_json` this returns a placeholder string that is
    replaced by *text* in the final JSON; elsewhere (`model_dump(mode="json")`)
    it returns an `int` for a value written without fraction or exponent, and
    the nearest `float` otherwise.
    """
    token = _JSON_NUMBER_TOKEN.get()
    if token is not None:
        return f"\x00{token}{text}\x00"
    # Only a zero exponent gives an int: `int(Decimal("1E+999999999"))` would build
    # a billion-digit integer.
    return int(value) if value.as_tuple().exponent == 0 else float(value)


def _write_json_numbers(text: str, token: str) -> str:
    if token not in text:
        return text
    return re.sub(rf'"\\u0000{token}([^"\\]*)\\u0000"', r"\1", text)


# ---------------------------------------------------------------------------
# FHIRBaseModel
# ---------------------------------------------------------------------------


class FHIRBaseModel(
    BaseModel,
    ABC,
    FHIRContextMixin,
    FHIRXMLMixin,
    FHIRPolymorphicMixin,
    FHIRPathMixin,
):
    """
    Abstract base class for all FHIR resource and data-type models.

    Extends Pydantic's BaseModel with FHIR-specific behaviour:
    - Hierarchical parent-context tracking (_parent / _index)
    - Polymorphic serialization and deserialization
    - XML serialization and deserialization
    - Profile-slice construction and introspection
    - FHIRPath expression evaluation (via FHIRPathMixin)

    **This class is abstract and may not be instantiated directly.**
    All concrete FHIR types are generated subclasses that define _type.
    """

    model_config = ConfigDict(
        defer_build=True,
        validate_by_alias=True,
        validate_by_name=True,
        extra="forbid",
    )

    # ------------------------------------------------------------------
    # Structural class-level metadata (set by generator / factory)
    # ------------------------------------------------------------------

    _fhir_release: ClassVar[str]
    _abstract: ClassVar[bool] = False
    _kind: ClassVar[
        FHIRModelKind | Literal["primitive-type", "complex-type", "resource", "logical"]
    ] = "logical"
    _type: ClassVar[str]
    _canonical_url: ClassVar[str | None]
    #: FHIR type name this class stands for in type-choice elements, for classes
    #: that are profiles of a type rather than a type of their own (e.g.
    #: SimpleQuantity is set through `valueQuantity`). See `base.choice`.
    _type_choice_name: ClassVar[str | None] = None

    # ------------------------------------------------------------------
    # Polymorphism feature flags — subclasses may override these ClassVars
    # to opt out of polymorphic behaviour for specific model hierarchies.
    # ------------------------------------------------------------------

    _polymorphic_serialization_enabled: ClassVar[bool] = True
    _polymorphic_deserialization_enabled: ClassVar[bool] = True

    @classmethod
    def _get_fhir_type(cls) -> str | None:
        """Return the FHIR type identifier for this class (e.g. 'Patient')."""
        return getattr(cls, "_type", None)

    # ------------------------------------------------------------------
    # Pydantic lifecycle
    # ------------------------------------------------------------------

    @classmethod
    def __pydantic_init_subclass__(cls, **kwargs: Any) -> None:
        super().__pydantic_init_subclass__(**kwargs)
        check_type_choice_overrides(cls)

    def model_post_init(self, context: Any) -> None:
        """Wire up parent-context tracking after construction."""
        self._set_resource_context()

    # ------------------------------------------------------------------
    # Pydantic validators
    # ------------------------------------------------------------------

    @model_validator(mode="before")
    @classmethod
    def _process_primitive_shadow_fields(cls, data: Any) -> Any:
        """
        Merge FHIR _fieldname shadow keys into their corresponding fields, then
        route type-choice values (valueString, ...) to their single field.

        Both steps live in one validator because the order matters: the shadow
        key `_valueString` must be merged before `valueString` is routed.
        """
        if not isinstance(data, dict):
            return data
        return dispatch_type_choices(cls, cls._merge_primitive_shadow_fields(data))

    @model_validator(mode="wrap")
    @classmethod
    def _locate_type_choice_errors(
        cls, data: Any, handler: ValidatorFunctionWrapHandler
    ) -> Any:
        """Locate errors in type-choice values at their typed names (`valueInteger`)."""
        try:
            return handler(data)
        except ValidationError as error:
            renamed = rename_type_choice_errors(cls, error)
            if renamed is None:
                raise
            raise renamed from None

    @classmethod
    def __get_pydantic_json_schema__(
        cls, core_schema: Any, handler: GetJsonSchemaHandler
    ) -> dict[str, Any]:
        """Describe type-choice elements by their typed names (`valueString`, ...)."""
        json_schema = super().__get_pydantic_json_schema__(core_schema, handler)
        if _class_choices(cls).specs:
            type_choice_json_schema(handler.resolve_ref_schema(json_schema), cls)
        return json_schema

    @classmethod
    def _merge_primitive_shadow_fields(cls, data: dict) -> dict:
        shadow_keys = [
            k
            for k in list(data.keys())
            if isinstance(k, str) and k.startswith("_") and len(k) > 1
        ]
        if not shadow_keys:
            return data

        data = dict(data)
        for shadow_key in shadow_keys:
            field_name = shadow_key[1:]
            shadow_data = data.pop(shadow_key, None)

            if shadow_data is None:
                continue

            if not isinstance(shadow_data, (dict, list)):
                data[shadow_key] = shadow_data
                continue

            existing = data.get(field_name)

            if isinstance(shadow_data, list):
                if existing is None:
                    data[field_name] = list(shadow_data)
                elif isinstance(existing, list):
                    merged = []
                    for val, ext in zip_longest(existing, shadow_data, fillvalue=None):
                        if ext is None:
                            merged.append(val)
                        elif val is None:
                            merged.append(ext)
                        elif isinstance(val, dict):
                            merged.append({**val, **ext})
                        else:
                            merged.append({"value": val, **ext})
                    data[field_name] = merged
            elif isinstance(shadow_data, dict):
                if existing is None:
                    data[field_name] = shadow_data
                elif isinstance(existing, dict):
                    data[field_name] = {**existing, **shadow_data}
                else:
                    data[field_name] = {"value": existing, **shadow_data}

        return data

    @model_validator(mode="before")
    @classmethod
    def _validate_resource_type(cls, data: Any) -> Any:
        """Reject payloads whose resourceType does not match this class."""
        if cls._is_resource():
            if "resourceType" not in cls.model_fields:
                if isinstance(data, dict) and "resourceType" in data:
                    data = data.copy()
                    resource_type = data.pop("resourceType")
                    if resource_type != cls._type:
                        raise ValueError(
                            f"Invalid resourceType '{resource_type}' for model "
                            f"'{cls.__name__}', expected '{cls._type}'."
                        )
                elif isinstance(data, FHIRBaseModel):
                    if data._type != cls._type:
                        raise ValueError(
                            f"Invalid resourceType '{data._type}' for model "
                            f"'{cls.__name__}', expected '{cls._type}'."
                        )
        return data

    @field_validator("*", mode="before")
    @classmethod
    def _validate_polymorphic_fields(cls, value: Any, info: Any) -> Any:
        """Apply polymorphic deserialization to FHIR fields during validation."""
        if not cls._polymorphic_deserialization_enabled:
            return value

        # Type-choice values are already routed to their exact type.
        if isinstance(value, _ChoiceValue):
            return value

        if not hasattr(info, "field_name") or not info.field_name:
            return value

        field_name = info.field_name
        if field_name not in cls.model_fields:
            return value

        field_info = cls.model_fields[field_name]
        base_type = cls._get_field_base_type(field_info)

        if not (
            base_type is not object
            and hasattr(base_type, "__mro__")
            and issubclass(base_type, FHIRBaseModel)
        ):
            return value

        is_abstract = base_type._abstract is True

        is_parent_instance = False
        if isinstance(value, FHIRBaseModel):
            is_parent_instance = type(value) is not base_type and issubclass(
                base_type, type(value)
            )
        elif isinstance(value, list):
            is_parent_instance = any(
                isinstance(item, FHIRBaseModel)
                and type(item) is not base_type
                and issubclass(base_type, type(item))
                for item in value
            )

        if not (is_abstract or is_parent_instance):
            return value

        context_key = (cls, field_name, base_type)
        stack = _get_polymorphic_deserialization_stack()
        if context_key in stack:
            return value

        stack.add(context_key)
        try:
            return cls._deserialize_polymorphically(value, base_type)
        except Exception:
            return value
        finally:
            stack.discard(context_key)

    # ------------------------------------------------------------------
    # Pydantic serializer
    # ------------------------------------------------------------------

    @model_serializer(mode="wrap")
    def _serialize_polymorphic_fields(
        self, serializer: SerializerFunctionWrapHandler, info: SerializationInfo
    ) -> Any:
        """Apply polymorphic serialization and emit FHIR _fieldname shadow data."""
        if (
            not isinstance(self, FHIRBaseModel)
            or not self._polymorphic_serialization_enabled
        ):
            return serializer(self)

        object_id = id(self)
        stack = _get_polymorphic_serialization_stack()
        if object_id in stack:
            return serializer(self)

        stack.add(object_id)
        try:
            with warnings.catch_warnings():
                warnings.filterwarnings("ignore", category=UserWarning)
                warnings.filterwarnings(
                    "ignore", message=".*Pydantic serializer warnings.*"
                )
                warnings.filterwarnings(
                    "ignore", message=".*PydanticSerializationUnexpectedValue.*"
                )
                data = serializer(self)

            choices = get_type_choices(self)
            if choices:
                data = self._rename_type_choice_keys(data, choices)

            for field_name, field_info in type(self).model_fields.items():
                value = getattr(self, field_name, None)
                if value is None:
                    continue

                spec = choices.get(field_name)
                if spec is not None:
                    field_name = spec.name_for(spec.type_name_of(value) or "")
                    if field_name in data and not self._is_primitive_value(value):
                        data[field_name] = self._serialize_fhir_field_polymorphically(
                            value, info.mode
                        )
                elif field_name in data:
                    base_type = self._get_field_base_type(field_info)
                    if (
                        base_type is not object
                        and hasattr(base_type, "__mro__")
                        and issubclass(base_type, FHIRBaseModel)
                    ):
                        data[field_name] = self._serialize_fhir_field_polymorphically(
                            value, info.mode
                        )

                shadow = self._get_primitive_shadow_data(value, info.mode)
                if shadow is not None:
                    data[f"_{field_name}"] = shadow
                    serialized = data.get(field_name)
                    if serialized is None:
                        data.pop(field_name, None)
                    elif isinstance(serialized, list) and all(
                        v is None for v in serialized
                    ):
                        data.pop(field_name, None)

            if (
                self._is_resource()
                and hasattr(self, "_type")
                and "resourceType" not in list(info.exclude or [])
            ):
                data["resourceType"] = self._type

            return data
        finally:
            stack.discard(object_id)

    def _rename_type_choice_keys(self, data: Any, choices: dict) -> Any:
        """Rename type-choice keys (`value`) to their typed names (`valueString`), in place order."""
        if not isinstance(data, dict):
            return data
        renamed = {}
        for key, item in data.items():
            spec = choices.get(key)
            if spec is not None:
                type_name = spec.type_name_of(getattr(self, key, None))
                if type_name is not None:
                    key = spec.name_for(type_name)
            renamed[key] = item
        return renamed

    @staticmethod
    def _is_primitive_value(value: Any) -> bool:
        from fhircraft.fhir.resources.base.primitives import FHIRPrimitiveModel

        return isinstance(value, FHIRPrimitiveModel) or not isinstance(
            value, FHIRBaseModel
        )

    # ------------------------------------------------------------------
    # Field mutation hook
    # ------------------------------------------------------------------

    def __setattr__(self, name: str, value: Any) -> None:
        """
        Propagate parent context whenever a field is assigned after construction.

        Type-choice elements are assigned through their typed names
        (`obs.valueQuantity = ...`), which validate the value against that type.
        Assigning the element's base name directly is rejected.
        """
        if not name.startswith("_"):
            choices = _class_choices(type(self))
            if choices.specs:
                hit = choices.names.get(name)
                if hit is not None:
                    spec, type_name = hit
                    value = assign_type_choice(self, spec, type_name, value)
                    name = spec.field
                elif name in choices.specs:
                    raise TypeError(self._base_name_message(name, "assigned"))
        super().__setattr__(name, value)
        if not name.startswith("_"):
            self._propagate_context_to_value(value)

    def __delattr__(self, name: str) -> None:
        """
        Clear a type-choice element.

        `del obs.valueQuantity` clears the element if it holds a Quantity;
        `del obs.value` clears it whatever the type.
        """
        if not name.startswith("_"):
            choices = _class_choices(type(self))
            hit = choices.names.get(name)
            if hit is not None:
                spec, type_name = hit
                if spec.type_name_of(getattr(self, spec.field, None)) != type_name:
                    raise AttributeError(
                        f"{type(self).__name__!r} object has no value set through {name!r}"
                    )
                clear_type_choice(self, spec)
                return
            if name in choices.specs:
                clear_type_choice(self, choices.specs[name])
                return
        super().__delattr__(name)

    def __dir__(self) -> Iterable[str]:
        """Include the typed names of type-choice elements (for completion)."""
        names = list(super().__dir__())
        names.extend(_class_choices(type(self)).names)
        return names

    @classmethod
    def _base_name_message(cls, name: str, action: str) -> str:
        spec = get_type_choices(cls)[name]
        return (
            f"Type choice element {spec.base}[x] cannot be {action} through "
            f"'{name}'. Use one of: {', '.join(spec.names)}."
        )

    @classmethod
    def _translate_type_choice_filter(cls, value: Any) -> Any:
        """Map typed names in a model_dump include/exclude filter to their field."""
        names = _class_choices(cls).names
        if not names:
            return value
        if isinstance(value, (set, frozenset)):
            return {names[key][0].field if key in names else key for key in value}
        if isinstance(value, Mapping):
            return {
                (names[key][0].field if key in names else key): item
                for key, item in value.items()
            }
        return value

    if not TYPE_CHECKING:

        def __getattr__(self, name: str) -> Any:
            """Read a type-choice element through a typed name (`obs.valueQuantity`)."""
            if not name.startswith("_"):
                hit = resolve_type_choice_name(type(self), name)
                if hit is not None:
                    spec, type_name = hit
                    value = getattr(self, spec.field, None)
                    return value if spec.type_name_of(value) == type_name else None
            return super().__getattr__(name)

    # ------------------------------------------------------------------
    # Public serialization API
    # ------------------------------------------------------------------

    @classmethod
    def _fhir_dump_kwargs(cls) -> dict[str, Any]:
        """Default keyword arguments applied by model_dump and model_dump_json."""
        return {"by_alias": True, "exclude_none": True}

    def _dump_kwargs(self, kwargs: dict[str, Any]) -> dict[str, Any]:
        # Typed names (valueString) in include/exclude select the element's field.
        for key in ("include", "exclude"):
            if kwargs.get(key) is not None:
                kwargs[key] = self._translate_type_choice_filter(kwargs[key])
        kwargs.update(self._fhir_dump_kwargs())
        return kwargs

    def model_dump(self, *args: Any, **kwargs: Any) -> dict[str, Any]:
        return super().model_dump(*args, **self._dump_kwargs(kwargs))

    def model_dump_json(self, *args: Any, **kwargs: Any) -> str:
        """Serialize to FHIR JSON; decimals are written as numbers with their precision."""
        token = secrets.token_hex(8)
        reset = _JSON_NUMBER_TOKEN.set(token)
        try:
            text = super().model_dump_json(*args, **self._dump_kwargs(kwargs))
        finally:
            _JSON_NUMBER_TOKEN.reset(reset)
        return _write_json_numbers(text, token)

    # ------------------------------------------------------------------
    # Public deserialization API
    # ------------------------------------------------------------------

    @classmethod
    def model_validate(
        cls,
        obj: Any,
        *,
        strict: bool | None = None,
        from_attributes: bool | None = None,
        context: Any = None,
        extra: ExtraValues | None = None,
        by_alias: bool | None = None,
        by_name: bool | None = None,
    ) -> Self:
        """Validate `obj` and return a model instance."""
        if by_alias is not None:
            raise TypeError("FHIRBaseModel.model_validate does not support user-provided `by_alias`.")
        if extra is not None:
            raise TypeError("FHIRBaseModel.model_validate does not support user-provided `extra`.")
        if by_name is not None:
            raise TypeError("FHIRBaseModel.model_validate does not support user-provided `by_name`.")
        return super().model_validate(
            obj, strict=strict, from_attributes=from_attributes, context=context
        )

    @classmethod
    def model_validate_json(
        cls,
        json_data: str | bytes | bytearray,
        *,
        strict: bool | None = False,
        context: Any = None,
        extra: ExtraValues | None = None,
        by_alias: bool | None = None,
        by_name: bool | None = None,
    ) -> Self:
        """
        Deserialize *json_data* and return a validated model instance.

        JSON numbers with a fraction or exponent are read as `decimal.Decimal`, so
        decimal elements keep the precision they were written with.
        """
        if by_alias is not None:
            raise TypeError("FHIRBaseModel.model_validate_json does not support user-provided `by_alias`.")
        if extra is not None:
            raise TypeError("FHIRBaseModel.model_validate_json does not support user-provided `extra`.")
        if by_name is not None:
            raise TypeError("FHIRBaseModel.model_validate_json does not support user-provided `by_name`.")
        try:
            data = json.loads(json_data, parse_float=PythonDecimal)
        except ValueError:
            # Let Pydantic report the malformed JSON as a ValidationError.
            return super().model_validate_json(json_data, strict=strict, context=context)
        return cls.model_validate(data, strict=strict, context=context)

    # ------------------------------------------------------------------
    # Public construction API
    # ------------------------------------------------------------------

    @classmethod
    def model_construct(
        cls, set_defaults: bool = True, *args: Any, **kwargs: Any
    ) -> Self:
        """
        Construct a model instance without running validation.

        Args:
            set_defaults: When True (default), fields with a default value or
                factory are pre-populated.

        Type-choice elements can be given through their typed names
        (`valueString=...`); see `base.choice.construct_type_choices`.

        Returns:
            An unvalidated instance of the model.
        """
        kwargs = construct_type_choices(cls, kwargs)
        instance = super().model_construct(*args, **kwargs)
        if not set_defaults:
            instance._set_resource_context()
            return instance

        for field_name, field in cls.model_fields.items():
            if getattr(instance, field_name, None) is not None:
                continue
            if field.default not in (PydanticUndefined, None):
                setattr(instance, field_name, copy(field.default))
            elif field.default_factory not in (PydanticUndefined, None):
                setattr(instance, field_name, field.default_factory())  # type: ignore[call-arg]

        instance._set_resource_context()
        return instance

    def model_copy(
        self, *, update: Mapping[str, Any] | None = None, deep: bool = False
    ) -> Self:
        """
        Return a copy of this instance with parent context reset.

        Args:
            update: Optional field updates to apply to the copy. Unlike other
                fields, type-choice elements are updated through their typed
                names (`valueString`) and the values are validated, as in an
                assignment; their base name (`value`) is rejected.
            deep: Whether to perform a deep copy.

        Returns:
            A copied instance with no parent context.
        """
        choice_updates: dict[str, Any] = {}
        choices = _class_choices(type(self))
        if update and choices.specs:
            update = dict(update)
            seen: dict[str, str] = {}
            for key in list(update):
                if key in choices.specs:
                    raise TypeError(self._base_name_message(key, "updated"))
                hit = choices.names.get(key)
                if hit is None:
                    continue
                field_name = hit[0].field
                if field_name in seen:
                    raise TypeError(
                        f"Type choice element {hit[0].base}[x] can only be updated "
                        f"through one typed name. Got: {seen[field_name]}, {key}."
                    )
                seen[field_name] = key
                choice_updates[key] = update.pop(key)
        copied: Self = BaseModel.model_copy(self, update=update, deep=deep)  # type: ignore[arg-type]
        for key, value in choice_updates.items():
            setattr(copied, key, value)
        copied._set_resource_context()
        return copied

    # ------------------------------------------------------------------
    # Dunder helpers
    # ------------------------------------------------------------------

    def __deepcopy__(self, memo: dict[int, Any] | None = None) -> Self:
        """
        Deep-copy via serialize → deserialize to avoid circular parent references.

        Args:
            memo: Standard deepcopy memo dict.

        Returns:
            A fully independent copy with fresh parent context.
        """
        copied = type(self).model_validate(self.model_dump())
        if memo is not None:
            memo[id(self)] = copied
        return copied

    def __eq__(self, other: object) -> bool:
        """
        Compare field values only, excluding tracking attributes (_parent, _index).

        Avoids infinite recursion through circular _parent chains.
        """
        if not isinstance(other, type(self)):
            return False
        return self.model_dump() == other.model_dump()

    def _get_repr_args(self) -> list[str]:
        repr_args = []
        specs = _class_choices(type(self)).specs
        for fieldname in sorted(self.model_fields_set or type(self).model_fields):
            value = getattr(self, fieldname)
            spec = specs.get(fieldname)
            if spec is not None:
                # Show the element under its typed name, which carries the type.
                type_name = spec.type_name_of(value)
                if type_name is not None:
                    fieldname = spec.name_for(type_name)
            if isinstance(value, BaseModel):
                value = repr(value)
            elif isinstance(value, str):
                value = f'"{value}"'
            repr_args.append(f"{fieldname}={value}")
        return repr_args

    def __repr__(self) -> str:
        return f"{type(self).__name__}({', '.join(self._get_repr_args())})"


# ------------------------------------------------------------------
# Other models
# ------------------------------------------------------------------


class FHIRSliceModel(FHIRBaseModel):
    """
    Base class for representation of FHIR profiled slices as Pydantic objects.

    Expands the `FHIRBaseModel` class with slice-specific methods.
    """

    min_cardinality: ClassVar[int] = 0
    max_cardinality: ClassVar[int | None] = None


class FHIRList(list):
    """
    Custom list wrapper that maintains parent context on mutations.

    This list automatically propagates _parent, _root_resource, _resource, and _index context
    to FHIRBaseModel items when they are added via append, extend, insert, or __setitem__.
    """

    def __init__(
        self, items: Iterable[Any] | None = None, parent: FHIRBaseModel | None = None
    ):
        """Initialize FHIRList with items and context.

        Args:
            items: Initial items for the list.
            parent: The parent FHIRBaseModel instance that owns this list.
        """
        super().__init__(items or [])
        self._parent = parent
        self._propagate_context()

    def _propagate_context(self):
        """Set _parent and _index on all current FHIRBaseModel items."""
        if self._parent is None:
            return

        for index, item in enumerate(self):
            if isinstance(item, FHIRBaseModel):
                object.__setattr__(item, "_parent", self._parent)
                object.__setattr__(item, "_index", index)

    def append(self, item: Any):
        """Append item and propagate context."""
        super().append(item)
        if isinstance(item, FHIRBaseModel):
            object.__setattr__(item, "_parent", self._parent)
            object.__setattr__(item, "_index", len(self) - 1)

    def extend(self, items: Iterable[Any]):
        """Extend list and propagate context to new items."""
        start_index = len(self)
        super().extend(items)
        for offset, item in enumerate(items):
            if isinstance(item, FHIRBaseModel):
                object.__setattr__(item, "_parent", self._parent)
                object.__setattr__(item, "_index", start_index + offset)

    def insert(self, index: SupportsIndex, item: Any):
        """Insert item and propagate context."""
        super().insert(index, item)
        if isinstance(item, FHIRBaseModel):
            object.__setattr__(item, "_parent", self._parent)
            object.__setattr__(item, "_index", index)
        # Re-index all items after insertion point
        for i in range(int(index) + 1, len(self)):
            if isinstance(self[i], FHIRBaseModel):
                object.__setattr__(self[i], "_index", i)

    def __setitem__(self, index, item):
        """Set item and propagate context."""
        super().__setitem__(index, item)
        if isinstance(item, FHIRBaseModel):
            if isinstance(index, int):
                object.__setattr__(item, "_parent", self._parent)
                object.__setattr__(item, "_index", index)
            else:
                # Slice assignment – re-propagate to fix indices.
                self._propagate_context()
        elif isinstance(item, list):
            # Slice assignment with a plain list – re-propagate to fix indices.
            self._propagate_context()
