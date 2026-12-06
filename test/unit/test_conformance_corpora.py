import hashlib
import io
import json
import os
import stat
import subprocess
import sys
import zipfile
from dataclasses import replace
from pathlib import Path

import pytest

from test.conformance.corpora import (
    MARKER,
    Corpus,
    corpus_problem,
    fetch_corpus,
    load_manifest,
    require_corpora,
)


def archive_bytes(entries):
    output = io.BytesIO()
    with zipfile.ZipFile(output, "w") as archive:
        for name, content in entries:
            archive.writestr(name, content)
    return output.getvalue()


def make_corpus(data, **changes):
    corpus = Corpus(
        name="example",
        version="1",
        url="https://example.test/data.zip",
        sha256=hashlib.sha256(data).hexdigest(),
        strip_prefix="",
        destination="example",
        license="test",
        required=["input.xml"],
    )
    return replace(corpus, **changes)


def test_fetch_verifies_extracts_and_reuses_corpus(tmp_path, monkeypatch):
    data = archive_bytes([("input.xml", "example"), ("nested/data.json", "{}")])
    corpus = make_corpus(data)
    downloads = []

    def download(url, timeout):
        downloads.append(url)
        return io.BytesIO(data)

    monkeypatch.setattr("urllib.request.urlopen", download)
    assert fetch_corpus(corpus, tmp_path)
    assert (tmp_path / "example/input.xml").read_text() == "example"
    assert corpus_problem(corpus, tmp_path) is None
    assert not fetch_corpus(corpus, tmp_path)
    assert len(downloads) == 1

    (tmp_path / "example/nested/data.json").unlink()
    assert (problem := corpus_problem(corpus, tmp_path))
    assert "incomplete" in problem
    assert fetch_corpus(corpus, tmp_path)
    assert len(downloads) == 2


def test_checksum_failure_preserves_previous_corpus(tmp_path, monkeypatch):
    data = archive_bytes([("input.xml", "old")])
    corpus = make_corpus(data)
    monkeypatch.setattr(
        "urllib.request.urlopen", lambda *args, **kwargs: io.BytesIO(data)
    )
    fetch_corpus(corpus, tmp_path)
    updated = replace(corpus, version="2", sha256="0" * 64)
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        fetch_corpus(updated, tmp_path)
    assert (tmp_path / "example/input.xml").read_text() == "old"
    assert corpus_problem(corpus, tmp_path) is None
    assert (problem := corpus_problem(corpus, tmp_path))
    assert "stale" in problem


@pytest.mark.parametrize(
    "name",
    [
        "../outside",
        "/absolute",
        "nested/../../outside",
        "C:/outside",
        r"nested\outside",
    ],
)
def test_fetch_rejects_unsafe_archive_paths(tmp_path, monkeypatch, name):
    data = archive_bytes([(name, "bad"), ("input.xml", "example")])
    corpus = make_corpus(data)
    monkeypatch.setattr(
        "urllib.request.urlopen", lambda *args, **kwargs: io.BytesIO(data)
    )
    with pytest.raises(ValueError, match="Unsafe relative path"):
        fetch_corpus(corpus, tmp_path / "upstream")
    assert not (tmp_path / "outside").exists()
    assert not (tmp_path / "upstream/example").exists()


def test_fetch_rejects_missing_required_file_and_corrupt_archive(tmp_path, monkeypatch):
    data = archive_bytes([("wrong.xml", "example")])
    corpus = make_corpus(data)
    monkeypatch.setattr(
        "urllib.request.urlopen", lambda *args, **kwargs: io.BytesIO(data)
    )
    with pytest.raises(ValueError, match="missing required file"):
        fetch_corpus(corpus, tmp_path)
    broken = b"not a zip"
    monkeypatch.setattr(
        "urllib.request.urlopen", lambda *args, **kwargs: io.BytesIO(broken)
    )
    with pytest.raises(zipfile.BadZipFile):
        fetch_corpus(make_corpus(broken), tmp_path)
    assert not (tmp_path / "example").exists()


