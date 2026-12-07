---
icon: lucide/badge-check
---

# Conformance

Conformance testing measures Fhircraft's behavior against published FHIR test
cases. Its aim is to make supported behavior and gaps visible, reproducible,
and traceable across FHIR releases; a passing test is evidence for that case,
not a blanket claim that an entire feature or release is conformant.

## Testing setup

The current evaluation covers the pinned HL7 FHIRPath specification suites
for R4, R4B, and R5. Pytest evaluates each case using both a release-specific
FHIR model and a raw dictionary. The runner compares declared typed outputs,
checks invalid expressions, and records optional host-feature modes as expected
failures. Results are saved in a versioned JSON ledger and summarized by
upstream test group and FHIR release.

The scheduled conformance workflow runs weekly and can also be started
manually. It checks that the ledger covers the complete suite before uploading
the results. To reproduce a run locally, see the
[conformance testing instructions](../community/conformance-testing.md).
The matrix describes FHIRPath testing only; it does not imply that a reference
validator or other conformance suites have been run.

## FHIRPath Conformance

The development documentation uses the latest available, completed
default-branch conformance workflow artifact when it is deployed. If no such
artifact is available, the dated baseline below is used instead. The run ID,
timestamp, and versions in the matrix identify the source of the results.
Release documentation and local builds use the baseline unless another matrix
is explicitly supplied.

```python exec="on"
import os
from pathlib import Path

matrix = Path(os.environ.get(
    "CONFORMANCE_MATRIX_PATH",
    "tests/conformance/ledger/baseline-matrix.md",
))
print(matrix.read_text(encoding="utf-8"))
```
