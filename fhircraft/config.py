"""
FHIRcraft Global Configuration
"""

import dataclasses
import os
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, field
from typing import Sequence, FrozenSet, Generator, Literal

from fhircraft.fhir.terminology import TerminologyService

__all__ = [
    "FhircraftConfig",
    "get_config",
    "configure",
    "override_config",
    "disable_constraint",
    "enable_constraint",
    "reset_config",
    "load_config_from_env",
]

_VALID_MODES = ("strict", "lenient", "skip")
_UNSET = object()


@dataclass(frozen=True)
class FhircraftConfig:
    """Global configuration for FHIRcraft.

    Attributes:
        disable_validation_warnings: Disable all validation warnings globally.
        disable_fhir_warnings: Disable only FHIR warning-severity issues, keep errors.
        disable_fhir_errors: Disable error-level constraints (use with extreme caution).
        disabled_fhir_constraints: Set of constraint keys to disable (e.g., 'dom-6').
        validation_mode: Validation mode - 'strict', 'lenient', or 'skip'.
            - strict: All validations enabled (default)
            - lenient: Convert errors to warnings
            - skip: Disable all validations
        fhirpath_typed_choice_names: Allow the typed names of type-choice elements
            (`Observation.valueQuantity`) in FHIRPath queries. FHIRPath for FHIR only
            allows the base name (`Observation.value`, filtered with `ofType()`), so
            typed names raise an error by default.
        fhirpath_unknown_elements: Allow elements that the type of their input does
            not define (`Patient.namexyz`) in FHIRPath queries, evaluating them to
            an empty collection. FHIRPath treats them as errors, so they raise an
            error by default.
        fhirpath_unordered_subsetting: Allow order-dependent FHIRPath functions
            (`first()`, `last()`, `tail()`, `skip()`, `take()` and the indexer) on
            collections derived from `children()` or `descendants()`, whose order
            is undefined. They raise an error by default.
    """

    disable_validation_warnings: bool = False
    disable_fhir_warnings: bool = False
    disable_fhir_errors: bool = False
    disabled_fhir_constraints: FrozenSet[str] = field(default_factory=frozenset)
    validation_mode: Literal["strict", "lenient", "skip"] = "strict"
    fhirpath_typed_choice_names: bool = False
    fhirpath_unknown_elements: bool = False
    fhirpath_unordered_subsetting: bool = False
    terminology_service: TerminologyService | None = field(
        default=None, compare=False, hash=False, repr=False
    )

    def __post_init__(self) -> None:
        # Coerce mutable set to frozenset so the type contract is always satisfied
        if isinstance(self.disabled_fhir_constraints, set):
            object.__setattr__(
                self,
                "disabled_fhir_constraints",
                frozenset(self.disabled_fhir_constraints),
            )
        if self.validation_mode not in _VALID_MODES:
            raise ValueError(
                f"Invalid validation mode {self.validation_mode!r}. "
                f"Must be one of: {', '.join(_VALID_MODES)}"
            )


# Thread-safe context variable for configuration.
# Uses None as default to avoid sharing a single instance across all contexts
# that have never called set_config().
_config_context: ContextVar[FhircraftConfig | None] = ContextVar(
    "fhircraft_config", default=None
)
_DEFAULT_CONFIG = FhircraftConfig()


def get_config() -> FhircraftConfig:
    """Get the current FHIRcraft configuration.

    Returns:
        FhircraftConfig: The current configuration instance.
    """
    config = _config_context.get()
    return config if config is not None else _DEFAULT_CONFIG


