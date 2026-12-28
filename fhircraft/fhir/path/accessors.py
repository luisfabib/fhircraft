"""Read/write access to a single element slot of a single container."""

from __future__ import annotations

import copy
from abc import ABC, abstractmethod
from collections.abc import Iterable, Iterator, Mapping, MutableMapping
from contextlib import contextmanager
from contextvars import ContextVar
from decimal import Decimal
from typing import Any, ClassVar

from pydantic import BaseModel, ValidationError
from pydantic.fields import FieldInfo

from fhircraft.exceptions import FHIRPathEvaluationError
from fhircraft.fhir.resources.base.choice import (
    TypeChoiceSpec,
    clear_type_choice,
    get_type_choices,
    resolve_type_choice_name,
)
from fhircraft.utils import (
    _get_deepest_args,
    contains_list_type,
    ensure_list,
    get_fhir_model_from_field,
)

__all__ = [
    "allow_typed_choice_names",
    "typed_choice_names_allowed",
    "allow_unknown_elements",
    "unknown_elements_allowed",
    "ElementAccessor",
    "ModelAccessor",
    "ChoiceAccessor",
    "DictAccessor",
    "RootAccessor",
    "resolve_field",
    "models_lack",
    "Cardinality",
]


# --------------------------------------------------------------------------- #
# Typed names of type-choice elements
# --------------------------------------------------------------------------- #

#: Set by Fhircraft's own FHIRPath callers (patching, mapping, constraint
#: validation), which address type-choice elements through their typed names.
_typed_choice_names_override: ContextVar[bool] = ContextVar(
    "fhircraft_fhirpath_typed_choice_names", default=False
)


@contextmanager
def allow_typed_choice_names() -> Iterator[None]:
    """Allow typed names (`Observation.valueQuantity`) in FHIRPath within the block.

    FHIRPath for FHIR addresses a type-choice element by its base name only
    (`Observation.value`). Fhircraft's patch operations, mapper and constraint
    validation keep accepting typed names, which tell them the type to write.
    """
    token = _typed_choice_names_override.set(True)
    try:
        yield
    finally:
        _typed_choice_names_override.reset(token)


def typed_choice_names_allowed() -> bool:
    """Whether FHIRPath accepts typed names of type-choice elements right now.

    True inside `allow_typed_choice_names()` or when the configuration option
    `fhirpath_typed_choice_names` is set.
    """
    if _typed_choice_names_override.get():
        return True
    from fhircraft.config import get_config

    return get_config().fhirpath_typed_choice_names


# --------------------------------------------------------------------------- #
# Elements unknown to their type
# --------------------------------------------------------------------------- #

#: Set by constraint validation, whose invariants (inherited from the FHIR
#: specification) may name elements that a type does not define.
_unknown_elements_override: ContextVar[bool] = ContextVar(
    "fhircraft_fhirpath_unknown_elements", default=False
)


@contextmanager
def allow_unknown_elements() -> Iterator[None]:
    """Let FHIRPath evaluate elements unknown to their input's type to empty within the block.

    FHIRPath raises an error for an element that the type of its input does
    not define (`Patient.namexyz`). Constraint validation evaluates invariants
    of the FHIR specification that name such elements (`ele-1` on `Base`), and
    keeps them empty.
    """
    token = _unknown_elements_override.set(True)
    try:
        yield
    finally:
        _unknown_elements_override.reset(token)


def unknown_elements_allowed() -> bool:
    """Whether FHIRPath evaluates elements unknown to their input's type to empty right now.

    True inside `allow_unknown_elements()` or when the configuration option
    `fhirpath_unknown_elements` is set.
    """
    if _unknown_elements_override.get():
        return True
    from fhircraft.config import get_config

    return get_config().fhirpath_unknown_elements


# --------------------------------------------------------------------------- #
# Field-name resolution
# --------------------------------------------------------------------------- #

#: Suffixes tried, in order, when mapping a FHIRPath element name onto an actual
#: model attribute.  Mirrors the fallback chain in ``Element.evaluate``:
#: ``value`` -> ``value_`` (shadowed builtins / reserved words) -> ``value_ext``
#: (primitive extensions, the ``_value`` sibling in the JSON representation).
FIELD_PREFIXES: tuple[str, ...] = ("", "_")


def resolve_field(container: Any, element: str) -> str | None:
    """Map a FHIRPath element name onto a concrete attribute/key on *container*.

    Returns ``None`` when the container has no such element.  Models that
    declare ``extra='allow'`` accept any name and therefore always resolve.
    """
    if container is None:
        return None

    if isinstance(container, Mapping):
        for prefix in FIELD_PREFIXES:
            candidate = f"{prefix}{element}"
            if candidate in container:
                return candidate
        # A mapping is open by construction: an absent key is still writable.
        return element

    if getattr(type(container), "model_fields", None) is None:
        for prefix in FIELD_PREFIXES:
            candidate = f"{prefix}{element}"
            if hasattr(container, candidate):
                return candidate
        return None
    return _resolve_model_field(type(container), element)


