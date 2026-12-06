from types import SimpleNamespace

import pytest

from tests.conformance import verify_run


def test_full_coverage_handles_duplicate_names_and_detects_missing(monkeypatch):
    case = SimpleNamespace(
        release="R4", group="Basics", name="duplicate", expression="1",
        input_file=None, invalid=None, mode=None,
        outputs=[SimpleNamespace(type="integer", value="1")],
    )
    other = SimpleNamespace(**{**vars(case), "expression": "2"})
    monkeypatch.setattr(verify_run, "load_fhirpath_cases", lambda: [case, other])

    def item(expression, kind):
        return {
            "release": "R4", "suite": "Basics", "case": "duplicate",
            "input_kind": kind, "expression": expression, "input_file": None,
            "invalid": None, "mode": None,
            "expected": [{"type": "integer", "value": "1"}],
        }

    results = [item(expr, kind) for expr in ("1", "2") for kind in ("model", "dict")]
    verify_run.verify_run({"results": results})
    results[-1] = item("1", "dict")
    with pytest.raises(ValueError, match="1 missing, 1 unexpected"):
        verify_run.verify_run({"results": results})
