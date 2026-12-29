"""Render conformance results for the documentation, running the suite when needed.

The documentation pages call :func:`fhirpath_matrix` and :func:`fhirpath_summary`
from ``markdown-exec`` blocks. Both obtain a ledger through :func:`load_fhirpath_ledger`,
which reuses a cached run as long as the code and pins it was produced from are
unchanged, and otherwise runs the FHIRPath suite once and caches its ledger.

Environment variables:

``FHIRCRAFT_CONFORMANCE_LEDGER``
    Path of a ledger to render. The suite is not run.
``FHIRCRAFT_DOCS_CONFORMANCE``
    ``auto`` (default) runs the suite when no cached run matches the current
    sources; ``refresh`` always runs it; ``cached`` never runs it and renders the
    most recent cached or local ledger, marked as out of date if it does not match.

Run ``python -m tests.conformance.docs`` to warm the cache before ``zensical serve``.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import importlib.util
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import threading
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable, Sequence

ROOT = Path(__file__).resolve().parents[2]
CACHE_DIRECTORY = ROOT / "tests" / "conformance" / "ledger" / "docs-cache"
FHIRPATH_SUITE = "tests/conformance/suites/test_fhirpath.py"
LEDGER_ENV = "FHIRCRAFT_CONFORMANCE_LEDGER"
MODE_ENV = "FHIRCRAFT_DOCS_CONFORMANCE"
MODES = ("auto", "refresh", "cached")
CACHE_KEEP = 5

# Inputs whose changes can change conformance results. Corpora are covered by
# their pinned manifest; downloaded data is excluded, and so are the tools that
# only render results (this module, the report and the issue drafts).
FINGERPRINT_ROOTS = ("fhircraft", "tests/conformance/suites", "tests/conformance/corpora")
FINGERPRINT_FILES = (
    "pyproject.toml",
    "uv.lock",
    "tests/conformance/conftest.py",
    "tests/conformance/ledger/store.py",
    "tests/conformance/verify_run.py",
)
FINGERPRINT_SUFFIXES = {".py", ".json", ".txt", ".xml", ".j2", ".jinja", ".jinja2"}
FINGERPRINT_EXCLUDED = ("tests/conformance/corpora/upstream",)

KINDS = ("all", "model", "dict")
KIND_LABELS = {"all": "All inputs", "model": "Models", "dict": "Dictionaries"}
FILTERS = ("attention", "optional")
FILTER_LABELS = {"any": "All groups", "attention": "Needs attention", "optional": "Has optional"}

SOURCE_LABELS = {
    "fresh": ("live", "Run of the documented sources"),
    "cache": ("live", "Run of the documented sources"),
    "explicit": ("supplied", "Supplied ledger"),
    "stale": ("stale", "Out of date: the sources changed after this run"),
}


@dataclass(frozen=True)
class Ledger:
    """A conformance run and where the documentation got it from."""

    run: dict[str, Any]
    source: str
    path: Path


# ---------------------------------------------------------------------------
# Obtaining a ledger
# ---------------------------------------------------------------------------


def _is_fingerprinted(path: Path, root: Path) -> bool:
    relative = path.relative_to(root).as_posix()
    if "__pycache__" in path.parts or path.suffix not in FINGERPRINT_SUFFIXES:
        return False
    return not any(
        relative == excluded or relative.startswith(f"{excluded}/")
        for excluded in FINGERPRINT_EXCLUDED
    )


def source_fingerprint(root: Path = ROOT) -> str:
    """Hash the sources, pins and interpreter that determine conformance results."""
    digest = hashlib.sha256()
    digest.update(f"python {platform.python_version()}\n".encode())
    files = [root / name for name in FINGERPRINT_FILES if (root / name).is_file()]
    for directory in FINGERPRINT_ROOTS:
        files.extend(
            path
            for path in (root / directory).rglob("*")
            if path.is_file() and _is_fingerprinted(path, root)
        )
    for path in sorted(set(files)):
        digest.update(path.relative_to(root).as_posix().encode() + b"\0")
        digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def _cache_path(fingerprint: str, cache: Path) -> Path:
    return cache / f"fhirpath-{fingerprint[:24]}.json"


def _cached_runs(cache: Path) -> list[Path]:
    if not cache.is_dir():
        return []
    return sorted(cache.glob("fhirpath-*.json"), key=lambda path: path.stat().st_mtime, reverse=True)


def _prune(cache: Path, keep: int = CACHE_KEEP) -> None:
    for path in _cached_runs(cache)[keep:]:
        path.unlink(missing_ok=True)


def run_problem() -> str | None:
    """Explain why the suite cannot run here, or return ``None``."""
    if importlib.util.find_spec("pytest") is None:
        return "pytest is not installed (install the development extras: pip install -e '.[dev,docs]')"
    from tests.conformance.corpora.corpus import corpus_problem, load_manifest

    problems = [problem for corpus in load_manifest() if (problem := corpus_problem(corpus))]
    if problems:
        return (
            "the pinned corpora are missing or stale "
            "(download them with: python -m tests.conformance.corpora.fetch)"
        )
    return None


def run_fhirpath_suite(destination: Path, root: Path = ROOT) -> dict[str, Any]:
    """Run the FHIRPath suite, check that the ledger is complete and save it."""
    from tests.conformance.ledger.store import read_run
    from tests.conformance.verify_run import verify_run

    print("Running the FHIRPath conformance suite for the documentation…", file=sys.stderr)
    with tempfile.TemporaryDirectory(prefix="fhircraft-conformance-") as temporary:
        ledger = Path(temporary) / "ledger.json"
        completed = subprocess.run(
            [
                sys.executable, "-m", "pytest", FHIRPATH_SUITE,
                "-q", "--tb=no", "--no-header", "-p", "no:cacheprovider",
                "--conformance-ledger", str(ledger),
            ],
            cwd=root,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        # Exit status 1 means that some cases failed, which the matrix reports.
        if completed.returncode not in (0, 1) or not ledger.is_file():
            tail = "\n".join(completed.stdout.splitlines()[-20:])
            raise RuntimeError(
                f"The FHIRPath conformance suite did not complete "
                f"(pytest exit status {completed.returncode}):\n{tail}"
            )
        run = read_run(ledger)
        verify_run(run)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ledger, destination)
    print(completed.stdout.strip().splitlines()[-1], file=sys.stderr)
    return run


def _read(path: Path) -> dict[str, Any]:
    from tests.conformance.ledger.store import read_run

    return read_run(path)


def _local_ledgers(cache: Path) -> Iterable[Path]:
    yield from _cached_runs(cache)
    from tests.conformance.ledger.store import LATEST_LEDGER

    if LATEST_LEDGER.is_file():
        yield LATEST_LEDGER


def load_fhirpath_ledger(
    mode: str | None = None,
    cache: Path = CACHE_DIRECTORY,
    root: Path = ROOT,
) -> Ledger | None:
    """Return the ledger to render, running the suite if the cache is out of date.

    Returns ``None`` when no ledger exists and the suite cannot be run.
    """
    explicit = os.environ.get(LEDGER_ENV)
    if explicit:
        path = Path(explicit)
        return Ledger(_read(path), "explicit", path)

    mode = (mode or os.environ.get(MODE_ENV) or "auto").lower()
    if mode not in MODES:
        raise ValueError(f"{MODE_ENV} must be one of {', '.join(MODES)}, not {mode!r}")

    current = _cache_path(source_fingerprint(root), cache)
    if mode != "refresh" and current.is_file():
        return Ledger(_read(current), "cache", current)

    if mode != "cached":
        problem = run_problem()
        if problem is None:
            run = run_fhirpath_suite(current, root)
            _prune(cache)
            return Ledger(run, "fresh", current)
        print(f"Not running the FHIRPath conformance suite: {problem}.", file=sys.stderr)

    for path in _local_ledgers(cache):
        try:
            return Ledger(_read(path), "stale", path)
        except (OSError, ValueError):
            continue
    return None


_lock = threading.Lock()
_loaded: dict[tuple[str | None, ...], Ledger | None] = {}


def _docs_ledger() -> Ledger | None:
    """Load the ledger once per process and source state, so pages share one run.

    The key includes the fingerprint, so a long-running ``zensical serve`` picks
    up source changes the next time it renders a conformance page.
    """
    with _lock:
        key = (os.environ.get(LEDGER_ENV), os.environ.get(MODE_ENV), source_fingerprint())
        if key not in _loaded:
            _loaded[key] = load_fhirpath_ledger()
        return _loaded[key]


# ---------------------------------------------------------------------------
# Counting
# ---------------------------------------------------------------------------


def _assessed(counts: Counter[str]) -> int:
    return counts["passed"] + counts["failed"] + counts["xpassed"]


def _rate(counts: Counter[str]) -> float | None:
    assessed = _assessed(counts)
    return counts["passed"] / assessed if assessed else None


def cell_status(counts: Counter[str]) -> str:
    """Classify a group of results: fail, xpass, pass, optional or none."""
    if not counts:
        return "none"
    if counts["failed"]:
        return "fail"
    if counts["xpassed"]:
        return "xpass"
    if counts["passed"]:
        return "pass"
    return "optional"


@dataclass
class Tally:
    """Outcome counts by input kind, release and suite."""

    releases: list[str]
    suites: list[str]
    cells: dict[tuple[str, str, str], Counter[str]]
    totals: dict[tuple[str, str], Counter[str]]

    def cell(self, kind: str, suite: str, release: str) -> Counter[str]:
        return self.cells.get((kind, suite, release), Counter())

    def total(self, kind: str, release: str | None = None) -> Counter[str]:
        if release is not None:
            return self.totals.get((kind, release), Counter())
        return sum((self.total(kind, name) for name in self.releases), Counter())


def tally(run: dict[str, Any]) -> Tally:
    cells: dict[tuple[str, str, str], Counter[str]] = defaultdict(Counter)
    totals: dict[tuple[str, str], Counter[str]] = defaultdict(Counter)
    for result in run["results"]:
        for kind in ("all", result["input_kind"]):
            cells[kind, result["suite"], result["release"]][result["outcome"]] += 1
            totals[kind, result["release"]][result["outcome"]] += 1
    releases = sorted({release for _, release in totals}, key=_release_key)
    suites = sorted({suite for _, suite, _ in cells}, key=str.casefold)
    return Tally(releases, suites, dict(cells), dict(totals))


def _release_key(release: str) -> tuple[int, str]:
    digits = "".join(character for character in release if character.isdigit())
    return int(digits or 0), release


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------

ICONS = {"pass": "✓", "fail": "✕", "xpass": "!", "optional": "○", "none": "–"}
SEGMENTS = (
    ("passed", "pass", "Passed"),
    ("failed", "fail", "Failed"),
    ("xpassed", "xpass", "Unexpected pass"),
    ("xfailed", "optional", "Expected failure"),
    ("skipped", "skip", "Skipped"),
)


def _e(value: Any) -> str:
    return html.escape(str(value), quote=True)


def _percent(rate: float | None) -> str:
    if rate is None:
        return "n/a"
    value = 100 * rate
    # Never round a failing run up to 100 %.
    return "100%" if rate == 1 else f"{min(value, 99.9):.1f}%"


def _breakdown(counts: Counter[str]) -> str:
    return ", ".join(f"{counts[key]:,} {label.lower()}" for key, _, label in SEGMENTS)


def _kind_spans(render) -> str:
    return "".join(
        f'<span class="fc-conf__k fc-conf__k--{kind}">{render(kind)}</span>' for kind in KINDS
    )


def _cell(counts: Counter[str], suite: str, release: str, optional_note: bool = True) -> str:
    status = cell_status(counts)
    optional = counts["xfailed"] + counts["skipped"]
    if status == "none":
        label, note = "", ""
    elif status == "optional":
        label, note = "optional", f"{optional:,}"
    else:
        label = f"{counts['passed']:,}/{_assessed(counts):,}"
        if counts["failed"]:
            note = f"{counts['failed']:,} failed"
        elif counts["xpassed"]:
            note = f"{counts['xpassed']:,} unexpected"
        else:
            note = f"+{optional:,} opt." if optional and optional_note else ""
    title = f"{suite} · {release}: " + (_breakdown(counts) if counts else "no results recorded")
    note_html = f'<span class="fc-conf__note">{_e(note)}</span>' if note else ""
    return (
        f'<span class="fc-conf__chip fc-conf__chip--{status}" title="{_e(title)}">'
        f'<span class="fc-conf__icon" aria-hidden="true">{ICONS[status]}</span>'
        + (
            f'<span class="fc-conf__value">{_e(label)}</span>'
            if label
            else '<span class="fc-conf__sr">not recorded</span>'
        )
        + f"{note_html}</span>"
    )


def _bar(counts: Counter[str]) -> str:
    total = sum(counts.values())
    parts = []
    for key, status, label in SEGMENTS:
        if counts[key]:
            share = 100 * counts[key] / total
            parts.append(
                f'<span class="fc-conf__seg fc-conf__seg--{status}" style="flex-grow:{counts[key]}" '
                f'title="{_e(label)}: {counts[key]:,} ({share:.1f}%)"></span>'
            )
    name = _e(f"{total:,} results: {_breakdown(counts)}")
    return f'<span class="fc-conf__bar" role="img" aria-label="{name}">{"".join(parts)}</span>'


def _legend_counts(counts: Counter[str]) -> str:
    items = [
        f'<li><span class="fc-conf__swatch fc-conf__swatch--{status}"></span>'
        f"{_e(label)} <b>{counts[key]:,}</b></li>"
        for key, status, label in SEGMENTS
        if counts[key]
    ]
    return f'<ul class="fc-conf__counts">{"".join(items)}</ul>'


def _hero(t: Tally, kind: str) -> str:
    total = t.total(kind)
    status = cell_status(total)
    optional = total["xfailed"] + total["skipped"]
    return (
        f'<span class="fc-conf__hero-figure fc-conf__hero-figure--{status}">{_percent(_rate(total))}</span>'
        f'<span class="fc-conf__hero-text">of <b>{_assessed(total):,}</b> assessed results pass '
        f"across {_e(', '.join(t.releases))}"
        f'<span class="fc-conf__hero-sub">{total["failed"]:,} failed · {total["xpassed"]:,} unexpected passes · '
        f"{optional:,} optional results not assessed</span></span>"
    )


def _release_card(t: Tally, release: str, kind: str) -> str:
    counts = t.total(kind, release)
    status = cell_status(counts)
    return (
        f'<span class="fc-conf__card-head"><span class="fc-conf__release">{_e(release)}</span>'
        f'<span class="fc-conf__chip fc-conf__chip--{status}"><span class="fc-conf__icon" aria-hidden="true">'
        f'{ICONS[status]}</span><span class="fc-conf__value">{_percent(_rate(counts))}</span></span></span>'
        f'<span class="fc-conf__card-figure">{counts["passed"]:,}<small> / {_assessed(counts):,} passed</small></span>'
        f"{_bar(counts)}{_legend_counts(counts)}"
    )


def _row_tags(t: Tally, kind: str, suite: str) -> set[str]:
    tags = set()
    for release in t.releases:
        counts = t.cell(kind, suite, release)
        if counts["failed"] or counts["xpassed"]:
            tags.add("attention")
        if counts["xfailed"] or counts["skipped"]:
            tags.add("optional")
    return tags


def _meta(ledger: Ledger) -> str:
    run, metadata = ledger.run, ledger.run["metadata"]
    created = datetime.fromisoformat(run["created_at"]).strftime("%Y-%m-%d %H:%M UTC")
    corpus = metadata.get("corpora", {}).get("fhir-test-cases", "unknown")
    badge, description = SOURCE_LABELS[ledger.source]
    items = [
        f'<span class="fc-conf__badge fc-conf__badge--{badge}">{_e(description)}</span>',
        f"Fhircraft <b>{_e(metadata.get('fhircraft', 'unknown'))}</b>",
        f"fhir-test-cases <b>{_e(corpus)}</b>",
        f"Run <b>{_e(created)}</b>",
        f'<span class="fc-conf__run-id" title="Ledger run ID">{_e(run["run_id"])}</span>',
    ]
    return f'<div class="fc-conf__meta">{"".join(f"<span>{item}</span>" for item in items)}</div>'


def _controls(uid: str) -> tuple[str, str]:
    """Return the radio inputs (first children, so CSS can see them) and their labels."""
    inputs, kind_labels, filter_labels = [], [], []
    for kind in KINDS:
        checked = " checked" if kind == "all" else ""
        inputs.append(
            f'<input class="fc-conf__radio" type="radio" name="{uid}-kind" id="{uid}-kind-{kind}" '
            f'data-kind="{kind}"{checked}>'
        )
        kind_labels.append(f'<label for="{uid}-kind-{kind}">{KIND_LABELS[kind]}</label>')
    for name in ("any", *FILTERS):
        checked = " checked" if name == "any" else ""
        inputs.append(
            f'<input class="fc-conf__radio" type="radio" name="{uid}-filter" id="{uid}-filter-{name}" '
            f'data-filter="{name}"{checked}>'
        )
        filter_labels.append(f'<label for="{uid}-filter-{name}">{FILTER_LABELS[name]}</label>')
    controls = (
        '<div class="fc-conf__controls">'
        f'<div class="fc-conf__segmented" role="group" aria-label="Input kind">{"".join(kind_labels)}</div>'
        f'<div class="fc-conf__segmented" role="group" aria-label="Filter test groups">{"".join(filter_labels)}</div>'
        "</div>"
    )
    return "".join(inputs), controls


def _legend() -> str:
    entries = (
        ("pass", "All assessed cases pass"),
        ("fail", "Some cases fail"),
        ("xpass", "An expected failure passed"),
        ("optional", "Only optional cases (not assessed)"),
        ("none", "Not in this release"),
    )
    items = "".join(
        f'<li><span class="fc-conf__chip fc-conf__chip--{status}"><span class="fc-conf__icon" '
        f'aria-hidden="true">{ICONS[status]}</span></span>{_e(text)}</li>'
        for status, text in entries
    )
    return f'<ul class="fc-conf__legend">{items}</ul>'


def _table(t: Tally) -> str:
    head = "".join(f'<th scope="col">{_e(release)}</th>' for release in t.releases)
    rows = []
    for suite in t.suites:
        tags = " ".join(f'data-{kind}="{" ".join(sorted(_row_tags(t, kind, suite)))}"' for kind in KINDS)
        cells = "".join(
            "<td>" + _kind_spans(lambda kind: _cell(t.cell(kind, suite, release), suite, release)) + "</td>"
            for release in t.releases
        )
        rows.append(f'<tr {tags}><th scope="row">{_e(suite)}</th>{cells}</tr>')
    # Shown by the stylesheet when a filter matches no group for the selected input kind.
    empty_tags = " ".join(
        f'data-{kind}="'
        + " ".join(f for f in FILTERS if not any(f in _row_tags(t, kind, s) for s in t.suites))
        + '"'
        for kind in KINDS
    )
    rows.append(
        f'<tr class="fc-conf__empty" {empty_tags}><td colspan="{len(t.releases) + 1}">'
        "No test group matches this filter.</td></tr>"
    )
    totals = "".join(
        "<td>" + _kind_spans(lambda kind: _cell(t.total(kind, release), "Total", release, optional_note=False)) + "</td>"
        for release in t.releases
    )
    return (
        '<div class="fc-conf__table-wrap"><table class="fc-conf__table">'
        f'<thead><tr><th scope="col">Test group</th>{head}</tr></thead>'
        f'<tbody>{"".join(rows)}</tbody>'
        f'<tfoot><tr><th scope="row">Total</th>{totals}</tr></tfoot>'
        "</table></div>"
    )


def _unavailable(problem: str) -> str:
    return (
        '<div class="admonition warning"><p class="admonition-title">Conformance results unavailable</p>'
        f"<p>{_e(problem)}</p></div>"
    )


def _stale_notice(ledger: Ledger) -> str:
    if ledger.source != "stale":
        return ""
    return (
        '<div class="admonition warning"><p class="admonition-title">Results may be out of date</p>'
        "<p>This build could not run the conformance suite, so it shows the most recent local run, "
        "which was produced from different sources. Run "
        "<code>python -m tests.conformance.docs</code> to refresh it.</p></div>"
    )


def render_matrix(ledger: Ledger, uid: str = "fc-conf-fhirpath") -> str:
    """Render the full interactive conformance matrix of a ledger."""
    t = tally(ledger.run)
    inputs, controls = _controls(uid)
    cards = "".join(
        f'<div class="fc-conf__card">{_kind_spans(lambda kind: _release_card(t, release, kind))}</div>'
        for release in t.releases
    )
    return (
        f'{_stale_notice(ledger)}<div class="fc-conf" id="{uid}">{inputs}'
        f'<div class="fc-conf__hero">{_kind_spans(lambda kind: _hero(t, kind))}</div>'
        f"{_meta(ledger)}"
        f'<div class="fc-conf__cards">{cards}</div>'
        f"{controls}{_legend()}{_table(t)}</div>"
    )


def render_summary(ledger: Ledger, link: str) -> str:
    """Render a compact status card that links to the full matrix."""
    t = tally(ledger.run)
    total = t.total("all")
    status = cell_status(total)
    releases = "".join(
        f'<span class="fc-conf__chip fc-conf__chip--{cell_status(t.total("all", r))}">'
        f'<span class="fc-conf__icon" aria-hidden="true">{ICONS[cell_status(t.total("all", r))]}</span>'
        f'<span class="fc-conf__value">{_e(r)}</span>'
        f'<span class="fc-conf__note">{_percent(_rate(t.total("all", r)))}</span></span>'
        for r in t.releases
    )
    return (
        f'{_stale_notice(ledger)}<div class="fc-conf fc-conf__summary">'
        f'<span class="fc-conf__hero-figure fc-conf__summary-figure fc-conf__hero-figure--{status}">{_percent(_rate(total))}</span>'
        f'<span class="fc-conf__summary-body"><b>FHIRPath</b> · {_assessed(total):,} assessed results '
        f'from {len(t.suites)} test groups<span class="fc-conf__summary-releases">{releases}</span>'
        f'<a class="fc-conf__summary-link" href="{_e(link)}">View the full matrix →</a></span>'
        f"{_meta(ledger)}</div>"
    )


def _render_or_explain(render) -> str:
    try:
        ledger = _docs_ledger()
    except (OSError, ValueError, KeyError, RuntimeError) as exc:
        return _unavailable(f"The conformance results could not be produced: {exc}")
    if ledger is None:
        return _unavailable(
            "No conformance run is available and this build cannot run the suite: "
            f"{run_problem() or 'unknown reason'}."
        )
    return render(ledger)


def fhirpath_matrix() -> str:
    """HTML for the FHIRPath conformance page."""
    return _render_or_explain(render_matrix)


def fhirpath_summary(link: str = "fhirpath.md") -> str:
    """HTML for the status card on the conformance overview page."""
    return _render_or_explain(lambda ledger: render_summary(ledger, link))


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Warm the documentation's conformance cache.")
    parser.add_argument("--refresh", action="store_true", help="rerun the suite even if the cache is current")
    parser.add_argument("--output", "-o", type=Path, help="also write the rendered matrix HTML to this file")
    args = parser.parse_args(argv)
    try:
        ledger = load_fhirpath_ledger("refresh" if args.refresh else "auto")
    except (OSError, ValueError, KeyError, RuntimeError) as exc:
        parser.exit(2, f"{parser.prog}: error: {exc}\n")
    if ledger is None:
        parser.exit(2, f"{parser.prog}: error: no ledger available: {run_problem()}\n")
    t = tally(ledger.run)
    print(
        f"{SOURCE_LABELS[ledger.source][1]}: {ledger.path}\n"
        f"{_percent(_rate(t.total('all')))} of {_assessed(t.total('all')):,} assessed results pass"
    )
    if args.output:
        args.output.write_text(render_matrix(ledger), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
