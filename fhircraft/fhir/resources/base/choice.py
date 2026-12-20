"""
FHIR type-choice elements (``value[x]``).

A type-choice element is represented by a single model field named after the
element's base name (``value`` for ``value[x]``). Its annotation is the union of
the allowed types, marked with [`TypeChoice`][fhircraft.fhir.resources.base.choice.TypeChoice]:

```python
class Extension(DataType):
    value: Annotated[
        fhir.string | fhir.integer | Coding | None,
        TypeChoice(),
    ] = Field(default=None, init=False)
```

An element with cardinality ``1..1`` is a required field: its annotation has no
``None`` and it has no default. The typed names (``valueString``, ``valueInteger``, ...) are the only way to set
the element: as constructor keywords, JSON keys or attribute assignments. The
typed name, not the union, decides which type the value is validated against, so
``valueCode="x"`` and ``valueString="x"`` give a ``Code`` and a ``String``
respectively. Reading a typed name returns the value when it has that exact type
and ``None`` otherwise. Assigning the base name directly is rejected.

Profiles narrow the choice by redeclaring the field with a smaller union. The
redeclared field must keep the `TypeChoice` marker.
"""

from __future__ import annotations

import keyword
import types
import warnings
import weakref
from dataclasses import dataclass, field
from datetime import date, datetime, time
from decimal import Decimal
from typing import (
    TYPE_CHECKING,
    Annotated,
    Any,
    Mapping,
    Union,
    get_args,
    get_origin,
)

from pydantic import GetCoreSchemaHandler, TypeAdapter
from pydantic_core import PydanticCustomError, core_schema

from fhircraft.utils import capitalize

if TYPE_CHECKING:
    from fhircraft.fhir.resources.base.models import FHIRBaseModel

__all__ = [
    "TypeChoice",
    "TypeChoiceSpec",
    "get_type_choices",
    "resolve_type_choice_name",
]

#: Module prefix of the pre-generated core FHIR types. The class name of a core
#: type is its FHIR type name, which is what a type-choice name is built from.
_CORE_TYPES_MODULE_PREFIX = "fhircraft.fhir.resources.datatypes."

#: Tag used for values that were already validated outside the tagged union
#: (non-allowed types accepted in lenient or skip validation mode).
_PREVALIDATED_TAG = "__prevalidated__"

#: Tag used for a required element that was given no value. The field schema
#: reports it as missing, naming the typed names.
_MISSING_TAG = "__missing__"

_PYTHON_TYPE_NAMES: dict[type, str] = {
    bool: "Boolean",
    int: "Integer",
    float: "Decimal",
    Decimal: "Decimal",
    str: "String",
    datetime: "DateTime",
    date: "Date",
    time: "Time",
}


class _ChoiceValue:
    """A value routed to a type-choice field through one of its typed names."""

    __slots__ = ("tag", "raw")

    def __init__(self, tag: str, raw: Any) -> None:
        self.tag = tag
        self.raw = raw

    def __repr__(self) -> str:
        return f"{self.raw!r}"


def _choice_tag(value: Any) -> str | None:
    return value.tag if isinstance(value, _ChoiceValue) else None


def _unwrap_choice_value(value: _ChoiceValue) -> Any:
    return value.raw


def _accept_prevalidated(value: Any, handler: core_schema.ValidatorFunctionWrapHandler) -> Any:
    if isinstance(value, _ChoiceValue):
        if value.tag == _PREVALIDATED_TAG:
            return value.raw
        if value.tag == _MISSING_TAG:
            raise PydanticCustomError("missing", value.raw)
    return handler(value)


def _keep_value(value: Any, handler: core_schema.SerializerFunctionWrapHandler) -> Any:
    return handler(value)


