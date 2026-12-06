import json
import subprocess
import sys
from pathlib import Path

import pytest

from tests.conformance.issues import MAX_BODY_BYTES, generate_issues


def result(
    suite="Basics", release="R4", kind="model", outcome="failed", expression="1 + 1"
):
    return {
        "suite": suite,
        "release": release,
        "case_id": f"{release}/{suite}/example",
        "input_kind": kind,
        "outcome": outcome,
        "expression": expression,
        "expected": [{"type": "integer", "value": "2"}],
        "invalid": None,
        "input_file": "patient.xml",
        "mode": None,
        "failure_summary": "AssertionError: got 3",
    }


@pytest.fixture
def ledger():
    return {
        "schema": 1,
        "run_id": "run-123",
        "created_at": "2026-01-01T00:00:00+00:00",
        "metadata": {
            "fhircraft": "1.0",
            "pytest": "9.0",
            "corpora": {"fhir-test-cases": "1.9"},
        },
        "results": [
            result(),
            result(release="R5", kind="dict", expression="2 | 1"),
            result(suite="Other"),
            result(suite="Ignored", outcome="xfailed"),
            result(suite="Ignored", outcome="passed"),
        ],
    }


def test_group_failures_and_include_details(ledger):
    issues = generate_issues(ledger)
    assert len(issues) == 2
    assert issues[0]["title"] == "Investigate FHIRPath conformance failures: Basics"
    body = issues[0]["body"]
    assert "run-123" in body
    assert "fhir-test-cases" in body and "1.9" in body
    assert "R4/Basics/example" in body and "R5/Basics/example" in body
    assert "1 + 1" in body and "2 &#124; 1" in body
    assert "patient.xml" in body and "AssertionError: got 3" in body
    assert "common root cause" in body and "Actual values" in body
    assert "Ignored" not in json.dumps(issues)


def test_preserves_repeated_cases_and_escapes_ledger_data(ledger):
    duplicate = result(expression="<script>|test\nnext")
    ledger["results"].append(duplicate)
    body = generate_issues(ledger)[0]["body"]
    assert body.count("R4/Basics/example") == 2
    assert "&lt;script&gt;&#124;test<br>next" in body


def test_drafts_do_not_depend_on_ledger_order(ledger):
    duplicate = result()
    duplicate["failure_summary"] = "A different error"
    ledger["results"].append(duplicate)
    expected = generate_issues(ledger)
    ledger["results"].reverse()
    assert generate_issues(ledger) == expected


def test_split_large_groups_without_losing_rows(ledger):
    ledger["results"] = [
        result(expression=f"{index}: " + "x" * 8000) for index in range(12)
    ]
    issues = generate_issues(ledger)
    assert len(issues) > 1
    for index, issue in enumerate(issues, 1):
        assert f"(part {index}/{len(issues)})" in issue["title"]
        assert len(issue["body"].encode("utf-8")) <= MAX_BODY_BYTES
    for index in range(12):
        assert sum(f"{index}: " in issue["body"] for issue in issues) == 1


def test_rejects_missing_failure_data_and_unknown_outcomes(ledger):
    del ledger["results"][0]["expression"]
    with pytest.raises(ValueError, match="expression"):
        generate_issues(ledger)
    ledger["results"][0] = result(outcome="unknown")
    with pytest.raises(ValueError, match="unsupported"):
        generate_issues(ledger)


def test_no_failures_yields_empty_list(ledger):
    ledger["results"] = [result(outcome="passed"), result(outcome="xfailed")]
    assert generate_issues(ledger) == []


def test_cli_formats_and_errors(tmp_path, ledger):
    root = Path(__file__).resolve().parents[2]
    source = tmp_path / "ledger.json"
    source.write_text(json.dumps(ledger), encoding="utf-8")
    command = [sys.executable, "-m", "tests.conformance.issues"]
    run = subprocess.run(
        [*command, str(source)], cwd=root, text=True, capture_output=True
    )
    assert run.returncode == 0, run.stderr
    assert json.loads(run.stdout) == generate_issues(ledger)

    output = tmp_path / "issues.md"
    run = subprocess.run(
        [*command, str(source), "--format", "markdown", "-o", str(output)],
        cwd=root,
        text=True,
        capture_output=True,
    )
    assert run.returncode == 0, run.stderr
    assert "# Investigate FHIRPath conformance failures: Basics" in output.read_text()

    original = source.read_text()
    run = subprocess.run(
        [*command, str(source), "-o", str(source)],
        cwd=root,
        text=True,
        capture_output=True,
    )
    assert run.returncode != 0 and "must not overwrite" in run.stderr
    assert source.read_text() == original
    run = subprocess.run(
        [*command, str(tmp_path / "missing.json")],
        cwd=root,
        text=True,
        capture_output=True,
    )
    assert run.returncode != 0 and "error:" in run.stderr
