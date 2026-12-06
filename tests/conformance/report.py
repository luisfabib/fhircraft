"""Summarize a conformance ledger as a Markdown matrix."""

from __future__ import annotations

import argparse
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Sequence

from tests.conformance.ledger.store import LATEST_LEDGER, read_run

OUTCOMES = ("passed", "failed", "xfailed", "xpassed", "skipped")
INPUT_KINDS = ("model", "dict")


def _text(value: str) -> str:
    """Keep ledger values within a Markdown table cell or line."""
    return (
        value.replace("\\", "\\\\")
        .replace("|", "\\|")
        .replace("\n", " ")
        .replace("\r", " ")
    )


def _required_string(data: dict[str, Any], key: str, context: str) -> str:
    value = data.get(key)
    if not isinstance(value, str) or not value:
        raise ValueError(f"{context}: {key} must be a nonempty string")
    return value


def _versions(metadata: dict[str, Any], key: str) -> str:
    versions = metadata.get(key)
    if not isinstance(versions, dict) or not versions:
        raise ValueError(f"metadata: {key} must be a nonempty version mapping")
    if not all(
        isinstance(name, str)
        and name
        and isinstance(version, str)
        and version
        for name, version in versions.items()
    ):
        raise ValueError(f"metadata: invalid {key} version mapping")
    return ", ".join(
        f"{_text(name)}: {_text(version)}" for name, version in sorted(versions.items())
    )


def _cell(counts: Counter[str]) -> str:
    if not counts:
        return "not recorded"
    total = sum(counts.values())
    assessed = counts["passed"] + counts["failed"] + counts["xpassed"]
    rate = f"{100 * counts['passed'] / assessed:.1f}%" if assessed else "n/a"
    return (
        f"{counts['passed']}/{total} ({rate}); "
        f"F {counts['failed']}, XF {counts['xfailed']}, "
        f"XP {counts['xpassed']}, S {counts['skipped']}"
    )


def render_report(run: dict[str, Any], input_kind: str = "all") -> str:
    """Render a suite × release matrix, preserving all outcome categories."""
    if input_kind not in ("all", *INPUT_KINDS):
        raise ValueError(f"Unknown input kind: {input_kind!r}")

    metadata = run["metadata"]
    if not isinstance(metadata, dict):
        raise ValueError("metadata must be an object")
    run_id = _required_string(run, "run_id", "ledger")
    created_at = _required_string(run, "created_at", "ledger")
    fhircraft = _required_string(metadata, "fhircraft", "metadata")
    pytest_version = _required_string(metadata, "pytest", "metadata")
    corpora = _versions(metadata, "corpora")
    validator = _versions(metadata, "validator")
    results = run.get("results")
    if not isinstance(results, list) or not results:
        raise ValueError("ledger: results must be a nonempty list")

    matrix: dict[tuple[str, str], Counter[str]] = defaultdict(Counter)
    totals: dict[str, Counter[str]] = defaultdict(Counter)
    for index, result in enumerate(results):
        context = f"result {index}"
        if not isinstance(result, dict):
            raise ValueError(f"{context}: expected an object")
        release = _required_string(result, "release", context)
        suite = _required_string(result, "suite", context)
        _required_string(result, "case_id", context)
        kind = _required_string(result, "input_kind", context)
        outcome = _required_string(result, "outcome", context)
        if kind not in INPUT_KINDS or outcome not in OUTCOMES:
            raise ValueError(f"{context}: unsupported input kind or outcome")
        if input_kind != "all" and kind != input_kind:
            continue
        matrix[suite, release][outcome] += 1
        totals[release][outcome] += 1

    if not matrix:
        raise ValueError(f"No results for input kind {input_kind!r}")

    releases = sorted(totals)
    suites = sorted({suite for suite, _ in matrix})
    lines = [
        "# Conformance matrix",
        "",
        f"- Run: {_text(run_id)} ({_text(created_at)})",
        f"- Fhircraft: {_text(fhircraft)}; pytest: {_text(pytest_version)}",
        f"- Corpora: {corpora}",
        f"- Validator corpus dependencies: {validator} (no validator execution implied)",
        f"- Input kind: {_text(input_kind)}",
        "",
        "Each cell shows passed/recorded and the pass rate among assessed results "
        "(passed, failed, and unexpected passes). XF = expected failure, "
        "XP = unexpected pass, S = skipped, F = failed; XF and S are excluded "
        "from the rate. Each input kind is a separate result. "
        "Missing cells were not recorded. A filtered or interrupted run may be incomplete.",
        "",
        "| Suite | " + " | ".join(_text(release) for release in releases) + " |",
        "| --- | " + " | ".join("---" for _ in releases) + " |",
    ]
    for suite in suites:
        lines.append(
            "| "
            + _text(suite)
            + " | "
            + " | ".join(
                _cell(matrix.get((suite, release), Counter())) for release in releases
            )
            + " |"
        )
    lines.append(
        "| **Total** | " + " | ".join(_cell(totals[release]) for release in releases) + " |"
    )
    return "\n".join(lines) + "\n"


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "ledger",
        nargs="?",
        type=Path,
        default=LATEST_LEDGER,
        help="ledger JSON path (default: latest conformance run)",
    )
    parser.add_argument(
        "--input-kind",
        choices=("all", *INPUT_KINDS),
        default="all",
        help="select model or dictionary results (default: all)",
    )
    parser.add_argument(
        "--output",
        "-o",
        type=Path,
        help="write the Markdown report to this file instead of stdout",
    )
    args = parser.parse_args(argv)
    try:
        report = render_report(read_run(args.ledger), args.input_kind)
        if args.output is None:
            sys.stdout.write(report)
        else:
            if args.output.resolve() == args.ledger.resolve():
                raise ValueError("output must not overwrite the input ledger")
            args.output.write_text(report, encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{parser.prog}: error: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
