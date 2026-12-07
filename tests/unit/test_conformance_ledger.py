import json
import subprocess
import sys

import pytest

from tests.conformance.ledger.store import collect_metadata, read_run, write_run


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


def test_ledger_import_does_not_eagerly_import_fhircraft():
    result = subprocess.run(
        [
            sys.executable,
            "-c",
            "import sys; import tests.conformance.ledger.store; "
            "assert 'fhircraft' not in sys.modules",
        ],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr


def test_collect_metadata_uses_source_package_version(tmp_path, monkeypatch):
    from fhircraft import __version__
    from tests.conformance.ledger import store

    validator = tmp_path / "fhir-test-cases" / "validator"
    validator.mkdir(parents=True)
    (validator / "manifest.json").write_text(
        json.dumps({"versions": {"terminology": "1"}}), encoding="utf-8"
    )
    monkeypatch.setattr(store, "UPSTREAM", tmp_path)
    metadata = collect_metadata()
    assert metadata["fhircraft"] == __version__
    assert metadata["validator"] == {"terminology": "1"}
