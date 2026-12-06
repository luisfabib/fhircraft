import json
import subprocess
import sys
from pathlib import Path

import pytest

from tests.conformance.report import render_report


def _result(suite, release, case, kind, outcome):
    return {
        "suite": suite,
        "release": release,
        "case_id": f"{release}/{suite}/{case}",
        "input_kind": kind,
        "outcome": outcome,
    }


@pytest.fixture
def ledger():
    return {
        "schema": 1,
        "run_id": "example",
        "created_at": "2026-01-01T00:00:00+00:00",
        "metadata": {
            "fhircraft": "1.0",
            "pytest": "9.0",
            "corpora": {"fhir-test-cases": "1.9"},
            "validator": {"terminology": "7.4"},
        },
        "results": [
            _result("Basics", "R4", "one", "model", "passed"),
            _result("Basics", "R4", "one", "dict", "failed"),
            _result("Basics", "R4", "two", "model", "xfailed"),
            _result("Basics", "R4", "two", "dict", "skipped"),
            _result("Other", "R5", "three", "model", "xpassed"),
        ],
    }


def test_matrix_counts_rates_and_missing_cells(ledger):
    report = render_report(ledger)
    assert "| Suite | R4 | R5 |" in report
    assert (
        "| Basics | 1/4 (50.0%); F 1, XF 1, XP 0, S 1 | not recorded |"
        in report
    )
    assert "| Other | not recorded | 0/1 (0.0%); F 0, XF 0, XP 1, S 0 |" in report
    assert "| **Total** | 1/4 (50.0%); F 1, XF 1, XP 0, S 1 |" in report
    assert "fhir-test-cases: 1.9" in report
    assert "terminology: 7.4 (no validator execution implied)" in report


def test_filter_input_kind_and_zero_assessed(ledger):
    report = render_report(ledger, "model")
    assert "| Basics | 1/2 (100.0%); F 0, XF 1, XP 0, S 0 |" in report
    report = render_report(ledger, "dict")
    assert "| Basics | 0/2 (0.0%); F 1, XF 0, XP 0, S 1 |" in report
    ledger["results"] = [_result("Basic", "R4", "one", "model", "xfailed")]
    assert "0/1 (n/a); F 0, XF 1, XP 0, S 0" in render_report(ledger)
    with pytest.raises(ValueError, match="No results"):
        render_report(ledger, "dict")


def test_counts_repeated_case_ids_and_rejects_unknown_outcome(ledger):
    ledger["results"].append(ledger["results"][0].copy())
    assert "| Basics | 2/5 (66.7%); F 1, XF 1, XP 0, S 1 |" in render_report(ledger)
    ledger["results"].pop()
    ledger["results"][0]["outcome"] = "unknown"
    with pytest.raises(ValueError, match="unsupported"):
        render_report(ledger)


def test_escape_table_content(ledger):
    ledger["results"][0]["suite"] = "a|b\nc"
    assert "| a\\|b c |" in render_report(ledger)


def test_cli_stdout_file_and_errors(tmp_path, ledger):
    project = Path(__file__).resolve().parents[2]
    source = tmp_path / "run.json"
    source.write_text(json.dumps(ledger), encoding="utf-8")
    command = [sys.executable, "-m", "tests.conformance.report"]
    result = subprocess.run(
        [*command, str(source), "--input-kind", "model"],
        cwd=project, text=True, capture_output=True,
    )
    assert result.returncode == 0, result.stderr
    assert "| Basics | 1/2 (100.0%)" in result.stdout

    output = tmp_path / "matrix.md"
    result = subprocess.run(
        [*command, str(source), "-o", str(output)],
        cwd=project, text=True, capture_output=True,
    )
    assert result.returncode == 0, result.stderr
    assert output.read_text(encoding="utf-8") == render_report(ledger)

    original = source.read_text(encoding="utf-8")
    result = subprocess.run(
        [*command, str(source), "-o", str(source)],
        cwd=project, text=True, capture_output=True,
    )
    assert result.returncode != 0
    assert "must not overwrite" in result.stderr
    assert source.read_text(encoding="utf-8") == original

    result = subprocess.run(
        [*command, str(tmp_path / "missing.json")],
        cwd=project, text=True, capture_output=True,
    )
    assert result.returncode != 0
    assert "error:" in result.stderr