class TypeChoice:
    """
    Marks a model field as a FHIR type-choice element.

    Use it as `Annotated` metadata on the field holding the element, whose
    annotation is the union of the allowed types:

    ```python
    value: Annotated[fhir.string | Quantity | None, TypeChoice()] = Field(
        default=None, init=False
    )
    ```

    A required element (cardinality ``1..1``) is declared like any other required
    field, without ``None`` in the union and without a default.
    """

    __slots__ = ()

    def __repr__(self) -> str:
        return "TypeChoice()"

    def __eq__(self, other: object) -> bool:
        return isinstance(other, TypeChoice)

    def __hash__(self) -> int:
        return hash(TypeChoice)

    def __get_pydantic_core_schema__(
        self, source: Any, handler: GetCoreSchemaHandler
    ) -> core_schema.CoreSchema:
        # Each allowed type gets its own branch of a tagged union keyed by the
        # FHIR type name the value was routed through (see dispatch_type_choices),
        # so the value is validated against that type only and never against the
        # other members of the union.
        choices: dict[str, core_schema.CoreSchema] = {
            type_choice_name(member): core_schema.no_info_before_validator_function(
                _unwrap_choice_value, handler.generate_schema(member)
            )
            for member in _union_members(source)
        }
        field_name = handler.field_name or "value"
        base = _fhir_base_name(field_name)
        allowed = ", ".join(base + name for name in choices)
        tagged = core_schema.tagged_union_schema(
            choices,
            discriminator=_choice_tag,
            custom_error_type="fhir_type_choice_violation",
            custom_error_message=(
                f"Type choice element {base}[x] cannot be set through '{field_name}'. "
                f"Use one of: {allowed}."
            ),
        )
        return core_schema.nullable_schema(
            core_schema.no_info_wrap_validator_function(_accept_prevalidated, tagged),
            serialization=core_schema.wrap_serializer_function_ser_schema(
                _keep_value, schema=core_schema.any_schema()
            ),
        )


@dataclass(frozen=True)
class TypeChoiceSpec:
    """
    Resolved description of one type-choice element of a model class.

    Attributes:
        field: Name of the model field holding the element (e.g. ``value``, ``class_``).
        base: FHIR base name the typed names are built from (e.g. ``value``, ``class``).
        required: Whether the element must have a value.
        types: The allowed types, in declaration order, as a mapping from FHIR
            type name (e.g. ``String``, ``Quantity``) to the member annotation.
    """

    field: str
    base: str
    required: bool
    types: Mapping[str, Any]
    _classes: Mapping[str, type | None] = field(repr=False, compare=False)
    _adapters: dict[str, TypeAdapter] = field(
        default_factory=dict, repr=False, compare=False
    )

    def name_for(self, type_name: str) -> str:
        """Return the typed name for *type_name*, e.g. ``valueString`` for ``String``."""
        return self.base + type_name

    @property
    def names(self) -> list[str]:
        """All typed names allowed for this element, in declaration order."""
        return [self.name_for(type_name) for type_name in self.types]

    def type_name_of(self, value: Any) -> str | None:
        """
        Return the FHIR type name of a stored *value* among the allowed types.

        An exact class match wins over a subclass match, and the most specific
        subclass match wins over the others, so an ``Age`` is reported as ``Age``
        even when ``Quantity`` is also allowed.
        """
        if value is None:
            return None
        best: tuple[str, type] | None = None
        for type_name, cls in self._classes.items():
            if cls is None:
                continue
            if type(value) is cls:
                return type_name
            if isinstance(value, cls) and (best is None or issubclass(cls, best[1])):
                best = (type_name, cls)
        if best is not None:
            return best[0]
        cls = _model_class(type(value))
        return type_choice_name(cls) if cls is not None else None

    def validate(self, type_name: str, value: Any, context: Any = None) -> Any:
        """Validate *value* against the allowed type *type_name*."""
        adapter = self._adapters.get(type_name)
        if adapter is None:
            adapter = TypeAdapter(self.types[type_name])
            self._adapters[type_name] = adapter
        return adapter.validate_python(value, context=context)


# ---------------------------------------------------------------------------
# Type names
# ---------------------------------------------------------------------------


def _union_members(annotation: Any) -> list[Any]:
    """Flatten *annotation* into its union members, without ``None``."""
    if get_origin(annotation) in (Union, types.UnionType):
        members: list[Any] = []
        for arg in get_args(annotation):
            members.extend(_union_members(arg))
        return members
    if annotation is None or annotation is type(None):
        return []
    return [annotation]