def configure(
    *,
    disable_validation_warnings: bool | None = None,
    disable_fhir_warnings: bool | None = None,
    disable_fhir_errors: bool | None = None,
    disabled_fhir_constraints: Sequence[str] | None = None,
    validation_mode: Literal["strict", "lenient", "skip"] | None = None,
    fhirpath_typed_choice_names: bool | None = None,
    fhirpath_unknown_elements: bool | None = None,
    fhirpath_unordered_subsetting: bool | None = None,
    terminology_service: TerminologyService | None | object = _UNSET,
) -> None:
    """Configure FHIRcraft settings.

    All parameters are optional; only the ones provided will be changed.
    Unspecified parameters retain their current values.

    Args:
        disable_validation_warnings: Disable all validation warnings globally.
        disable_fhir_warnings: Disable only FHIR warning-severity issues, keep errors.
        disable_fhir_errors: Disable error-level constraints (use with extreme caution).
        disabled_fhir_constraints: Set of constraint keys to disable (e.g., {'dom-6'}).
        validation_mode: Validation mode - 'strict', 'lenient', or 'skip'.
        fhirpath_typed_choice_names: Allow typed names of type-choice elements
            (`Observation.valueQuantity`) in FHIRPath queries.
        fhirpath_unknown_elements: Allow elements that the type of their input does
            not define (`Patient.namexyz`) in FHIRPath queries, which then give an
            empty collection.
        fhirpath_unordered_subsetting: Allow order-dependent functions (`first()`,
            `skip()`, `[0]`, ...) on collections derived from `children()` or
            `descendants()` in FHIRPath queries.
    """
    current = get_config()
    updates = {
        k: v
        for k, v in {
            "disable_validation_warnings": disable_validation_warnings,
            "disable_fhir_warnings": disable_fhir_warnings,
            "disable_fhir_errors": disable_fhir_errors,
            "disabled_fhir_constraints": disabled_fhir_constraints,
            "validation_mode": validation_mode,
            "fhirpath_typed_choice_names": fhirpath_typed_choice_names,
            "fhirpath_unknown_elements": fhirpath_unknown_elements,
            "fhirpath_unordered_subsetting": fhirpath_unordered_subsetting,
        }.items()
        if v is not None
    }
    if terminology_service is not _UNSET:
        updates["terminology_service"] = terminology_service
    _config_context.set(dataclasses.replace(current, **updates))


@contextmanager
def override_config(
    *,
    disable_validation_warnings: bool | None = None,
    disable_fhir_warnings: bool | None = None,
    disable_fhir_errors: bool | None = None,
    disabled_fhir_constraints: Sequence[str] | None = None,
    validation_mode: Literal["strict", "lenient", "skip"] | None = None,
    fhirpath_typed_choice_names: bool | None = None,
    fhirpath_unknown_elements: bool | None = None,
    fhirpath_unordered_subsetting: bool | None = None,
    terminology_service: TerminologyService | None | object = _UNSET,
) -> Generator[FhircraftConfig, None, None]:
    """Context manager for temporary configuration changes.

    All parameters are optional; only the ones provided will be changed within
    the context block. Previous configuration is automatically restored on exit,
    even if an exception occurs.

    Args:
        disable_validation_warnings: Disable all validation warnings globally.
        disable_fhir_warnings: Disable only FHIR warning-severity issues, keep errors.
        disable_fhir_errors: Disable error-level constraints (use with extreme caution).
        disabled_fhir_constraints: Set of constraint keys to disable (e.g., {'dom-6'}).
        validation_mode: Validation mode - 'strict', 'lenient', or 'skip'.
        fhirpath_typed_choice_names: Allow typed names of type-choice elements
            (`Observation.valueQuantity`) in FHIRPath queries.
        fhirpath_unknown_elements: Allow elements that the type of their input does
            not define (`Patient.namexyz`) in FHIRPath queries, which then give an
            empty collection.
        fhirpath_unordered_subsetting: Allow order-dependent functions (`first()`,
            `skip()`, `[0]`, ...) on collections derived from `children()` or
            `descendants()` in FHIRPath queries.

    Yields:
        config (FhircraftConfig): The temporary configuration.
    """
    old_config = get_config()
    updates = {
        k: v
        for k, v in {
            "disable_validation_warnings": disable_validation_warnings,
            "disable_fhir_warnings": disable_fhir_warnings,
            "disable_fhir_errors": disable_fhir_errors,
            "disabled_fhir_constraints": disabled_fhir_constraints,
            "validation_mode": validation_mode,
            "fhirpath_typed_choice_names": fhirpath_typed_choice_names,
            "fhirpath_unknown_elements": fhirpath_unknown_elements,
            "fhirpath_unordered_subsetting": fhirpath_unordered_subsetting,
        }.items()
        if v is not None
    }
    if terminology_service is not _UNSET:
        updates["terminology_service"] = terminology_service
    new_config = dataclasses.replace(
        old_config,
        **updates,
    )
    token = _config_context.set(new_config)
    try:
        yield new_config
    finally:
        _config_context.reset(token)


