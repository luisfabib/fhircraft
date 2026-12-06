"""Pinned conformance corpus acquisition and readiness checks."""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import stat
import tempfile
import urllib.request
import zipfile
from dataclasses import asdict, dataclass
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "corpora" / "manifest.json"
UPSTREAM = ROOT / "corpora" / "upstream"
MARKER = ".fhircraft-corpus.json"
FETCH_COMMAND = "python -m tests.conformance.corpora.fetch"


@dataclass(frozen=True)
class Corpus:
    name: str
    version: str
    url: str
    sha256: str
    strip_prefix: str
    destination: str
    license: str
    required: list[str]

    @property
    def fingerprint(self) -> str:
        content = json.dumps(asdict(self), sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(content.encode()).hexdigest()


def _relative(value: str) -> Path:
    path = PurePosixPath(value)
    if (
        not value
        or "\\" in value
        or path.is_absolute()
        or any(part in (".", "..") or ":" in part for part in value.split("/"))
    ):
        raise ValueError(f"Unsafe relative path: {value!r}")
    return Path(*path.parts)


def load_manifest(path: Path = MANIFEST) -> list[Corpus]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema") != 1:
        raise ValueError(f"Unsupported corpus manifest: {path}")
    entries = data.get("corpora")
    if not isinstance(entries, list) or not entries:
        raise ValueError("Corpus manifest must contain a nonempty corpora list")
    corpora = []
    names: set[str] = set()
    destinations: set[Path] = set()
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError("Each corpus entry must be an object")
        fields = {
            "name",
            "version",
            "url",
            "sha256",
            "strip_prefix",
            "destination",
            "license",
            "required",
        }
        if set(entry) != fields:
            raise ValueError("Corpus entry has missing or unrecognized fields")
        for key in (
            "name",
            "version",
            "url",
            "sha256",
            "strip_prefix",
            "destination",
            "license",
        ):
            if not isinstance(entry.get(key), str) or (
                key != "strip_prefix" and not entry[key]
            ):
                raise ValueError(f"Corpus field {key!r} must be a nonempty string")
        required = entry.get("required")
        if (
            not isinstance(required, list)
            or not required
            or not all(isinstance(p, str) for p in required)
        ):
            raise ValueError("Corpus required paths must be a nonempty string list")
        if not re.fullmatch(r"[0-9a-f]{64}", entry["sha256"]):
            raise ValueError(f"Invalid SHA-256 for corpus {entry['name']}")
        destination = _relative(entry["destination"])
        for required_path in required:
            _relative(required_path)
        if entry["strip_prefix"]:
            if not entry["strip_prefix"].endswith("/"):
                raise ValueError("Archive strip_prefix must end in '/'")
            _relative(entry["strip_prefix"][:-1])
        if entry["name"] in names or any(
            destination == other
            or destination in other.parents
            or other in destination.parents
            for other in destinations
        ):
            raise ValueError(
                f"Duplicate or overlapping corpus destination: {entry['name']}"
            )
        names.add(entry["name"])
        destinations.add(destination)
        corpora.append(Corpus(**entry))
    return corpora


def corpus_problem(corpus: Corpus, upstream: Path = UPSTREAM) -> str | None:
    root = upstream / _relative(corpus.destination)
    try:
        marker = json.loads((root / MARKER).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return f"{corpus.name} is missing"
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        return f"{corpus.name} has an invalid completion marker: {exc}"
    if not isinstance(marker, dict) or marker.get("fingerprint") != corpus.fingerprint:
        return f"{corpus.name} is stale or has an invalid completion marker"
    files = marker.get("files")
    if not isinstance(files, dict) or not files:
        return f"{corpus.name} has an invalid file inventory"
    for required in corpus.required:
        if required not in files:
            return f"{corpus.name} is incomplete: {required}"
    for name, size in files.items():
        if not isinstance(name, str) or not isinstance(size, int) or size < 0:
            return f"{corpus.name} has an invalid file inventory"
        try:
            path = root / _relative(name)
        except ValueError:
            return f"{corpus.name} has an unsafe file inventory"
        try:
            if path.is_symlink() or not path.is_file() or path.stat().st_size != size:
                return f"{corpus.name} is incomplete or modified: {name}"
        except FileNotFoundError:
            return f"{corpus.name} is incomplete: {name}"
    return None


def require_corpora(manifest: Path = MANIFEST, upstream: Path = UPSTREAM) -> None:
    for corpus in load_manifest(manifest):
        problem = corpus_problem(corpus, upstream)
        if problem:
            raise ValueError(f"Conformance corpus {problem}. Run `{FETCH_COMMAND}`.")


def _extract(archive: Path, destination: Path, corpus: Corpus) -> dict[str, int]:
    files: dict[str, int] = {}
    with zipfile.ZipFile(archive) as source:
        for entry in source.infolist():
            name = entry.filename
            if corpus.strip_prefix:
                if name == corpus.strip_prefix:
                    continue
                if not name.startswith(corpus.strip_prefix):
                    raise ValueError(f"Unexpected archive path: {name!r}")
                name = name[len(corpus.strip_prefix) :]
            name = name.rstrip("/")
            relative = _relative(name)
            if stat.S_ISLNK(entry.external_attr >> 16):
                raise ValueError(f"Archive contains a symbolic link: {name}")
            target = destination / relative
            if entry.is_dir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            if name == MARKER or name in files:
                raise ValueError(f"Duplicate or reserved archive path: {name}")
            target.parent.mkdir(parents=True, exist_ok=True)
            with source.open(entry) as src, target.open("xb") as dst:
                shutil.copyfileobj(src, dst)
            files[name] = entry.file_size
    for name in corpus.required:
        if name not in files:
            raise ValueError(f"{corpus.name} archive is missing required file: {name}")
    return files


def fetch_corpus(corpus: Corpus, upstream: Path = UPSTREAM) -> bool:
    if corpus_problem(corpus, upstream) is None:
        return False
    destination = upstream / _relative(corpus.destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".corpus-", dir=destination.parent) as temp:
        temporary = Path(temp)
        archive = temporary / "download.zip"
        digest = hashlib.sha256()
        with (
            urllib.request.urlopen(corpus.url, timeout=120) as response,
            archive.open("wb") as output,
        ):
            while chunk := response.read(1024 * 1024):
                digest.update(chunk)
                output.write(chunk)
        if digest.hexdigest() != corpus.sha256:
            raise ValueError(
                f"SHA-256 mismatch for {corpus.name}: got {digest.hexdigest()}"
            )
        extracted = temporary / "extracted"
        extracted.mkdir()
        files = _extract(archive, extracted, corpus)
        (extracted / MARKER).write_text(
            json.dumps(
                {"fingerprint": corpus.fingerprint, "files": files}, sort_keys=True
            ),
            encoding="utf-8",
        )
        previous = temporary / "previous"
        if destination.exists():
            destination.rename(previous)
        try:
            extracted.rename(destination)
        except OSError:
            if previous.exists():
                previous.rename(destination)
            raise
    return True
