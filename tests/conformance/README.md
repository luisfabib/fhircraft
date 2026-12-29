# Conformance testing

This directory prepares reproducible inputs for FHIRPath, round-trip, and
validator conformance tests. The existing unit tests live in `tests/unit/` and
their shared fixtures remain in `tests/unit/fixtures/`.

| Directory | Purpose |
| --- | --- |
| `corpora/manifest.json` | Pinned sources, versions, archive SHA-256 digests, and license notes |
| `corpora/upstream/` | Downloaded, untracked corpus data, preserving upstream paths |
| `oracle/` | Reserved for the reference validator |
| `ledger/` | Machine-readable conformance run results and archives |

## Download the corpora

From the repository root, with Python 3.11 or newer and internet access:

```shell
python -m tests.conformance.corpora.fetch
```

The command downloads the complete FHIR test-cases snapshot and the JSON and
XML example archives for R4, R4B, and R5. It verifies each archive's SHA-256
before extracting it and preserves the existing copy if a download, checksum,
or extraction fails. Rerunning the command reuses complete, current corpora
and re-downloads missing, incomplete, or stale ones. It does not silently
update the pins. The downloads total approximately 205 MiB; extracted files
occupy approximately 1.3 GiB, with additional temporary space needed during
download and extraction.

The FHIRPath XML files are in `corpora/upstream/fhir-test-cases/{r4,r4b,r5}/fhirpath/`;
their referenced inputs are in the corresponding release directory. The
validator manifest is at `corpora/upstream/fhir-test-cases/validator/manifest.json`.
Release examples are under `corpora/upstream/fhir-examples/<release>/<format>/`.
Archive layouts are preserved: notably, the R4B JSON archive contains an
additional `examples-json/` directory. FHIR example filenames can differ
between XML and JSON.

Normal `pytest` discovers `tests/unit/` and `tests/conformance/`. The FHIRPath
specification suite can be run with:

```shell
pytest tests/conformance/suites/test_fhirpath.py
```

It evaluates each pinned R4, R4B, and R5 case against both release-specific
models and raw dictionaries. Failed comparisons include the expression and
expected and actual values. Cases without declared outputs are run as
evaluation-only checks. Cases in the optional host modes (`custom`, `cda`, and
`tx`) are reported as expected failures because they depend on functions or
services outside the FHIRPath engine. A case stays optional when its group has
such a mode and the case sets another one (`documentFunctions` is `custom`, some
of its cases are `element`). Optional cases that expect an error are skipped:
Fhircraft raises for the functions they need, so that error says nothing.
The result of a case marked `predicate="true"` is converted to a Boolean before it
is compared: a single Boolean keeps its value, and any other result is true unless
it is empty.
Cases with a `context` are evaluated on the nodes that expression selects. In the
`semantic` mode, cases that expect an error for a declared `contextType` are
expected failures too: the error comes from static type checking, which Fhircraft
does not do.

Each run that executes FHIRPath cases writes a machine-readable ledger to
`tests/conformance/ledger/latest.json` and archives the same snapshot under
`tests/conformance/ledger/runs/`. The ledger records each case/input-kind
outcome, duration, expression, expected outputs, failure summary, and the
Fhircraft, pytest, corpus, and validator versions. Override the latest-ledger
path with `--conformance-ledger PATH`; the archive is stored alongside it in a
`runs/` directory. Generated ledger files are ignored by Git.

The suite requires the pinned corpora to be present. Its conformance-scoped
fixture checks them and reports the download command if they are missing or
stale. Unit-only runs (`pytest tests/unit`) do not require corpora. Loaders that
read corpora during collection call `tests.conformance.corpora.require_corpora()`
before parsing files, since fixtures run after collection.

## Analyze a run

Render the most recent ledger as a Markdown suite-by-release matrix:

```shell
python -m tests.conformance.report
```

The command analyzes saved outcomes; it does not rerun tests. Rows represent
the upstream FHIRPath case groups stored as `suite` in the ledger. Pass an
archived ledger path to inspect a particular run; add
`--input-kind model` or `--input-kind dict` to filter results, and `-o matrix.md`
to write a Markdown file instead of printing it. Each cell reports passed and
recorded counts, a pass rate over passed, failed, and unexpected-pass results,
and counts for failures, expected failures, unexpected passes, and skips.
Expected failures and skips are excluded from the rate. Each input kind counts
as a separate result. Missing cells indicate no recorded results, not a pass.
The ledger may represent a filtered or interrupted test run; do not treat it
as proof that all cases were executed.

The report includes the versions captured in the ledger rather than reading
the current corpus. Validator metadata refers to corpus dependencies and does
not imply that a reference validator was run. The command exits successfully
when the report is generated, even if the run contains failed cases; malformed
or missing ledgers produce an error and nonzero exit status.

## Render the matrix in the documentation

The documentation's FHIRPath conformance page shows a matrix rendered by
`tests/conformance/docs.py` during the build, from a run of the suite against the
code being documented. Building it needs the development extras and the pinned
corpora:

```shell
pip install -e '.[dev,docs]'
python -m tests.conformance.corpora.fetch   # once
python -m tests.conformance.docs            # optional: warm the cache before serving
zensical serve
```