def _model_class(member: Any) -> type | None:
    """Return the FHIR model class behind a union member, if there is one."""
    from fhircraft.fhir.resources.base.models import FHIRBaseModel

    if get_origin(member) is Annotated:
        member = get_args(member)[0]
    if isinstance(member, type):
        return member if issubclass(member, FHIRBaseModel) else None
    classes = [
        arg
        for arg in _union_members(member)
        if isinstance(arg, type) and issubclass(arg, FHIRBaseModel)
    ]
    # Primitive aliases such as ``str | String | Code`` hold their base classes
    # as well: the type they stand for is the most derived one.
    most_derived = [cls for cls in classes if all(issubclass(cls, o) for o in classes)]
    return most_derived[0] if most_derived else None


def type_choice_name(member: Any) -> str:
    """
    Return the FHIR type name used to build typed names for a union member.

    Core types use their class name (``String``, ``Age``, ``Quantity``). Profiles
    and other derived models use the name of the nearest core type they derive
    from, so a profiled ``Quantity`` is still set through ``valueQuantity``.
    Classes that are profiles rather than types of their own (``SimpleQuantity``)
    declare the type they constrain in a ``_type_choice_name`` class attribute.
    """
    cls = _model_class(member)
    if cls is not None:
        for klass in cls.__mro__:
            explicit = klass.__dict__.get("_type_choice_name")
            if isinstance(explicit, str):
                return explicit
            if klass.__module__.startswith(_CORE_TYPES_MODULE_PREFIX) and not (
                klass.__name__.startswith("_")
            ):
                return klass.__name__
        fhir_type = getattr(cls, "_type", None)
        if fhir_type:
            return capitalize(fhir_type)
    if isinstance(member, type) and member in _PYTHON_TYPE_NAMES:
        return _PYTHON_TYPE_NAMES[member]
    raise TypeError(f"Cannot derive a FHIR type-choice name for {member!r}.")


def _fhir_base_name(field_name: str) -> str:
    """Return the FHIR base name of a field (``class_`` -> ``class``)."""
    if field_name.endswith("_") and keyword.iskeyword(field_name[:-1]):
        return field_name[:-1]
    return field_name


# ---------------------------------------------------------------------------
# Per-class lookup
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class _ClassChoices:
    specs: dict[str, TypeChoiceSpec]
    #: Typed name -> (spec, type name), for allowed and non-allowed types alike.
    names: dict[str, tuple[TypeChoiceSpec, str]]
    #: Non-allowed typed names (inherited from a base class but narrowed away),
    #: mapped to the base-class spec that can still validate them.
    narrowed: dict[str, TypeChoiceSpec]


_cache: "weakref.WeakKeyDictionary[type, _ClassChoices]" = weakref.WeakKeyDictionary()


def _type_choice_marker(field_info: Any) -> TypeChoice | None:
    return next((m for m in field_info.metadata if isinstance(m, TypeChoice)), None)


def _own_specs(cls: type) -> dict[str, TypeChoiceSpec]:
    specs: dict[str, TypeChoiceSpec] = {}
    for field_name, field_info in getattr(cls, "model_fields", {}).items():
        if _type_choice_marker(field_info) is None:
            continue
        members = _union_members(field_info.annotation)
        type_map: dict[str, Any] = {}
        classes: dict[str, type | None] = {}
        for member in members:
            type_name = type_choice_name(member)
            type_map[type_name] = member
            classes[type_name] = _model_class(member)
        specs[field_name] = TypeChoiceSpec(
            field=field_name,
            base=_fhir_base_name(field_name),
            required=field_info.is_required(),
            types=type_map,
            _classes=classes,
        )
    return specs