def disable_constraint(*constraint_keys: str) -> None:
    """Disable specific validation constraints by their keys.

    Creates a new configuration with the given keys added to
    `disabled_fhir_constraints`; the change is visible to the current context
    only and does not escape a surrounding `override_config` block.

    Args:
        *constraint_keys: One or more constraint keys to disable (e.g., 'dom-6').
    """
    config = get_config()
    _config_context.set(
        dataclasses.replace(
            config,
            disabled_fhir_constraints=config.disabled_fhir_constraints
            | frozenset(constraint_keys),
        )
    )


def enable_constraint(*constraint_keys: str) -> None:
    """Re-enable specific validation constraints by their keys.

    Args:
        *constraint_keys: One or more constraint keys to re-enable.
    """
    config = get_config()
    _config_context.set(
        dataclasses.replace(
            config,
            disabled_fhir_constraints=config.disabled_fhir_constraints
            - frozenset(constraint_keys),
        )
    )


def reset_config() -> None:
    """Reset configuration to default values.

    This is useful for testing or when you want to clear all
    configuration changes.
    """
    _config_context.set(None)


def load_config_from_env() -> None:
    """Load configuration from environment variables.

    Supported environment variables:
        - FHIRCRAFT_DISABLE_WARNINGS: 'true' to disable all validation warnings
        - FHIRCRAFT_VALIDATION_MODE: 'strict', 'lenient', or 'skip'
        - FHIRCRAFT_DISABLED_CONSTRAINTS: Comma-separated constraint keys
        - FHIRCRAFT_FHIRPATH_TYPED_CHOICE_NAMES: 'true' to allow typed names of
          type-choice elements in FHIRPath queries
        - FHIRCRAFT_FHIRPATH_UNKNOWN_ELEMENTS: 'true' to allow elements that their
          input's type does not define in FHIRPath queries
        - FHIRCRAFT_FHIRPATH_UNORDERED_SUBSETTING: 'true' to allow order-dependent
          FHIRPath functions on results of `children()` and `descendants()`
    """
    kwargs: dict = {}

    if os.getenv("FHIRCRAFT_DISABLE_WARNINGS", "").lower() == "true":
        kwargs["disable_validation_warnings"] = True

    validation_mode = os.getenv("FHIRCRAFT_VALIDATION_MODE", "").lower()
    if validation_mode in _VALID_MODES:
        kwargs["validation_mode"] = validation_mode

    disabled_constraints = os.getenv("FHIRCRAFT_DISABLED_CONSTRAINTS", "")
    if disabled_constraints:
        kwargs["disabled_fhir_constraints"] = frozenset(
            key.strip() for key in disabled_constraints.split(",")
        )

    if os.getenv("FHIRCRAFT_FHIRPATH_TYPED_CHOICE_NAMES", "").lower() == "true":
        kwargs["fhirpath_typed_choice_names"] = True

    if os.getenv("FHIRCRAFT_FHIRPATH_UNKNOWN_ELEMENTS", "").lower() == "true":
        kwargs["fhirpath_unknown_elements"] = True

    if os.getenv("FHIRCRAFT_FHIRPATH_UNORDERED_SUBSETTING", "").lower() == "true":
        kwargs["fhirpath_unordered_subsetting"] = True

    if kwargs:
        configure(**kwargs)