def _resolve_model_field(model: type, element: str) -> str | None:
    """The attribute of the Pydantic model class *model* that the element *element* maps onto."""
    model_fields = model.model_fields
    for prefix in FIELD_PREFIXES:
        candidate = f"{prefix}{element}"
        if candidate in model_fields:
            return candidate

    # Typed names of type-choice elements (valueQuantity for value[x])
    if resolve_type_choice_name(model, element) is not None:
        return element

    # Check for properties defined on the model class itself
    for prefix in FIELD_PREFIXES:
        candidate = f"{prefix}{element}"
        if hasattr(model, candidate):
            return candidate

    # Aliases (FHIR JSON names that are not valid Python identifiers).
    for name, info in model_fields.items():
        if info.alias == element or info.serialization_alias == element:
            return name

    if _allows_extra(model):
        return element

    return None


def _type_name(model: type | None) -> str | None:
    """The FHIR type name a model class declares (its `_type`), if any."""
    name = getattr(model, "_type", None)
    return name if isinstance(name, str) else None


#: Abstract resource types: an element of one of them (`Bundle.entry.resource`,
#: `DomainResource.contained`) holds a resource of any concrete type.
_ABSTRACT_RESOURCE_TYPES = frozenset({"Resource", "DomainResource"})


def models_lack(models: Iterable[type], element: str) -> bool:
    """Whether none of the FHIR model classes *models* has an element *element*.

    No models lack no element, nor do abstract resource types (`Resource`,
    `DomainResource`), whose members depend on the resource they stand for, and
    models that allow extra fields.
    """
    models = tuple(models)
    return (
        bool(models)
        and not any(_type_name(model) in _ABSTRACT_RESOURCE_TYPES for model in models)
        and all(_resolve_model_field(model, element) is None for model in models)
    )


def _allows_extra(model_cls: type) -> bool:
    config = getattr(model_cls, "model_config", None)
    if config is None:
        return False
    extra = (
        config.get("extra")
        if isinstance(config, dict)
        else getattr(config, "extra", None)
    )
    return extra == "allow"


# --------------------------------------------------------------------------- #
# Cardinality
# --------------------------------------------------------------------------- #


class Cardinality(tuple):
    """``(min, max)`` where ``max`` is ``None`` for ``*``.

    A tuple subclass so it compares and unpacks like one, but prints as FHIR
    cardinality notation in error messages.
    """

    __slots__ = ()

    def __new__(cls, minimum: int, maximum: int | None) -> "Cardinality":
        return super().__new__(cls, (minimum, maximum))

    @property
    def min(self) -> int:
        """Minimum cardinality."""
        return self[0]

    @property
    def max(self) -> int | None:
        """Maximum cardinality, or ``None`` for unbounded."""
        return self[1]

    @property
    def is_collection(self) -> bool:
        """Whether this element represents a collection (maximum cardinality > 1 or unbounded)."""
        return self.max is None or self.max > 1

    @property
    def is_required(self) -> bool:
        """Whether this element is required (minimum cardinality > 0)."""
        return self.min > 0

    def __str__(self) -> str:
        return f"{self.min}..{'*' if self.max is None else self.max}"

    def __repr__(self) -> str:
        return f"Cardinality({self.min}, {self.max})"


# --------------------------------------------------------------------------- #
# Accessors
# --------------------------------------------------------------------------- #