def test_fetch_rejects_symbolic_links(tmp_path, monkeypatch):
    output = io.BytesIO()
    link = zipfile.ZipInfo("link")
    link.create_system = 3
    link.external_attr = (stat.S_IFLNK | 0o777) << 16
    with zipfile.ZipFile(output, "w") as archive:
        archive.writestr(link, "../outside")
        archive.writestr("input.xml", "example")
    data = output.getvalue()
    monkeypatch.setattr(
        "urllib.request.urlopen", lambda *args, **kwargs: io.BytesIO(data)
    )
    with pytest.raises(ValueError, match="symbolic link"):
        fetch_corpus(make_corpus(data), tmp_path)


def test_manifest_validation_and_readiness(tmp_path):
    manifest = tmp_path / "manifest.json"
    data = archive_bytes([("input.xml", "example")])
    corpus = make_corpus(data)
    entry = {
        "name": corpus.name,
        "version": corpus.version,
        "url": corpus.url,
        "sha256": corpus.sha256,
        "strip_prefix": corpus.strip_prefix,
        "destination": corpus.destination,
        "license": corpus.license,
        "required": corpus.required,
    }
    manifest.write_text(json.dumps({"schema": 1, "corpora": [entry]}))
    assert load_manifest(manifest) == [corpus]
    with pytest.raises(
        ValueError, match=r"example is missing.*python -m test.conformance.fetch"
    ):
        require_corpora(manifest, tmp_path / "upstream")
    entry["destination"] = "../outside"
    manifest.write_text(json.dumps({"schema": 1, "corpora": [entry]}))
    with pytest.raises(ValueError, match="Unsafe relative path"):
        load_manifest(manifest)


def test_inventory_rejects_invalid_marker(tmp_path, monkeypatch):
    data = archive_bytes([("input.xml", "example")])
    corpus = make_corpus(data)
    monkeypatch.setattr(
        "urllib.request.urlopen", lambda *args, **kwargs: io.BytesIO(data)
    )
    fetch_corpus(corpus, tmp_path)
    (tmp_path / "example" / MARKER).write_text("{")
    assert (problem := corpus_problem(corpus, tmp_path))
    assert "invalid completion marker" in problem


def test_conformance_guard_is_scoped_and_explains_missing_corpora(tmp_path):
    project = Path(__file__).resolve().parents[2]
    (tmp_path / "pytest.ini").write_text("[pytest]\ntestpaths = unit conformance\n")
    unit = tmp_path / "unit"
    conformance = tmp_path / "conformance"
    unit.mkdir()
    conformance.mkdir()
    (unit / "test_unit.py").write_text("def test_unit(): pass\n")
    (conformance / "test_future.py").write_text("def test_future(): pass\n")
    (conformance / "conftest.py").write_text(
        "import test.conformance.tests.conftest as guard\n"
        "from test.conformance.tests.conftest import conformance_corpora\n"
        "def missing():\n"
        "    raise ValueError('example is missing. Run `python -m test.conformance.fetch`.')\n"
        "guard.require_corpora = missing\n"
    )
    env = dict(os.environ, PYTHONPATH=str(project))
    base = [sys.executable, "-m", "pytest", "-q"]
    unit_run = subprocess.run(
        base + ["unit"], cwd=tmp_path, env=env, text=True, capture_output=True
    )
    assert unit_run.returncode == 0, unit_run.stdout + unit_run.stderr
    full_run = subprocess.run(
        base, cwd=tmp_path, env=env, text=True, capture_output=True
    )
    assert full_run.returncode != 0
    assert "example is missing" in full_run.stdout
    assert "python -m test.conformance.fetch" in full_run.stdout
    (conformance / "conftest.py").write_text(
        "import test.conformance.tests.conftest as guard\n"
        "from test.conformance.tests.conftest import conformance_corpora\n"
        "guard.require_corpora = lambda: None\n"
    )
    ready_run = subprocess.run(
        base, cwd=tmp_path, env=env, text=True, capture_output=True
    )
    assert ready_run.returncode == 0, ready_run.stdout + ready_run.stderr
