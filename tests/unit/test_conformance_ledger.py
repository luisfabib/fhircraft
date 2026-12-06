import json

import pytest

from tests.conformance.ledger.store import read_run, write_run


def _result(case="testOne", input_kind="model"):
    return {
        "release": "R4",
        "suite": "basics",
        "case": case,
        "case_id": f"R4/basics/{case}",
        "input_kind": input_kind,
        "outcome": "passed",
        "duration_seconds": 0.1,
        "expression": "1 + 1",
        "input_file": None,
        "expected": [{"type": "integer", "value": "2"}],
        "invalid": None,
        "mode": None,
    }


def test_write_run_archives_and_updates_latest(tmp_path):
    latest_path = tmp_path / "ledger" / "latest.json"
    results = [_result("testTwo"), _result("testOne", "dict")]

    run = write_run(results, latest_path, metadata={"fhircraft": "0.10.0"})

    assert read_run(latest_path) == run
    assert [result["case"] for result in run["results"]] == [
        "testOne",
        "testTwo",
    ]
    assert [result["input_kind"] for result in run["results"]] == [
        "dict",
        "model",
    ]
    archive_path = latest_path.parent / "runs" / f"{run['run_id']}.json"
    assert json.loads(archive_path.read_text(encoding="utf-8")) == run


def test_write_run_rejects_empty_results(tmp_path):
    with pytest.raises(ValueError, match="empty conformance run"):
        write_run([], tmp_path / "latest.json", metadata={})


def test_read_run_rejects_invalid_ledger(tmp_path):
    ledger = tmp_path / "latest.json"
    ledger.write_text('{"schema": 2}', encoding="utf-8")

    with pytest.raises(ValueError, match="Invalid conformance ledger"):
        read_run(ledger)
