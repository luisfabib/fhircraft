# Conformance test foundation

This directory prepares reproducible inputs for future FHIRPath, round-trip,
and validator conformance tests. The existing tests live in `tests/unit/` and
their shared fixtures remain in `tests/unit/fixtures/`.

| Directory | Purpose |
| --- | --- |
| `corpora/manifest.json` | Pinned sources, versions, archive SHA-256 digests, and license notes |
| `corpora/upstream/` | Downloaded, untracked corpus data, preserving upstream paths |
| `oracle/` | Reserved for the reference validator |
| `ledger/` | Reserved for results and reporting |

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
evaluation-only checks. Optional host modes (`custom`, `cda`, `html`, and `tx`)
are reported as expected failures because they depend on functions or services
outside the FHIRPath engine.

The suite requires the pinned corpora to be present. Its conformance-scoped
fixture checks them and reports the download command if they are missing or
stale. Unit-only runs (`pytest tests/unit`) do not require corpora. Loaders that
read corpora during collection call `tests.conformance.corpora.require_corpora()`
before parsing files, since fixtures run after collection. Per-case persistence
and report generation are reserved for the follow-up reporting work.

This layout intentionally differs from the original proposals in
[#437](https://github.com/luisfabib/fhircraft/issues/437) and
[#440](https://github.com/luisfabib/fhircraft/issues/440). Their future
commands should be coordinated around `tests/conformance/` and, subject
to the report implementation, `python -m tests.conformance.report`.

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