class ElementAccessor(ABC):
    """Read/write handle onto one element slot of a (possibly missing) container.

    An accessor is a *location*: it is chained to its ``parent`` accessor and
    only resolves the container when asked, so it stays valid -- and writable --
    even when nothing exists at that location yet ("virtual" accessor).  Writes
    materialise the missing container chain on demand.

    Subclasses implement only the raw primitives -- ``_read_field``,
    ``_write_field``, ``_remove_field``, ``_field_info`` -- and inherit the
    list/scalar bookkeeping, which is identical for models and mappings.
    """

    __slots__ = ("parent", "element", "field", "index", "_is_list", "loose")

    #: Human-readable kind, used in error messages.
    kind: ClassVar[str] = "element"

    def __init__(
        self,
        parent: "ElementAccessor | None",
        element: str,
        field: str,
        index: int | None = None,
        is_list: bool | None = None,
    ) -> None:
        self.parent = parent
        self.element = element
        self.field = field
        self.index = index
        self._is_list = is_list
        #: Whether the location was reached without a known type, as the items of
        #: `children()` and `descendants()` are; inherited by its child locations.
        self.loose = parent.loose if parent is not None else False

    # -- construction ------------------------------------------------------ #

    @classmethod
    def for_container(
        cls, container: Any, element: str, index: int | None = None
    ) -> "ElementAccessor | None":
        """Accessor for *element* of a concrete *container* (or ``None`` if it has no such element)."""
        accessor = RootAccessor(container).child(element)
        if accessor is not None and index is not None:
            accessor = accessor.at(index)
        return accessor

    def at(self, index: int | None) -> "ElementAccessor":
        """The same element, addressed at list position *index*."""
        clone = copy.copy(self)
        clone.index = index
        return clone

    def loosened(self) -> "ElementAccessor":
        """The same location, marked `loose`: reached without a known type."""
        clone = copy.copy(self)
        clone.loose = True
        return clone

    def child(self, element: str) -> "ElementAccessor | None":
        """Accessor for the FHIRPath element *element* of the value at this location.

        List-valued fields addressed without an index resolve through their
        first entry.  Returns ``None`` when the value cannot have such an element.
        """
        slot = self.at(0) if (self.is_list and self.index is None) else self
        container = slot.get()
        if element in _PRIMITIVE_ELEMENT_CHILDREN and isinstance(slot, DictAccessor):
            sibling = slot._primitive_element_sibling(container)
            if sibling is not None:
                slot, container = sibling, sibling.get()
        model = None
        if container is None:
            container = slot.construct()
            model = type(container) if container is not None else None
            if container is None and slot.field_info is None:
                return DictAccessor(slot, element, element)
        if container is None:
            return None
        if isinstance(container, list):
            return None

        if isinstance(container, Mapping):
            return DictAccessor.resolve(
                slot, element, container, _mapping_model(slot, container)
            )
        field = resolve_field(container, element)
        if field is None:
            return None
        choice = ChoiceAccessor.resolve(type(container), field)
        if choice is not None:
            accessor = ChoiceAccessor(slot, element, field)
            accessor._model = model or type(container)
            accessor._spec, accessor._type_name = choice
            return accessor
        if (
            hasattr(type(container), "model_fields")
            or hasattr(container, "__dict__")
            or hasattr(container, field)
        ):
            accessor = ModelAccessor(slot, element, field)
            accessor._model = model or type(container)
            return accessor
        return None

    def lacks(self, element: str) -> bool:
        """Whether the type of the value at this location has no element *element*.

        Only a known type can lack an element: untyped mappings and objects,
        models that allow extra fields, elements declared as an abstract
        resource (`Bundle.entry.resource`, whose members depend on the resource
        it holds) and `loose` locations lack none. The base name of a
        type-choice element (`Observation.value`) lacks an element only when
        none of its types has it.
        """
        return not self.loose and models_lack(self.value_types(), element)

    def value_types(self) -> tuple[type, ...]:
        """The FHIR model classes the value at this location can have; empty when unknown.

        List-valued elements addressed without an index give the types of their entries.
        """
        if self.is_list and self.index is None:
            return self.at(0).value_types()
        choice = self._choice_spec()
        if choice is not None:
            return tuple(
                model
                for model in choice._classes.values()
                if isinstance(model, type) and issubclass(model, BaseModel)
            )
        declared = self._declared_model()
        if _type_name(declared) in _ABSTRACT_RESOURCE_TYPES:
            return ()
        value = self.get()
        if isinstance(value, BaseModel):
            model: type | None = type(value)
        elif isinstance(value, Mapping):
            model = _mapping_model(self, value)
        elif value is None or isinstance(self, DictAccessor):
            model = declared
        else:
            model = None
        if model is None or getattr(model, "model_fields", None) is None:
            return ()
        return (model,)

    def mapping_model(self, value: Mapping) -> type | None:
        """The FHIR model class of the raw mapping *value* read from this location, if known."""
        return _mapping_model(self, value)

    def _choice_spec(self) -> "TypeChoiceSpec | None":
        """The type-choice element this location addresses through its base name, if any."""
        return None

    def valueless_primitive(self) -> Any:
        """The primitive here when the data gives it no value, only an `id` or extensions.

        Models hold such a primitive as a value, so only raw FHIR JSON has one
        to give (see `DictAccessor.valueless_primitive`). `None` here.
        """
        return None

    def typed_value(self, value: Any) -> Any:
        """*value*, read from this location, as a value of the FHIR type declared here.

        Models already hold their primitives as FHIR primitive models, so the
        value is returned unchanged here (see `DictAccessor.typed_value`).
        """
        return value

    def element_value(self) -> Any:
        """The value at this location as FHIRPath sees it.

        That is the stored value, or else the primitive without a value that
        the data gives here (see `valueless_primitive`): a list of them, with
        `None` for absent entries, for a list-valued location addressed without
        an index.
        """
        value = self.get()
        return value if value is not None else self.valueless_primitive()

    def _declared_model(self) -> type | None:
        """The model class the element is declared with, if known."""
        info = self.field_info
        return get_fhir_model_from_field(info) if info is not None else None

    @property
    def container(self) -> Any:
        """The value that owns this element, or ``None`` if it does not exist (yet)."""
        return self.parent.get() if self.parent is not None else None

    def ensure_container(self) -> Any:
        """Return the owning container, creating the missing chain of parents if needed."""
        container = self.container
        if container is not None:
            return container
        parent = self.parent
        if parent is None:
            raise FHIRPathEvaluationError(f"'{self.canonical_path}' is not writable")
        created = parent.construct()
        if created is None:
            raise FHIRPathEvaluationError(
                f"Cannot create the container of '{self.canonical_path}'"
            )
        parent.set(created)
        return parent.get()

    @property
    def canonical_path(self) -> str:
        """Canonical, index-qualified FHIRPath to this location, e.g. ``'Patient.name[0].given[1]'``."""
        segment = self.element if self.index is None else f"{self.element}[{self.index}]"
        parent_path = self.parent.canonical_path if self.parent is not None else ""
        if not parent_path:
            return segment
        return f"{parent_path}.{segment}" if segment else parent_path

    # -- raw primitives (subclass responsibility) -------------------------- #

    @abstractmethod
    def _read_field(self) -> Any:
        """Return the whole field value (the list itself, for list fields)."""

    @abstractmethod
    def _write_field(self, value: Any) -> None:
        """Replace the whole field value."""

    @abstractmethod
    def _remove_field(self) -> None:
        """Unset the field entirely."""

    @abstractmethod
    def _field_info(self) -> FieldInfo | None:
        """Pydantic field metadata, or ``None`` for untyped containers."""

    @property
    def field_info(self) -> FieldInfo | None:
        return self._field_info()

    @property
    def is_list(self) -> bool:
        """Whether the *field* is list-valued (independent of its current value)."""
        if self._is_list is None:
            info = self.field_info
            if info is not None:
                self._is_list = contains_list_type(info.annotation)
            else:
                self._is_list = isinstance(self._read_field(), list)
        return self._is_list

    @property
    def cardinality(self) -> Cardinality:
        """Best-effort cardinality from a Pydantic ``FieldInfo``."""

        if self.field_info is None:
            return Cardinality(0, None if self.is_list else 1)

        minimum = 1 if self.field_info.is_required() else 0
        maximum: int | None = None if self.is_list else 1

        for constraint in self.field_info.metadata or ():
            min_len = getattr(constraint, "min_length", None)
            max_len = getattr(constraint, "max_length", None)
            if min_len is not None:
                minimum = max(minimum, int(min_len))
            if max_len is not None:
                maximum = (
                    int(max_len) if maximum is None else min(maximum, int(max_len))
                )

        return Cardinality(minimum, maximum)

    @property
    def fhir_type(self) -> str | None:
        """FHIR type name the slot expects, e.g. ``'HumanName'`` or ``'string'``."""
        info = self.field_info
        if info is None:
            return None
        model = get_fhir_model_from_field(info)
        return getattr(model, "_type", None) if model is not None else None

    @property
    def typed_choice(self) -> "tuple[TypeChoiceSpec, str] | None":
        """The type-choice element and type, when addressed through a typed name.

        ``Observation.valueQuantity`` gives the ``value[x]`` spec and ``'Quantity'``;
        any other location, including the base name ``Observation.value``, gives
        ``None``.
        """
        return None

    def exists(self) -> bool:
        """Whether the slot currently holds a value."""
        current = self._read_field()
        if self.index is None:
            return current is not None
        return isinstance(current, list) and 0 <= self.index < len(current)

    def construct(self) -> Any:
        """Instantiate the empty model this slot expects.

        Returns ``None`` for primitive slots, which need no container object.
        """
        info = self.field_info
        if info is None:
            return {} if self.kind == "key" else None
        model = get_fhir_model_from_field(info)
        if model is None:
            return None
        return model.model_construct()

    # -- read -------------------------------------------------------------- #

    def get(self) -> Any:
        """Return the value at this slot."""
        current = self._read_field()
        if self.index is None:
            return current
        if not isinstance(current, list):
            return current if self.index == 0 else None
        if 0 <= self.index < len(current):
            return current[self.index]
        return None

    def snapshot(self) -> Any:
        """Deep copy of the whole field, for transactional rollback."""
        return copy.deepcopy(self._read_field())

    def restore(self, snapshot: Any) -> None:
        """Undo every mutation since *snapshot* was taken."""
        self._write_field(snapshot)

    # -- write ------------------------------------------------------------- #

    def coerce(self, value: Any) -> Any:
        """Validate raw mappings into the model type the slot expects.

        Values that are not mappings, or slots without a model type (dict
        containers, primitives), are returned unchanged.
        """
        if isinstance(value, list):
            return [self.coerce(v) for v in value]
        if not isinstance(value, dict) or self.field_info is None:
            return value
        model = get_fhir_model_from_field(self.field_info)
        if isinstance(model, type) and issubclass(model, BaseModel):
            return model.model_validate(value)
        return value

    def set(self, value: Any) -> None:
        """Assign *value* to this slot.

        Scalar slot, list value: accepted only when the list has at most one
        element -- silently dropping the rest would hide a cardinality bug.
        List field addressed without an index: replaces the whole list.
        """
        self.ensure_container()
        value = self.coerce(value)
        current = self._read_field()

        if self.index is None:
            if not self.is_list and isinstance(value, list):
                if len(value) > 1:
                    raise FHIRPathEvaluationError(
                        f"Cannot assign {len(value)} values to single-valued "
                        f"element '{self.element}' (cardinality {self.cardinality})"
                    )
                value = value[0] if value else None
            elif self.is_list and value is not None and not isinstance(value, list):
                value = [value]
            self._write_field(value)
            return

        if not isinstance(current, list):
            # Indexed write into a slot that is not yet a list.
            if self.is_list:
                self._write_field(_pad(list(), self.index, value))
            elif self.index == 0:
                self._write_field(value)
            else:
                raise FHIRPathEvaluationError(
                    f"Cannot write index [{self.index}] of single-valued "
                    f"element '{self.element}'"
                )
            return

        if self.index < len(current):
            current[self.index] = value
        else:
            _pad(current, self.index, value)

    def delete(self) -> None:
        """Remove the value at this slot.

        Removing the last entry of a list unsets the field rather than leaving
        an empty array behind, which FHIR forbids in the JSON representation.
        """
        current = self._read_field()

        if self.index is None or not isinstance(current, list):
            self._remove_field()
            return

        if not 0 <= self.index < len(current):
            raise FHIRPathEvaluationError(
                f"Cannot delete index [{self.index}] of '{self.element}': "
                f"list has {len(current)} entries"
            )
        del current[self.index]
        if not current:
            self._remove_field()

    def insert(self, value: Any, at: int) -> None:
        """Insert *value* into the list at position *at*.

        *at* may equal the current length (append).  Negative indices are
        rejected: FHIRPatch indices are absolute.
        """
        if not self.is_list:
            raise FHIRPathEvaluationError(
                f"Cannot insert into single-valued element '{self.element}' "
                f"(cardinality {self.cardinality})"
            )
        if at < 0:
            raise FHIRPathEvaluationError(
                f"Insert index must be non-negative, got {at}"
            )

        value = self.coerce(value)
        current = self._read_field()
        if not isinstance(current, list):
            current = ensure_list(current) if current is not None else []
            self._write_field(current)
            current = self._read_field()

        if at > len(current):
            raise FHIRPathEvaluationError(
                f"Cannot insert at index [{at}] of '{self.element}': "
                f"list has {len(current)} entries"
            )
        current.insert(at, value)

    def move(self, source: int, destination: int) -> None:
        """Move the entry at *source* to *destination*, shifting the rest.

        Indices are interpreted against the list *before* the move, matching
        the FHIRPatch ``move`` semantics.
        """
        if not self.is_list:
            raise FHIRPathEvaluationError(
                f"Cannot reorder single-valued element '{self.element}'"
            )
        current = self._read_field()
        if not isinstance(current, list):
            raise FHIRPathEvaluationError(
                f"Cannot reorder '{self.element}': no list present"
            )
        size = len(current)
        for name, idx in (("source", source), ("destination", destination)):
            if not 0 <= idx < size:
                raise FHIRPathEvaluationError(
                    f"Move {name} index [{idx}] is out of range for "
                    f"'{self.element}' ({size} entries)"
                )
        if source == destination:
            return
        current.insert(destination, current.pop(source))

    # -- dunders ----------------------------------------------------------- #

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.canonical_path})"