def _class_choices(cls: type) -> _ClassChoices:
    cached = _cache.get(cls)
    if cached is not None:
        return cached
    check_type_choice_overrides(cls)
    specs = _own_specs(cls)
    names: dict[str, tuple[TypeChoiceSpec, str]] = {}
    narrowed: dict[str, TypeChoiceSpec] = {}
    for spec in specs.values():
        for type_name in spec.types:
            names[spec.name_for(type_name)] = (spec, type_name)
    # Typed names a base class allows but this class narrowed away stay known,
    # so that they are reported as non-allowed rather than as unknown fields.
    for base in cls.__mro__[1:]:
        if not hasattr(base, "model_fields") or base is cls:
            continue
        for field_name, base_spec in _own_specs(base).items():
            spec = specs.get(field_name)
            if spec is None:
                continue
            for type_name in base_spec.types:
                name = base_spec.name_for(type_name)
                if name not in names:
                    names[name] = (spec, type_name)
                    narrowed[name] = base_spec
    result = _ClassChoices(specs=specs, names=names, narrowed=narrowed)
    if getattr(cls, "__pydantic_complete__", False):
        _cache[cls] = result
    return result


def get_type_choices(model: type | Any) -> dict[str, TypeChoiceSpec]:
    """
    Return the type-choice elements of a model class or instance.

    Returns:
        A mapping from field name to its [`TypeChoiceSpec`][fhircraft.fhir.resources.base.choice.TypeChoiceSpec].
    """
    cls = model if isinstance(model, type) else type(model)
    return _class_choices(cls).specs


def resolve_type_choice_name(
    model: type | Any, name: str
) -> tuple[TypeChoiceSpec, str] | None:
    """
    Resolve a typed name such as ``valueQuantity`` on a model class or instance.

    Only exact typed names are recognised: ``amountText`` is not a typed name of
    ``amount[x]`` unless ``Text`` is one of its types.

    Returns:
        The element's spec and the FHIR type name, or `None`. Typed names that a
        profile narrowed away still resolve; use
        [`TypeChoiceSpec.types`][fhircraft.fhir.resources.base.choice.TypeChoiceSpec]
        to check whether the type is allowed.
    """
    cls = model if isinstance(model, type) else type(model)
    return _class_choices(cls).names.get(name)


def check_type_choice_overrides(cls: type) -> None:
    """
    Raise if *cls* redeclares an inherited type-choice field without `TypeChoice`.

    Called when a FHIR model class is created.
    """
    if not getattr(cls, "__pydantic_fields_complete__", True):
        return
    # Inherited fields keep their metadata, so a type-choice field without the
    # marker can only be a redeclaration.
    for field_name, field_info in getattr(cls, "model_fields", {}).items():
        if _type_choice_marker(field_info) is not None:
            continue
        for base in cls.__mro__[1:]:
            base_field = getattr(base, "model_fields", {}).get(field_name)
            if base_field is not None and _type_choice_marker(base_field) is not None:
                raise TypeError(
                    f"{cls.__name__}.{field_name} redeclares the type choice element "
                    f"{_fhir_base_name(field_name)}[x] of {base.__name__} without the "
                    f"TypeChoice marker. Declare it as "
                    f"`{field_name}: Annotated[<allowed types> | None, TypeChoice()]`."
                )


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------


def _report(message: str) -> None:
    from fhircraft.config import get_config
    from fhircraft.exceptions import FhirValidationWarning

    mode = get_config().validation_mode
    if mode == "skip":
        return
    if mode == "lenient":
        warnings.warn(message, FhirValidationWarning, stacklevel=4)
        return
    raise PydanticCustomError("fhir_type_choice_violation", message)  # type: ignore[arg-type]


def _non_allowed_message(spec: TypeChoiceSpec, name: str) -> str:
    return (
        f"Type choice element {spec.base}[x] cannot use non-allowed type via '{name}'. "
        f"Allowed: {', '.join(spec.names)}."
    )


