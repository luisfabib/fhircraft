import json
from collections import Counter
from pathlib import Path

import pytest

from tests.conformance import docs
from tests.conformance.docs import Ledger, cell_status, render_matrix, render_summary


def _result(suite, release, case, kind, outcome):
    return {
        "suite": suite,
        "release": release,
        "case": case,
        "case_id": f"{release}/{suite}/{case}",
        "input_kind": kind,
        "outcome": outcome,
    }


@pytest.fixture
def run():
    return {
        "schema": 1,
        "run_id": "example-run",
        "created_at": "2026-01-01T00:00:00+00:00",
        "metadata": {
            "fhircraft": "1.0",
            "pytest": "9.0",
            "corpora": {"fhir-test-cases": "1.9"},
            "validator": {"terminology": "7.4"},
        },
        "results": [
            _result("Basics", "R4", "one", "model", "passed"),
            _result("Basics", "R4", "one", "dict", "passed"),
            _result("Basics", "R5", "one", "model", "passed"),
            _result("Basics", "R5", "one", "dict", "failed"),
            _result("Custom", "R4", "two", "model", "xfailed"),
            _result("Custom", "R4", "two", "dict", "skipped"),
        ],
    }


@pytest.fixture
def cache(tmp_path):
    return tmp_path / "cache"


@pytest.fixture
def environment(monkeypatch, tmp_path):
    """Isolate the loader from the environment, the sources and local ledgers."""
    monkeypatch.delenv(docs.LEDGER_ENV, raising=False)
    monkeypatch.delenv(docs.MODE_ENV, raising=False)
    monkeypatch.setattr(docs, "source_fingerprint", lambda root=None: "a" * 64)
    monkeypatch.setattr(docs, "run_problem", lambda: None)
    monkeypatch.setattr(
        "tests.conformance.ledger.store.LATEST_LEDGER", tmp_path / "missing-latest.json"
    )
    monkeypatch.setattr(docs, "_loaded", {})


@pytest.fixture
def runner(monkeypatch, run):
    """Replace the suite run with one that writes the fixture ledger."""
    calls = []

    def run_suite(destination, root=None):
        calls.append(destination)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(run), encoding="utf-8")
        return run

    monkeypatch.setattr(docs, "run_fhirpath_suite", run_suite)
    return calls


def _write(path: Path, run) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(run), encoding="utf-8")
    return path


def test_load_fhirpath_ledger__runs_suite_when_no_cached_run_matches(environment, runner, cache):
    ledger = docs.load_fhirpath_ledger(cache=cache)
    assert ledger.source == "fresh"
    assert runner == [cache / f"fhirpath-{'a' * 24}.json"]


def test_load_fhirpath_ledger__reuses_cached_run_of_same_sources(environment, runner, cache, run):
    _write(cache / f"fhirpath-{'a' * 24}.json", run)
    ledger = docs.load_fhirpath_ledger(cache=cache)
    assert ledger.source == "cache"
    assert ledger.run["run_id"] == "example-run"
    assert runner == []


def test_load_fhirpath_ledger__refresh_mode_reruns_despite_cache(environment, runner, cache, run):
    _write(cache / f"fhirpath-{'a' * 24}.json", run)
    assert docs.load_fhirpath_ledger("refresh", cache=cache).source == "fresh"
    assert len(runner) == 1


def test_load_fhirpath_ledger__cached_mode_marks_other_runs_stale(environment, runner, cache, run):
    _write(cache / f"fhirpath-{'b' * 24}.json", run)
    ledger = docs.load_fhirpath_ledger("cached", cache=cache)
    assert ledger.source == "stale"
    assert runner == []


def test_load_fhirpath_ledger__falls_back_to_stale_run_when_suite_cannot_run(
    environment, runner, cache, run, monkeypatch
):
    monkeypatch.setattr(docs, "run_problem", lambda: "no corpora")
    _write(cache / f"fhirpath-{'b' * 24}.json", run)
    assert docs.load_fhirpath_ledger(cache=cache).source == "stale"
    assert runner == []


def test_load_fhirpath_ledger__returns_none_without_any_ledger(environment, cache, monkeypatch):
    monkeypatch.setattr(docs, "run_problem", lambda: "no corpora")
    assert docs.load_fhirpath_ledger(cache=cache) is None