def _pad(target: list, index: int, value: Any) -> list:
    """Extend *target* with ``None`` up to *index*, then place *value* there."""
    target.extend([None] * (index - len(target)))
    target.append(value)
    return target


class RootAccessor(ElementAccessor):
    """The read-only entry point of a chain: wraps the value an expression runs against."""

    __slots__ = ("value", "_value_model")
    kind = "root"

    def __init__(self, value: Any, model: type | None = None) -> None:
        super().__init__(None, "", "")
        self.value = value
        #: FHIR model class of a raw mapping *value*, if known (see DictAccessor).
        self._value_model = model

    @property
    def canonical_path(self) -> str:
        return _root_label(self.value)

    def get(self) -> Any:
        return self.value

    def exists(self) -> bool:
        return self.value is not None

    @property
    def is_list(self) -> bool:
        return False

    def _read_field(self) -> Any:
        return self.value

    def _write_field(self, value: Any) -> None:
        raise FHIRPathEvaluationError("Root resources cannot be modified")

    def _remove_field(self) -> None:
        raise FHIRPathEvaluationError("Root resources cannot be deleted")

    def _field_info(self) -> FieldInfo | None:
        return None

    def _declared_model(self) -> type | None:
        return self._value_model

    def construct(self) -> Any:
        return None

    def set(self, value: Any) -> None:
        self._write_field(value)

    def delete(self) -> None:
        self._remove_field()

    def insert(self, value: Any, at: int) -> None:
        self._write_field(value)

    def move(self, source: int, destination: int) -> None:
        self._write_field(None)

    def at(self, index: int | None) -> "ElementAccessor":
        return self