def dispatch_type_choices(cls: type, data: dict[str, Any]) -> dict[str, Any]:
    """
    Route the typed names in *data* to their type-choice fields.

    Each value set through a typed name is wrapped so that the field validates it
    against that type only. Multiple values for one element and
    non-allowed types are reported according to the validation mode; in lenient
    and skip mode the first value is kept and non-allowed types are validated
    against the type of the base class that allows them. A required element
    without a value is reported as missing in every validation mode.
    """
    choices = _class_choices(cls)
    if not choices.specs:
        return data

    found: dict[str, list[tuple[str, str]]] = {}
    for key in data:
        hit = choices.names.get(key) if isinstance(key, str) else None
        if hit is not None:
            found.setdefault(hit[0].field, []).append((key, hit[1]))
    if not found and not any(spec.required for spec in choices.specs.values()):
        return data

    data = dict(data)
    for field_name, spec in choices.specs.items():
        entries = [
            (key, type_name)
            for key, type_name in found.get(field_name, [])
            if data.get(key) is not None
        ]
        for key, _ in found.get(field_name, []):
            if data.get(key) is None:
                data.pop(key, None)
        if field_name in data and data[field_name] is not None:
            # Rejected by the field's schema with a pointer to the typed names.
            continue
        if not entries:
            if spec.required:
                data[field_name] = _ChoiceValue(
                    _MISSING_TAG,
                    f"Field required: set {spec.base}[x] through one of "
                    f"{', '.join(spec.names)}",
                )
            continue
        if len(entries) > 1:
            _report(
                f"Type choice element {spec.base}[x] can only have one value set. "
                f"Got: {', '.join(key for key, _ in entries)}."
            )
        key, type_name = entries[0]
        raw = data.pop(key)
        for other, _ in entries[1:]:
            data.pop(other, None)
        if type_name in spec.types:
            data[field_name] = _ChoiceValue(type_name, raw)
            continue
        _report(_non_allowed_message(spec, key))
        data[field_name] = _ChoiceValue(
            _PREVALIDATED_TAG, choices.narrowed[key].validate(type_name, raw)
        )
    return data


def assign_type_choice(
    instance: "FHIRBaseModel", spec: TypeChoiceSpec, type_name: str, value: Any
) -> Any:
    """
    Validate *value* for assignment through a typed name and return what to store.

    Assigning `None` clears the element only if it currently holds a value of
    *type_name*; otherwise the current value is returned unchanged. Instances of
    the type are stored as they are, without revalidation, like Pydantic does for
    model instances.
    """
    current = getattr(instance, spec.field, None)
    if value is None:
        return None if spec.type_name_of(current) == type_name else current
    name = spec.name_for(type_name)
    if type_name in spec.types:
        member = spec._classes.get(type_name)
        if member is not None and isinstance(value, member):
            if spec.type_name_of(value) == type_name:
                return value
        return spec.validate(type_name, value)
    _report(_non_allowed_message(spec, name))
    narrowed = _class_choices(type(instance)).narrowed[name]
    return narrowed.validate(type_name, value)


def construct_type_choices(cls: type, values: dict[str, Any]) -> dict[str, Any]:
    """
    Route typed names in `model_construct` keyword arguments to their fields.

    No validation takes place, but raw values are wrapped in the model class of
    their type (without validation either), so the stored value keeps its type.
    """
    choices = _class_choices(cls)
    if not choices.names or not any(key in choices.names for key in values):
        return values
    values = dict(values)
    for key in [key for key in values if key in choices.names]:
        spec, type_name = choices.names[key]
        raw = values.pop(key)
        if raw is None:
            continue
        member = spec._classes.get(type_name)
        if member is None and key in choices.narrowed:
            member = choices.narrowed[key]._classes.get(type_name)
        values[spec.field] = _construct_member(member, raw)
    return values


def _construct_member(member: type | None, raw: Any) -> Any:
    from fhircraft.fhir.resources.base.primitives import FHIRPrimitiveModel

    if member is None or isinstance(raw, member):
        return raw
    if issubclass(member, FHIRPrimitiveModel):
        if isinstance(raw, FHIRPrimitiveModel):
            return member.model_construct(value=raw.value, id=raw.id, extension=raw.extension)
        return member.model_construct(value=raw)
    if isinstance(raw, dict):
        return member.model_construct(**raw)
    return raw


def clear_type_choice(instance: Any, spec: TypeChoiceSpec) -> None:
    """Remove the value of a type-choice element, whatever its type."""
    current = getattr(instance, spec.field, None)
    type_name = spec.type_name_of(current)
    if type_name is not None:
        setattr(instance, spec.name_for(type_name), None)
