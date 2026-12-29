---
icon: lucide/badge-check
---

# Conformance

Fhircraft implements several HL7 standards: FHIR resources and profiles, the FHIRPath expression language, FHIRPatch and the FHIR Mapping Language. *Conformance* means that, for a given input, Fhircraft produces the result that the standard prescribes. That covers the same values and types, the same errors, and the same empty results.

This section explains how Fhircraft measures conformance and shows the current results for each standard that has a conformance suite.

## Current status

```python exec="on" html="on"
from tests.conformance.docs import fhirpath_summary

print(fhirpath_summary("fhirpath/"))
```

| Standard | What is tested | Status |
| --- | --- | --- |
| [:lucide-flame: FHIRPath v3.0.0 (STU 3)](https://hl7.org/fhirpath/en/) with the [:lucide-flame: FHIR-specific extensions](https://hl7.org/fhir/fhirpath.html) | The official HL7 FHIRPath test suites of R4, R4B and R5 | Every assessed case passes. [Full results](fhirpath.md), generated with this documentation |
| FHIR resources, profiles and validation | Unit tests only; the FHIR example and validator corpora are pinned for future round-trip and validation suites | No conformance suite yet |
| [:lucide-flame: FHIR Mapping Language](https://hl7.org/fhir/mapping-language.html) | Unit tests only | No conformance suite yet |
| [:lucide-flame: FHIRPatch](https://hl7.org/fhir/fhirpatch.html) | Unit tests only | No conformance suite yet |

## What a conformance result means

A conformance suite is a set of test cases published by the authors of a standard, independently of any implementation. Each case gives an input, an expression or operation, and the expected outcome. Fhircraft runs these cases unchanged and records the outcome of each one. A result is evidence for those cases, not a proof that every possible input behaves correctly. A standard is only as well covered as its test suite.

Each recorded result has one of five outcomes:

| Outcome | Meaning | Counted in the pass rate |
| --- | --- | --- |
| :lucide-circle-check:{ style="color: #0aac23" } **Passed** | Fhircraft produced the expected result. | Yes |
| :lucide-circle-x:{ style="color: #dc3c3d" } **Failed** | Fhircraft produced a different result, or an error where none was expected (or the reverse). | Yes |
| :lucide-circle-alert:{ style="color: #fbb315" } **Unexpected pass** | A case marked as an expected failure passed. The marking is out of date, so the case is counted as not passing. | Yes |
| :lucide-circle-dashed:{ style="color: #6f7c91" } **Expected failure** | The case needs an optional feature that the standard leaves to the host application (such as a terminology server), and Fhircraft does not provide it. | No |
| :lucide-circle-minus:{ style="color: #9e9e9e" } **Skipped** | The case expects an error from such an optional feature. Fhircraft raises an error for the missing feature anyway, so the outcome would say nothing about conformance. | No |

The **pass rate** is the share of *assessed* results (passed, failed and unexpected passes) that passed. Optional cases are listed separately, so that a gap is never hidden.

## How conformance is tested

Conformance testing lives in [`tests/conformance/`](https://github.com/luisfabib/fhircraft/tree/main/tests/conformance), separate from the unit tests:

1. **Pinned corpora.** The official test suites are downloaded from their upstream releases at a fixed version. Each archive's SHA-256 checksum is recorded in a manifest, so every run uses exactly the same cases.
2. **Every case, every input kind.** Each case is evaluated twice: against the Pydantic model of its FHIR release, and against the same resource as a plain dictionary. A case passes only for the input kind it was evaluated on.
3. **Machine-readable ledger.** Every run writes a ledger with the outcome, duration, expression, expected output and failure summary of each result, together with the Fhircraft, pytest and corpus versions. The matrices in this documentation are rendered from such a ledger.
4. **Completeness check.** Before a ledger is published, it is checked to contain one result for every pinned case and input kind. An interrupted or filtered run cannot pass as a complete one.
5. **Scheduled runs.** A GitHub workflow runs the suites every week on the default branch and opens an issue labelled `conformance` for each group of failures.
6. **Live documentation.** The documentation build runs the suites against the code being documented, so the published matrix always matches the documented version. See [where the results come from](fhirpath.md#where-these-results-come-from).

To run the suites yourself, analyze a run or build the matrix locally, see the [conformance testing guide](../community/conformance-testing.md).