def _root_label(value: Any) -> str:
    """The leading segment of a location: the resource or datatype name."""
    if isinstance(value, Mapping):
        return str(value.get("resourceType", ""))
    declared = getattr(type(value), "_type", None) or getattr(value, "_type", None)
    if isinstance(declared, str):
        return declared
    return ""


class ModelAccessor(ElementAccessor):
    """Accessor for Pydantic FHIR models."""

    __slots__ = ("_model",)
    kind = "field"

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self._model: type | None = None

    def _read_field(self) -> Any:
        container = self.container
        return getattr(container, self.field, None) if container is not None else None

    def _write_field(self, value: Any) -> None:
        container = self.ensure_container()
        try:
            setattr(container, self.field, value)
        except Exception as exc:  # pydantic ValidationError, AttributeError, ...
            raise FHIRPathEvaluationError(
                f"Cannot assign to '{type(container).__name__}."
                f"{self.field}': {exc}"
            ) from exc

    def _remove_field(self) -> None:
        container = self.container
        if container is None:
            return
        info = self._field_info()
        if (
            info is None
            and self.field in getattr(container, "__pydantic_extra__", {})
            or {}
        ):
            del container.__pydantic_extra__[self.field]
            return
        if info is not None and info.is_required():
            raise FHIRPathEvaluationError(
                f"Cannot delete required element '{self.element}' "
                f"(cardinality {self.cardinality})"
            )
        self._write_field(None)

    def _field_info(self) -> FieldInfo | None:
        model = self._model
        if model is None:
            container = self.container
            model = type(container) if container is not None else None
        return getattr(model, "model_fields", {}).get(self.field)


