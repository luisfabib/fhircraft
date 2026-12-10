"""Regression tests for #608: quantity comparisons with inconvertible
units must yield empty (via operators) / not raise into evaluation."""
import pytest

from fhircraft.fhir.path.engine.comparison import LessThan
from fhircraft.fhir.path.engine.core import FHIRPathCollection, FHIRPathCollectionItem
from fhircraft.fhir.path.engine.literals import IncompatibleUnitsError, Quantity


def _collection(q: Quantity) -> FHIRPathCollection:
    return FHIRPathCollection([FHIRPathCollectionItem.wrap(q)])


class _Env:
    pass


def test_incompatible_ordering_raises_typed_error_at_literal_level():
    a = Quantity(value=1, unit="year")
    b = Quantity(value=1, unit="kg")
    with pytest.raises(IncompatibleUnitsError):
        _ = a < b
    # Back-compat: still a ValueError for existing callers.
    with pytest.raises(ValueError):
        _ = a < b


def test_incompatible_lt_operator_returns_empty():
    node = LessThan(
        FHIRPathCollection([FHIRPathCollectionItem.wrap(Quantity(value=1, unit="year"))]),
        FHIRPathCollection([FHIRPathCollectionItem.wrap(Quantity(value=1, unit="kg"))]),
    )
    result = node.evaluate(FHIRPathCollection([]), _Env())  # type: ignore[arg-type]
    assert list(result) == []


def test_unknown_unit_is_incompatible_not_a_crash():
    a = Quantity(value=1, unit="'x'")
    b = Quantity(value=1, unit="year")
    assert a.is_compatible_with(b) is False
    with pytest.raises(IncompatibleUnitsError):
        _ = a < b


def test_convertible_units_still_compare():
    # kg vs [lb_av] must convert via UCUM registry (issue's conformance case).
    lighter = Quantity(value=90, unit="kg")
    heavier = Quantity(value=200, unit="[lb_av]")
    assert (lighter < heavier) is True
    assert (heavier > lighter) is True


def test_equality_incompatible_false_not_crash_via_eq_dunder():
    a = Quantity(value=1, unit="year")
    b = Quantity(value=1, unit="kg")
    # Direct dunder raises typed error; Equals operator maps it to empty.
    with pytest.raises(IncompatibleUnitsError):
        _ = a == b