The run takes about a minute. Its ledger is cached in `ledger/docs-cache/`
(ignored by Git), keyed by a fingerprint of the `fhircraft` sources, the parts of
the harness that run the cases (`suites/`, `conftest.py`, the ledger store and
the completeness check), the corpus manifest, `pyproject.toml`, `uv.lock` and the
Python version. Later builds, including every rebuild of `zensical serve`, reuse
the cached ledger until one of these changes; changes to the rendering, report or
issue tools do not invalidate it. The cache is kept outside `.cache/`, which
`zensical build --clean` empties. Zensical caches rendered pages itself, so a
running `zensical serve` shows new results only once it renders the page again.

Two environment variables control the build:

| Variable | Effect |
| --- | --- |
| `FHIRCRAFT_DOCS_CONFORMANCE=auto` | Default. Runs the suite only if no cached ledger matches the current sources. |
| `FHIRCRAFT_DOCS_CONFORMANCE=refresh` | Always runs the suite. `python -m tests.conformance.docs --refresh` does the same outside a build. |
| `FHIRCRAFT_DOCS_CONFORMANCE=cached` | Never runs the suite. Renders the most recent local ledger, marked as out of date if the sources have changed since. |
| `FHIRCRAFT_CONFORMANCE_LEDGER=PATH` | Renders the given ledger, for example one downloaded from the weekly workflow, without running the suite. |

If pytest or the corpora are missing, the build does not fail: it renders the
most recent local ledger, marked as out of date, or a notice explaining how to
produce one. The documentation workflows install the development extras and
download the corpora, caching them by manifest checksum.

## Draft issues from failures

Generate a JSON list of issue drafts from the latest run:

```shell
python -m tests.conformance.issues -o issue-drafts.json
```

Each item has `title` and `body` fields. Supply an archived ledger path to use
another run, or `--format markdown` for a readable combined document. Only
`failed` results are included; expected failures, skips, passes, and unexpected
passes are not. No issues are published or checked against GitHub.

Drafts group failures by upstream suite, splitting large groups into parts.
The grouping is for triage, not a claim that failures share a root cause.
Each recorded failure has its own row with its release, case, input kind,
expression, expectations, input, and recorded failure summary. The ledger may
be incomplete, and its summaries generally do not contain actual results or
full tracebacks. Rerun and investigate failures, check existing issues, and
edit or split drafts before publishing. Identically named upstream cases can
have different expressions. An all-passing run produces an empty JSON list.

## Scheduled GitHub Actions run

The FHIRPath conformance workflow runs weekly on Monday at 04:23 UTC and can
also be started manually on the default branch. It downloads the pinned
corpora, runs the complete suite, and checks that every case/input combination
is present before generating a ledger, matrix, and JSON issue drafts. Expected
test failures do not stop report generation; interrupted or incomplete runs do.

The workflow uploads those three files in the `fhirpath-conformance-matrix`
Actions artifact. It removes older artifacts with that name only after the new
upload succeeds. Artifacts are subject to GitHub's retention limit (configured
for 90 days, or the repository's lower maximum), even if no subsequent run
occurs.

For each draft the workflow finds an open issue with the exact title, ignoring
pull requests. It creates a new issue if none exists; otherwise it adds the
draft body as a comment only if no existing comment has exactly that body.
Both `conformance` and `bot:issue` labels are applied, creating missing labels
as needed. Duplicate open issue titles stop publication for manual resolution.
Draft grouping does not prove a shared root cause, and publication does not
close issues whose failures disappear.

## Sources and licenses

* [FHIR/fhir-test-cases](https://github.com/FHIR/fhir-test-cases) supplies the
  FHIRPath tests, their inputs, and the validator cases. Its `LICENSE.txt`
  contains Apache 2.0, while its README describes the contents as public
  domain. Both files are retained in the downloaded snapshot.
* The published FHIR examples are downloaded from the versioned
  [R4](https://hl7.org/fhir/R4/), [R4B](https://hl7.org/fhir/R4B/), and
  [R5](https://hl7.org/fhir/R5/) release sites. The FHIR specification is
  [licensed under CC0](https://hl7.org/fhir/R5/license.html).

FHIR notes that its materials may contain third-party intellectual property
subject to separate rights. Do not assume either source's general statement
grants permission to redistribute every included item. Corpora are fetched
locally and are excluded from the wheel and source distribution; consult the
applicable notices and third-party terms before any redistribution.

## Updating a corpus

1. Select the intended upstream commit or published FHIR release explicitly.
   Check its test/input layout and applicable licenses and notices.
2. Download the candidate archive from its official source and calculate its
   SHA-256, for example with `sha256sum <archive>`. Independently verify the
   source and record the full commit or release, URL, digest, required paths,
   and license information in `corpora/manifest.json`.
3. Run `python -m tests.conformance.corpora.fetch`, inspect the refreshed data and
   required inputs, and run the relevant tests. Update the documentation if
   the layout, sizes, or license terms have changed.
4. Submit the manifest and related changes in an explicit pull request. Never
   replace a checksum merely to suppress a mismatch: investigate changed
   upstream bytes first.
