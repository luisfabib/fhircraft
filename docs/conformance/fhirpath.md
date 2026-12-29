---
icon: lucide/badge-check
---

# FHIRPath Conformance

Fhircraft's [FHIRPath engine](../user-guide/fhirpath.md) conforms to [:lucide-flame: FHIRPath v3.0.0 (STU 3)](https://hl7.org/fhirpath/en/) and the [:lucide-flame: FHIR-specific functions and variables](https://hl7.org/fhir/fhirpath.html). It passes every assessed case of the official FHIRPath test suites that HL7 publishes in [:lucide-flame: FHIR/fhir-test-cases](https://github.com/FHIR/fhir-test-cases). Each FHIR release (R4, R4B and R5) has its own suite, which runs on the example resources of that release. The only cases not assessed need optional features that the specification leaves to the host application; see [Optional features](#optional-features).

!!! success "Conformance claim"

    Fhircraft passes all assessed cases of the official HL7 FHIRPath v3.0.0 test suites for FHIR R4, R4B and R5, for both Pydantic models and plain dictionaries. The matrix below is regenerated from the code being documented, so it shows the current state if this ever changes.

## Conformance matrix

The matrix below shows every test group (rows) for every FHIR release (columns). Each cell gives the number of passed cases out of the assessed cases. Hover over a cell for its full breakdown. Use the switches to show model or dictionary inputs only, or to list only the groups that need attention or contain optional cases.

```python exec="on" html="on"
from tests.conformance.docs import fhirpath_matrix

print(fhirpath_matrix())
```

## Optional features

The specification leaves a few features to the host application. Cases that depend on them are reported as expected failures or skips. They are not counted in the pass rate:

| Group | Mode | Why it is not assessed |
| --- | --- | --- |
| `documentFunctions` | `custom` | Tests functions of a host-defined document environment, outside the FHIRPath engine. Cases that expect an error from these functions are skipped. |
| `TerminologyTests` | `tx` | Needs a terminology server (`%terminologies`). |
| `cdaTests` | `cda` | Evaluates expressions on HL7 CDA documents, which Fhircraft does not model. |
| `isSemanticChecks`, one `testIif` case | `semantic`, `strict` | Expects an error from static type checking of an expression against declared types. Fhircraft checks types when it evaluates an expression, not beforehand. |

## Where these results come from

The matrix is not maintained by hand. The documentation build runs the complete suite against the code being documented, checks that every case was recorded, and renders the outcome, so the matrix always matches this version of Fhircraft. The badge above the release cards shows the run the results come from. It reads *Out of date* if the build could not run the suite and fell back to an earlier run.

To run the suite yourself or build this matrix locally, see the [conformance testing guide](../community/conformance-testing.md).
