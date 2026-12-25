"""FHIRPath environment management utilities."""

from __future__ import annotations
from typing import Any, Dict, Iterator

from pydantic_core import PydanticUndefined

from fhircraft.exceptions import FHIRPathEvaluationError

FHIRPATH_ENV_PREFIX = "%"
FHIRPATH_CONTEXT_PREFIX = "$"

# Dynamic FHIR environment variables: `%vs-[name]` and `%ext-[name]` resolve to the
# canonical URL of the core value set or extension named `[name]`.
# (https://hl7.org/fhir/fhirpath.html#variables)
FHIRPATH_DYNAMIC_VARIABLES = {
    "vs-": "http://hl7.org/fhir/ValueSet/",
    "ext-": "http://hl7.org/fhir/StructureDefinition/",
}


def _normalize_environmental_key(key: str) -> str:
    """Return `key` with the `%` prefix and without identifier delimiters (`` %`sct` `` is `%sct`)."""
    if key.startswith(FHIRPATH_ENV_PREFIX):
        key = key[len(FHIRPATH_ENV_PREFIX) :]
    if len(key) >= 2 and key.startswith("`") and key.endswith("`"):
        key = key[1:-1]
    return f"{FHIRPATH_ENV_PREFIX}{key}"


def _resolve_dynamic_variable(key: str) -> str | None:
    """Return the canonical URL of a `%vs-[name]` or `%ext-[name]` variable, or `None`."""
    name = key[len(FHIRPATH_ENV_PREFIX) :]
    for prefix, base_url in FHIRPATH_DYNAMIC_VARIABLES.items():
        if name.startswith(prefix) and len(name) > len(prefix):
            return f"{base_url}{name[len(prefix):]}"
    return None