class ChoiceAccessor(ModelAccessor):
    """Accessor for a type-choice element of a Pydantic FHIR model.

    Addressed through a typed name (``Observation.valueQuantity``), it reads the
    value only when it has that type, and writes, constructs and coerces values
    of that type.  Addressed through the base name (``Observation.value``), it
    reads whatever value is set but cannot write one: the type would be
    ambiguous.  Deleting through either name clears the element.
    """

    __slots__ = ("_spec", "_type_name")

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self._spec: TypeChoiceSpec | None = None
        self._type_name: str | None = None

    @staticmethod
    def resolve(
        model: type, field: str
    ) -> tuple[TypeChoiceSpec, str | None] | None:
        """The choice element and type a field name addresses, if it is one."""
        hit = resolve_type_choice_name(model, field)
        if hit is not None:
            return hit
        spec = get_type_choices(model).get(field)
        return (spec, None) if spec is not None else None

    def _member_class(self) -> type | None:
        if self._spec is None or self._type_name is None:
            return None
        if self._type_name not in self._spec.types:
            return None
        return self._spec._classes.get(self._type_name)

    def _field_info(self) -> FieldInfo | None:
        model = self._model
        if model is None:
            container = self.container
            model = type(container) if container is not None else None
        return getattr(model, "model_fields", {}).get(self._spec.field if self._spec else self.field)

    @property
    def is_list(self) -> bool:
        return False

    @property
    def typed_choice(self) -> "tuple[TypeChoiceSpec, str] | None":
        if self._spec is None or self._type_name is None:
            return None
        return self._spec, self._type_name

    def _choice_spec(self) -> "TypeChoiceSpec | None":
        return self._spec if self._type_name is None else None

    @property
    def fhir_type(self) -> str | None:
        member = self._member_class()
        if member is None:
            member = type(self.get()) if self.get() is not None else None
        return getattr(member, "_type", None) if member is not None else None

    def construct(self) -> Any:
        member = self._member_class()
        if member is None or not issubclass(member, BaseModel):
            return None
        return member.model_construct()

    def coerce(self, value: Any) -> Any:
        if isinstance(value, list):
            return [self.coerce(v) for v in value]
        member = self._member_class()
        if isinstance(value, dict) and member is not None:
            return member.model_validate(value)
        return value

    def _write_field(self, value: Any) -> None:
        if self._type_name is None and value is not None and self._spec is not None:
            raise FHIRPathEvaluationError(
                f"Cannot assign to type choice element '{self._spec.base}[x]' "
                f"through '{self.element}': the type is ambiguous. Use one of "
                f"{', '.join(self._spec.names)}."
            )
        super()._write_field(value)

    def _remove_field(self) -> None:
        container = self.container
        if container is None or self._spec is None:
            return
        if self._type_name is None:
            clear_type_choice(container, self._spec)
        else:
            self._write_field(None)

    def snapshot(self) -> Any:
        """Deep copy of the element whatever its type, for transactional rollback."""
        container = self.container
        if container is None or self._spec is None:
            return None
        return copy.deepcopy(getattr(container, self._spec.field, None))

    def restore(self, snapshot: Any) -> None:
        """Put back the element captured by `snapshot`, through its own typed name."""
        container = self.container
        if container is None or self._spec is None:
            return
        clear_type_choice(container, self._spec)
        type_name = self._spec.type_name_of(snapshot)
        if snapshot is not None and type_name is not None:
            setattr(container, self._spec.name_for(type_name), snapshot)


