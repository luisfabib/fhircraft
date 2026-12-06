"""Generate reviewable issue drafts from failed conformance ledger results."""

from __future__ import annotations

import argparse
import html
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Sequence

from tests.conformance.ledger.store import LATEST_LEDGER, read_run
from .report import INPUT_KINDS, OUTCOMES, _required_string

# Leave room for issue titles and formatting in GitHub's issue body limit.
MAX_BODY_BYTES = 55_000


def _cell(value: Any) -> str:
    if not isinstance(value, str):
        value = json.dumps(value, ensure_ascii=False, sort_keys=True)
    return (
        html.escape(value, quote=True)
        .replace("|", "&#124;")
        .replace("\n", "<br>")
        .replace("\r", "&#13;")
    )


def _row(result: dict[str, Any]) -> str:
    values = (
        result["release"],
        result["case_id"],
        result["input_kind"],
        result["expression"],
        result["expected"],
        result["invalid"],
        result["input_file"],
        result["mode"],
        result["failure_summary"],
    )
    return "| " + " | ".join(_cell(value) for value in values) + " |\n"


def _validate_result(result: Any, index: int) -> dict[str, Any]:
    context = f"result {index}"
    if not isinstance(result, dict):
        raise ValueError(f"{context}: expected an object")
    for key in ("release", "suite", "case_id", "input_kind", "outcome"):
        _required_string(result, key, context)
    if result["input_kind"] not in INPUT_KINDS or result["outcome"] not in OUTCOMES:
        raise ValueError(f"{context}: unsupported input kind or outcome")
    if result["outcome"] != "failed":
        return result
    for key in ("expression", "failure_summary"):
        _required_string(result, key, context)
    if not isinstance(result.get("expected"), list) or not all(
        isinstance(output, dict)
        and isinstance(output.get("type"), str)
        and isinstance(output.get("value"), str)
        for output in result["expected"]
    ):
        raise ValueError(f"{context}: expected must be a list of typed outputs")
    for key in ("invalid", "input_file", "mode"):
        if key not in result or (
            result[key] is not None and not isinstance(result[key], str)
        ):
            raise ValueError(f"{context}: {key} must be a string or null")
    return result


def generate_issues(run: dict[str, Any]) -> list[dict[str, str]]:
    """Create drafts grouped by upstream suite, without inferring root causes."""
    run_id = _required_string(run, "run_id", "ledger")
    created_at = _required_string(run, "created_at", "ledger")
    metadata = run.get("metadata")
    if not isinstance(metadata, dict):
        raise ValueError("ledger: metadata must be an object")
    fhircraft = _required_string(metadata, "fhircraft", "metadata")
    pytest_version = _required_string(metadata, "pytest", "metadata")
    corpora = metadata.get("corpora")
    if (
        not isinstance(corpora, dict)
        or not corpora
        or not all(
            isinstance(name, str) and name and isinstance(version, str) and version
            for name, version in corpora.items()
        )
    ):
        raise ValueError("metadata: corpora must be a nonempty version mapping")
    results = run.get("results")
    if not isinstance(results, list) or not results:
        raise ValueError("ledger: results must be a nonempty list")

    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for index, value in enumerate(results):
        result = _validate_result(value, index)
        if result["outcome"] == "failed":
            groups[result["suite"]].append(result)

    issues: list[dict[str, str]] = []
    for suite, failures in sorted(groups.items()):
        failures.sort(
            key=lambda result: (
                result["release"],
                result["case_id"],
                result["input_kind"],
                result["expression"],
                json.dumps(result["expected"], sort_keys=True),
                result["input_file"] or "",
                result["invalid"] or "",
                result["mode"] or "",
                result["failure_summary"],
            )
        )
        header = (
            f"## Summary\n\nInvestigate recorded FHIRPath failures in upstream group "
            f"**{_cell(suite)}**. This grouping is for triage and does not establish "
            "a common root cause; failures may be caused by the engine, runner, input "
            "loading, or expectations. Review existing issues before publishing.\n\n"
            f"## Run\n\n- Ledger run: {_cell(run_id)} ({_cell(created_at)})\n"
            f"- Fhircraft: {_cell(fhircraft)}; pytest: {_cell(pytest_version)}\n"
            f"- Corpora: {_cell(corpora)}\n\n"
            "The run may be filtered or incomplete. Expected-failure and skipped "
            "results are not included. Actual values and full tracebacks are not "
            "retained in this ledger; rerun the cases to inspect them.\n\n"
            "## Reproduce\n\n"
            "Fetch the pinned corpora, then run:\n\n"
            "```sh\npython -m tests.conformance.corpora.fetch\n"
            "pytest -v tests/conformance/suites/test_fhirpath.py\n```\n\n"
            "Find the case IDs and input kinds below in pytest output. Upstream "
            "may reuse case names; compare expressions when identifying cases.\n\n"
            "## Recorded failures\n\n"
            "| Release | Case ID | Input kind | Expression | Expected outputs | "
            "Invalid | Input file | Mode | Failure summary |\n"
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- |\n"
        )
        chunks: list[list[str]] = [[]]
        header_size = len(header.encode("utf-8"))
        size = header_size
        for result in failures:
            row = _row(result)
            row_size = len(row.encode("utf-8"))
            if header_size + row_size > MAX_BODY_BYTES:
                raise ValueError(
                    f"Failure {result['case_id']!r} is too large for an issue draft"
                )
            if size + row_size > MAX_BODY_BYTES:
                chunks.append([])
                size = header_size
            chunks[-1].append(row)
            size += row_size
        for index, rows in enumerate(chunks, 1):
            part = f" (part {index}/{len(chunks)})" if len(chunks) > 1 else ""
            issues.append(
                {
                    "title": f"Investigate FHIRPath conformance failures: {suite}{part}",
                    "body": header + "".join(rows),
                }
            )
    return issues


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
        "--format",
        choices=("json", "markdown"),
        default="json",
        help="output format (default: json list of title/body objects)",
    )
    parser.add_argument(
        "--output", "-o", type=Path, help="write to a file instead of stdout"
    )
    args = parser.parse_args(argv)
    try:
        issues = generate_issues(read_run(args.ledger))
        if args.format == "json":
            output = json.dumps(issues, ensure_ascii=False, indent=2) + "\n"
        elif issues:
            output = "\n\n---\n\n".join(
                f"# {issue['title']}\n\n{issue['body']}" for issue in issues
            )
        else:
            output = "No failed results recorded; no issue drafts generated.\n"
        if args.output is None:
            sys.stdout.write(output)
        else:
            if args.output.resolve() == args.ledger.resolve():
                raise ValueError("output must not overwrite the input ledger")
            args.output.write_text(output, encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{parser.prog}: error: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
