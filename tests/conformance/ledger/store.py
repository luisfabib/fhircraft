"""Read and write machine-readable conformance run ledgers."""

from __future__ import annotations

import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4

import pytest

from tests.conformance.corpora.corpus import MANIFEST, UPSTREAM, load_manifest

LEDGER_DIRECTORY = Path(__file__).resolve().parent
LATEST_LEDGER = LEDGER_DIRECTORY / "latest.json"
SCHEMA_VERSION = 1


def collect_metadata() -> dict[str, Any]:
    """Collect package and pinned test-corpus versions for a run."""
    from fhircraft import __version__

    validator_manifest = (
        UPSTREAM / "fhir-test-cases" / "validator" / "manifest.json"
    )
    validator_data = json.loads(validator_manifest.read_text(encoding="utf-8"))
    validator_versions = validator_data.get("versions")
    if not isinstance(validator_versions, dict) or not all(
        isinstance(name, str) and isinstance(version, str)
        for name, version in validator_versions.items()
    ):
        raise ValueError(f"Invalid validator versions in {validator_manifest}")

    return {
        "fhircraft": __version__,
        "pytest": pytest.__version__,
        "corpora": {corpus.name: corpus.version for corpus in load_manifest(MANIFEST)},
        "validator": validator_versions,
    }


def _atomic_write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as temporary:
            temporary.write(content)
            temporary_path = Path(temporary.name)
        os.replace(temporary_path, path)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def write_run(
    results: list[dict[str, Any]],
    latest_path: Path | str = LATEST_LEDGER,
    metadata: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Archive a run and atomically update the latest-ledger snapshot."""
    if not results:
        raise ValueError("Cannot write an empty conformance run")

    latest_path = Path(latest_path)
    timestamp = datetime.now(timezone.utc)
    run = {
        "schema": SCHEMA_VERSION,
        "run_id": f"{timestamp.strftime('%Y%m%dT%H%M%S.%fZ')}-{uuid4().hex[:8]}",
        "created_at": timestamp.isoformat(),
        "metadata": collect_metadata() if metadata is None else metadata,
        "results": sorted(
            results,
            key=lambda result: (
                result["release"],
                result["suite"],
                result["case"],
                result["input_kind"],
            ),
        ),
    }
    content = json.dumps(run, indent=2, sort_keys=True) + "\n"
    archive_path = latest_path.parent / "runs" / f"{run['run_id']}.json"
    _atomic_write(archive_path, content)
    _atomic_write(latest_path, content)
    return run


def read_run(path: Path = LATEST_LEDGER) -> dict[str, Any]:
    """Load and minimally validate a saved run ledger."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if (
        not isinstance(data, dict)
        or data.get("schema") != SCHEMA_VERSION
        or not isinstance(data.get("run_id"), str)
        or not isinstance(data.get("metadata"), dict)
        or not isinstance(data.get("results"), list)
        or not data["results"]
    ):
        raise ValueError(f"Invalid conformance ledger: {path}")
    return data
