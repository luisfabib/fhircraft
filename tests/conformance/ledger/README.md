# Conformance result ledger

The FHIRPath pytest suite automatically writes a JSON snapshot to `latest.json`
and an immutable copy to `runs/<run-id>.json` after a run. Both paths are
ignored by Git because they are generated from the locally installed package,
the pinned corpora, and the test outcomes observed on that machine.

Each snapshot contains:

* Schema version, run ID, and UTC creation time.
* Fhircraft and pytest versions, pinned corpus versions, and validator corpus
  versions.
* One result for each FHIRPath case and input kind (`model` or `dict`),
  including outcome, duration, expression, expected output, and a short failure
  summary when applicable.

Run the suite normally to refresh the ledger:

```shell
pytest tests/conformance/suites/test_fhirpath.py
```

Set `--conformance-ledger PATH` to write the latest snapshot elsewhere. An
archive is written to a sibling `runs/` directory. To analyze the latest run,
use `python -m tests.conformance.report`; pass a snapshot path to analyze an
archived run. See the [conformance README](../README.md#analyze-a-run) for
filtering and output options.

To draft issues for recorded failures, use
`python -m tests.conformance.issues -o issue-drafts.json`. See
[draft issues from failures](../README.md#draft-issues-from-failures) for
format options and review limitations.