def test_load_fhirpath_ledger__uses_explicit_ledger_without_running(
    environment, runner, cache, run, tmp_path, monkeypatch
):
    path = _write(tmp_path / "supplied.json", run)
    monkeypatch.setenv(docs.LEDGER_ENV, str(path))
    ledger = docs.load_fhirpath_ledger(cache=cache)
    assert (ledger.source, ledger.path) == ("explicit", path)
    assert runner == []


def test_load_fhirpath_ledger__rejects_unknown_mode(environment, cache):
    with pytest.raises(ValueError, match="FHIRCRAFT_DOCS_CONFORMANCE"):
        docs.load_fhirpath_ledger("sometimes", cache=cache)


def test_load_fhirpath_ledger__keeps_only_recent_cached_runs(environment, runner, cache, run):
    for index in range(docs.CACHE_KEEP + 2):
        _write(cache / f"fhirpath-old{index}.json", run)
    docs.load_fhirpath_ledger(cache=cache)
    assert len(list(cache.glob("fhirpath-*.json"))) == docs.CACHE_KEEP


def test_source_fingerprint__changes_with_sources_and_ignores_downloads(tmp_path):
    (tmp_path / "fhircraft").mkdir()
    (tmp_path / "fhircraft" / "engine.py").write_text("a = 1")
    upstream = tmp_path / "tests" / "conformance" / "corpora" / "upstream"
    upstream.mkdir(parents=True)
    initial = docs.source_fingerprint(tmp_path)

    (upstream / "case.json").write_text("{}")
    (tmp_path / "tests" / "conformance" / "report.py").write_text("# renderer")
    assert docs.source_fingerprint(tmp_path) == initial

    (tmp_path / "fhircraft" / "engine.py").write_text("a = 2")
    assert docs.source_fingerprint(tmp_path) != initial


@pytest.mark.parametrize(
    ("counts", "status"),
    [
        (Counter(), "none"),
        (Counter(passed=3, xfailed=1), "pass"),
        (Counter(passed=3, failed=1, xpassed=1), "fail"),
        (Counter(passed=3, xpassed=1), "xpass"),
        (Counter(xfailed=2, skipped=1), "optional"),
    ],
)
def test_cell_status__classifies_outcome_counts(counts, status):
    assert cell_status(counts) == status


def test_render_matrix__shows_counts_per_input_kind(run):
    html = render_matrix(Ledger(run, "cache", Path("ledger.json")))
    assert '<span class="fc-conf__value">2/2</span>' in html  # R4 Basics, all inputs
    assert '<span class="fc-conf__value">1/2</span><span class="fc-conf__note">1 failed</span>' in html
    assert 'title="Custom · R4: 0 passed, 0 failed, 0 unexpected pass, 1 expected failure, 1 skipped"' in html
    assert "fc-conf__chip--optional" in html
    assert "Custom · R5: no results recorded" in html


def test_render_matrix__tags_rows_for_filters(run):
    html = render_matrix(Ledger(run, "cache", Path("ledger.json")))
    assert '<tr data-all="attention" data-model="" data-dict="attention"><th scope="row">Basics' in html
    assert '<tr data-all="optional" data-model="optional" data-dict="optional"><th scope="row">Custom' in html
    assert 'class="fc-conf__empty" data-all="" data-model="attention" data-dict=""' in html


def test_render_matrix__never_rounds_failures_up_to_full_pass(run):
    run["results"] = [_result("Many", "R4", f"c{i}", "model", "passed") for i in range(2000)]
    run["results"].append(_result("Many", "R4", "bad", "model", "failed"))
    html = render_matrix(Ledger(run, "cache", Path("ledger.json")))
    assert "99.9%" in html
    assert ">100%<" not in html


def test_render_matrix__warns_about_stale_results(run):
    html = render_matrix(Ledger(run, "stale", Path("ledger.json")))
    assert "Results may be out of date" in html
    assert "fc-conf__badge--stale" in html


def test_render_summary__links_to_full_matrix(run):
    html = render_summary(Ledger(run, "fresh", Path("ledger.json")), "fhirpath/")
    assert 'href="fhirpath/"' in html
    assert "from 2 test groups" in html


def test_fhirpath_matrix__explains_unavailable_results(environment, monkeypatch):
    monkeypatch.setattr(docs, "run_problem", lambda: "the pinned corpora are missing")
    monkeypatch.setattr(docs, "load_fhirpath_ledger", lambda: None)
    html = docs.fhirpath_matrix()
    assert "Conformance results unavailable" in html
    assert "the pinned corpora are missing" in html
