"""Verify that a ledger covers every pinned FHIRPath case and input kind."""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path
from typing import Any, Sequence

from tests.conformance.ledger.store import read_run
from tests.conformance.suites.fhirpath import load_fhirpath_cases


def _signature(
    release: str,
    suite: str,
    case: str,
    kind: str,
    expression: str,
    input_file: str | None,
    invalid: str | None,
    mode: str | None,
    expected: tuple[tuple[str, str], ...],
) -> tuple[Any, ...]:
    return release, suite, case, kind, expression, input_file, invalid, mode, expected


def verify_run(run: dict[str, Any]) -> None:
    expected = Counter(
        _signature(
            case.release, case.group, case.name, kind, case.expression,
            case.input_file, case.invalid, case.mode,
            tuple((output.type, output.value) for output in case.outputs),
        )
        for case in load_fhirpath_cases()
        for kind in ("model", "dict")
    )
    recorded = Counter(
        _signature(
            item["release"], item["suite"], item["case"], item["input_kind"],
            item["expression"], item["input_file"], item["invalid"], item["mode"],
            tuple((output["type"], output["value"]) for output in item["expected"]),
        )
        for item in run["results"]
    )
    missing, extra = expected - recorded, recorded - expected
    if missing or extra:
        raise ValueError(
            f"Incomplete or mismatched FHIRPath ledger: "
            f"{missing.total()} missing, {extra.total()} unexpected result(s)"
        )


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    args = parser.parse_args(argv)
    try:
        run = read_run(args.ledger)
        verify_run(run)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(2, f"{parser.prog}: error: {exc}\n")
    print(f"Verified {len(run['results'])} FHIRPath results.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