class DictAccessor(ElementAccessor):
    """Accessor for plain mappings -- raw JSON and non-FHIR data.

    Untyped, so ``is_list`` and ``cardinality`` are inferred from the value
    that happens to be present.

    When the FHIR model of the mapping is known (from its ``resourceType`` and
    the FHIR release, or from the field it was reached through), type-choice
    elements are resolved like on models: the base name (``value``) finds the
    typed key that is present (``valueQuantity``), and typed names are
    reported through `typed_choice`.
    """

    __slots__ = ("_value_model", "_typed_choice", "_base_choice")
    kind = "key"

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        #: FHIR model class of the value at this location, if known.
        self._value_model: type | None = None
        self._typed_choice: tuple[TypeChoiceSpec, str] | None = None
        #: The type-choice element addressed through its base name, if any.
        self._base_choice: TypeChoiceSpec | None = None

    @classmethod
    def resolve(
        cls,
        parent: ElementAccessor,
        element: str,
        container: Mapping,
        model: type | None,
    ) -> "DictAccessor":
        """Accessor for *element* of the mapping *container*, whose model is *model*."""
        field = resolve_field(container, element) or element
        if model is None:
            return cls(parent, element, field)

        specs = get_type_choices(model)
        spec = specs.get(element) or next(
            (spec for spec in specs.values() if spec.base == element), None
        )
        if spec is not None:
            # The base name addresses whichever typed key is present.
            for type_name in spec.types:
                name = spec.name_for(type_name)
                for key in (name, f"_{name}"):
                    if key in container:
                        accessor = cls(parent, element, key)
                        accessor._value_model = spec._classes.get(type_name)
                        accessor._base_choice = spec
                        return accessor
            accessor = cls(parent, element, element)
            accessor._base_choice = spec
            return accessor

        accessor = cls(parent, element, field)
        hit = resolve_type_choice_name(model, element)
        if hit is not None:
            accessor._typed_choice = hit
            accessor._value_model = hit[0]._classes.get(hit[1])
            return accessor
        # A primitive's `_` key (`_active`) has the primitive's model, which
        # declares its `id` and `extension`.
        info = _model_field_info(model, field.removeprefix("_"))
        if info is not None:
            accessor._value_model = get_fhir_model_from_field(info)
        return accessor

    @property
    def typed_choice(self) -> "tuple[TypeChoiceSpec, str] | None":
        return self._typed_choice

    def _choice_spec(self) -> "TypeChoiceSpec | None":
        return self._base_choice

    def _declared_model(self) -> type | None:
        return self._value_model

    def _primitive_element_sibling(self, value: Any) -> "DictAccessor | None":
        """The accessor of the JSON key holding this primitive's `id` and `extension`.

        FHIR JSON keeps them under the key prefixed with `_` (`_birthDate`,
        entry by entry for lists), next to the primitive value itself. Returns
        `None` when this location does not hold a primitive JSON value, or holds
        none and has no such key.
        """
        if self.field.startswith("_") or not (
            value is None or isinstance(value, _JSON_PRIMITIVES)
        ):
            return None
        key = f"_{self.field}"
        if value is None:
            container = self.container
            if not isinstance(container, Mapping) or key not in container:
                return None
        sibling = DictAccessor(
            self.parent, self.element, key, index=self.index, is_list=self.is_list
        )
        # The primitive's model declares the types of `id` and `extension`.
        sibling._value_model = self._value_model
        return sibling

    def valueless_primitive(self) -> Any:
        """The primitive here when FHIR JSON gives it no value, only an `id` or extensions.

        In FHIR JSON such a primitive has no (or a `null`) value, and its
        `_`-prefixed key holds its elements (`"given": [null, "James"]` with
        `"_given": [{"extension": [...]}]`). Returns it as its (declared) FHIR
        primitive model without a value, or a list of them (`None` where the
        entry has no elements) for a list-valued location addressed without an
        index. Returns `None` when there is no such primitive.
        """
        from fhircraft.fhir.resources.base import FHIRPrimitiveModel

        model = self._value_model
        if not (isinstance(model, type) and issubclass(model, FHIRPrimitiveModel)):
            return None
        if self.field.startswith("_"):
            # The value key is absent, so this location addresses the `_` key itself.
            elements = self.get()
        else:
            sibling = self._primitive_element_sibling(None)
            elements = sibling.get() if sibling is not None else None
        if isinstance(elements, list) and self.index is None:
            return [_valueless_primitive(model, entry) for entry in elements]
        return _valueless_primitive(model, elements)

    def typed_value(self, value: Any) -> Any:
        """*value*, read from this location, as an instance of its declared FHIR primitive model.

        A raw JSON primitive does not tell its FHIR type: `"2001-05-06"` is a
        `dateTime` in `Period.start` and a `date` in `Patient.birthDate`. Its
        model gives it that type, as on models, so operators and functions
        convert it like the primitive of a model (the JSON number `185` in a
        `decimal` is a Decimal, not an Integer). Other values, values whose
        location declares no primitive model, and values that are not valid
        for it are returned unchanged.
        """
        from fhircraft.fhir.resources.base import FHIRPrimitiveModel

        if not isinstance(value, _JSON_PRIMITIVES):
            return value
        # A primitive member of a type-choice element is declared by its annotation
        # (`Annotated[str | DateTime, ...]`).
        model = next(
            (
                arg
                for arg in _get_deepest_args(self._value_model)
                if isinstance(arg, type) and issubclass(arg, FHIRPrimitiveModel)
            ),
            None,
        )
        if model is None:
            return value
        try:
            return model.model_validate(value)
        except ValidationError:
            return value

    def element_value(self) -> Any:
        if self.field.startswith("_"):
            primitive = self.valueless_primitive()
            if primitive is not None:
                return primitive
        return super().element_value()

    def _read_field(self) -> Any:
        container = self.container
        return container.get(self.field) if isinstance(container, Mapping) else None

    def _write_field(self, value: Any) -> None:
        container = self.ensure_container()
        if not isinstance(container, MutableMapping):
            raise FHIRPathEvaluationError(
                f"Cannot assign to key '{self.field}' of an immutable mapping"
            )
        container[self.field] = value

    def _remove_field(self) -> None:
        container = self.container
        if container is None:
            return
        if not isinstance(container, MutableMapping):
            raise FHIRPathEvaluationError(
                f"Cannot delete key '{self.field}' of an immutable mapping"
            )
        container.pop(self.field, None)

    def _field_info(self) -> FieldInfo | None:
        return None