class FHIRPathEnvironment:
    """
    Mutable container for FHIRPath engine environment.

    Distinguishes between:
    - Environmental variables (%): Set once per query/patch, rarely changed
      Examples: %resource, %context, %fhirRelease, custom %variables
      `%vs-[name]` and `%ext-[name]` resolve to core canonical URLs unless set explicitly.
    - Contextual variables ($): Updated frequently during traversal
      Examples: $this, $index, $total
    """

    __slots__ = ("_environmental", "_contextual")

    def __init__(
        self,
        environmental: Dict[str, Any] | None = None,
        contextual: Dict[str, Any] | None = None,
    ) -> None:
        object.__setattr__(self, "_environmental", dict(environmental or {}))
        object.__setattr__(self, "_contextual", dict(contextual or {}))

    # -- Convenience methods ------------------------------------
    def get(self, key: str, default: Any = PydanticUndefined) -> Any:
        """Get value by identifier (with prefixes)"""
        if key.startswith(FHIRPATH_ENV_PREFIX):
            key = _normalize_environmental_key(key)
            if key in self._environmental:
                return self._environmental[key]
            dynamic_value = _resolve_dynamic_variable(key)
            if dynamic_value is not None:
                return dynamic_value
            if default is not PydanticUndefined:
                return default
            raise FHIRPathEvaluationError(
                f"FHIRPath environment variable '{key}' not found in current environment"
            )
        elif key.startswith(FHIRPATH_CONTEXT_PREFIX):
            value = self._contextual.get(key, default)
            if value is not PydanticUndefined:
                return value
            raise FHIRPathEvaluationError(
                f"FHIRPath context variable '{key}' not found in current environment"
            )
        else:
            raise FHIRPathEvaluationError(
                f"Invalid key prefix for '{key}'. Expected '{FHIRPATH_ENV_PREFIX}' or '{FHIRPATH_CONTEXT_PREFIX}'."
            )

    def set_environmental(self, key: str, value: Any) -> None:
        """Set environmental variable."""
        self._environmental[_normalize_environmental_key(key)] = value

    def set_contextual(self, key: str, value: Any) -> None:
        """Set contextual variable."""
        if not key.startswith(FHIRPATH_CONTEXT_PREFIX):
            key = f"{FHIRPATH_CONTEXT_PREFIX}{key}"
        self._contextual[key] = value

    def delete_environmental(self, key: str) -> None:
        """Remove environmental variable."""
        self._environmental.pop(_normalize_environmental_key(key), None)

    def delete_contextual(self, key: str) -> None:
        """Remove contextual variable."""
        if not key.startswith(FHIRPATH_CONTEXT_PREFIX):
            key = f"{FHIRPATH_CONTEXT_PREFIX}{key}"
        self._contextual.pop(key, None)

    def update_environmental(
        self, skip_if_present: bool = False, **variables: Any
    ) -> None:
        """Update multiple environmental variables at once."""
        for key, value in variables.items():
            if skip_if_present and _normalize_environmental_key(key) in self._environmental:
                continue
            self.set_environmental(key, value)

    def update_contextual(self, **variables: Any) -> None:
        """Update multiple contextual variables at once."""
        for key, value in variables.items():
            self.set_contextual(key, value)

    def clear_environmental(self) -> None:
        """Remove all environmental variables."""
        self._environmental.clear()

    def clear_contextual(self) -> None:
        """Remove all contextual variables."""
        self._contextual.clear()

    def with_context(
        self, item: Any, index: int | None = None
    ) -> "FHIRPathEnvironment":
        """
        Return a NEW environment with `$this` and `$index` set for the evaluation
        of the arguments of a scoped function. If `index` is `None`, `$index` is
        left undefined (as for functions that do not iterate over their input).
        Does not mutate self.
        """
        # Create shallow copy of dicts, modify contextual
        new_env = FHIRPathEnvironment(
            environmental=dict(self._environmental),
            contextual=dict(self._contextual),
        )
        new_env.set_contextual("$this", item)
        if index is None:
            new_env.delete_contextual("$index")
        else:
            new_env.set_contextual("$index", index)
        return new_env

    def scoped_context_collection(self, default: Any = None) -> Any:
        """
        Return the `$this` variable (the input of the evaluation entrypoint) as a collection.
        Falls back to `default` if the engine entrypoint did not set `$this`.
        """
        from fhircraft.fhir.path.collection import FHIRPathCollection

        context = self._contextual.get(f"{FHIRPATH_CONTEXT_PREFIX}this", None)
        if context is None:
            return default
        if isinstance(context, FHIRPathCollection):
            return context
        return FHIRPathCollection.wrap(context)

    def context_collection(self, default: Any = None) -> Any:
        """
        Return the `%context` variable (the input of the evaluation entrypoint) as a collection.
        Falls back to `default` if the engine entrypoint did not set `%context`.
        """
        from fhircraft.fhir.path.collection import FHIRPathCollection

        context = self._environmental.get(f"{FHIRPATH_ENV_PREFIX}context", None)
        if context is None:
            return default
        if isinstance(context, FHIRPathCollection):
            return context
        return FHIRPathCollection.wrap(context)

    def with_fhir_environment(self, item: Any) -> "FHIRPathEnvironment":
        """
        Return a new environment with FHIR-specific variables for an evaluation.
        Does not mutate self. Traversal preserves these variables.
        """

        resource = getattr(item, "_resource", None)
        root_resource = getattr(item, "_root_resource", None)
        fhir_release = getattr(item, "_fhir_release", None)
        if isinstance(item, dict) and item.get("resourceType"):
            resource = item
            root_resource = item

        # Create shallow copy of dicts, modify contextual
        new_env = self.copy()
        new_env.update_environmental(
            skip_if_present=True,
            ucum="http://unitsofmeasure.org",
            loinc="http://loinc.org",
            sct="http://snomed.info/sct",
            context=item,
            resource=resource,
            rootResource=root_resource,
            fhirRelease=fhir_release,
        )
        return new_env

    # -- Factory methods ----------------------------------------------------------
    def copy(self) -> "FHIRPathEnvironment":
        """Create a copy of the current environment."""
        new_env = type(self)(
            environmental=dict(self._environmental),
            contextual=dict(self._contextual),
        )
        return new_env

    @classmethod
    def empty(cls) -> "FHIRPathEnvironment":
        """Create an environment with no variables."""
        return cls()

    @classmethod
    def from_environmental(cls, **variables: Any) -> "FHIRPathEnvironment":
        """Convenient factory for base environment."""
        env = cls()
        env.update_environmental(**variables)
        return env

    # -----------------------------------------------------------------------
    # Dunder methods for mapping-like access
    # -----------------------------------------------------------------------

    def __getitem__(self, key: str) -> Any:
        """Get any variable (checks both namespaces, prefers environmental)."""
        if key in self._environmental:
            return self._environmental[key]
        if key in self._contextual:
            return self._contextual[key]
        raise KeyError(f"Variable '{key}' not found")

    def __contains__(self, key: str) -> bool:
        return key in self._environmental or key in self._contextual

    def __len__(self) -> int:
        return len(self._environmental) + len(self._contextual)

    def __iter__(self) -> Iterator[str]:
        # Yield all keys
        yield from self._environmental.keys()
        yield from self._contextual.keys()

    def __repr__(self) -> str:
        envs = {k: type(v).__name__ for k, v in self._environmental.items()}
        ctxs = {k: type(v).__name__ for k, v in self._contextual.items()}
        return f"FHIRPathEnvironment(env={envs}, " f"ctx={ctxs})"