#: The elements of a primitive, kept apart from its value in FHIR JSON.
_PRIMITIVE_ELEMENT_CHILDREN = frozenset({"id", "extension"})

#: The Python types of primitive values in FHIR JSON (decimals parsed as Decimal).
_JSON_PRIMITIVES = (str, bool, int, float, Decimal)


def _valueless_primitive(model: type, elements: Any) -> Any:
    """An instance of the primitive *model* with the JSON *elements* (`id`, `extension`) and no value."""
    if not isinstance(elements, Mapping) or not any(
        elements.get(name) not in (None, []) for name in _PRIMITIVE_ELEMENT_CHILDREN
    ):
        return None
    return model.model_construct(
        **{name: elements[name] for name in _PRIMITIVE_ELEMENT_CHILDREN if name in elements}
    )


def _model_field_info(model: type, key: str) -> FieldInfo | None:
    """The field of *model* a JSON key addresses (field name, keyword-safe name or alias)."""
    fields = getattr(model, "model_fields", {})
    info = fields.get(key) or fields.get(f"{key}_")
    if info is not None:
        return info
    return next(
        (
            info
            for info in fields.values()
            if info.alias == key or info.serialization_alias == key
        ),
        None,
    )


def _mapping_model(slot: ElementAccessor, container: Mapping) -> type | None:
    """The FHIR model class of a raw mapping reached through *slot*, if known.

    A ``resourceType`` wins over the declared model, so that contained and
    bundled resources (declared as ``Resource``) resolve to their own type.
    """
    declared = getattr(slot, "_value_model", None)
    resource_type = container.get("resourceType")
    release = getattr(declared, "_fhir_release", None)
    if isinstance(resource_type, str) and release:
        resolved = mapping_model_for(container, release)
        if resolved is not None:
            return resolved
    return declared


def mapping_model_for(container: Any, release: Any) -> type | None:
    """The FHIR model class of a raw resource mapping, from its ``resourceType``."""
    if not isinstance(container, Mapping) or not isinstance(release, str):
        return None
    resource_type = container.get("resourceType")
    if not isinstance(resource_type, str):
        return None
    from fhircraft.fhir.resources.datatypes.registry import get_fhir_type

    try:
        return get_fhir_type(resource_type, release, fail_if_not_found=False)
    except Exception:  # unsupported release or unknown type: stay untyped
        return None
