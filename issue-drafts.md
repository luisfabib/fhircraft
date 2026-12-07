# Investigate FHIRPath conformance failures: Comparable

## Summary

Investigate recorded FHIRPath failures in upstream group **Comparable**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/Comparable/Comparable1 | dict | 1 &#x27;cm&#x27;.comparable(1 &#x27;[in_i]&#x27;) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/Comparable/Comparable1 | model | 1 &#x27;cm&#x27;.comparable(1 &#x27;[in_i]&#x27;) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/Comparable/Comparable2 | dict | 1 &#x27;cm&#x27;.comparable(1 &#x27;[s]&#x27;) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/Comparable/Comparable2 | model | 1 &#x27;cm&#x27;.comparable(1 &#x27;[s]&#x27;) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/Comparable/Comparable3 | dict | 1 &#x27;cm&#x27;.comparable(1 &#x27;s&#x27;) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/Comparable/Comparable3 | model | 1 &#x27;cm&#x27;.comparable(1 &#x27;s&#x27;) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/Comparable/Comparable1 | dict | 1 &#x27;cm&#x27;.comparable(1 &#x27;[in_i]&#x27;) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/Comparable/Comparable1 | model | 1 &#x27;cm&#x27;.comparable(1 &#x27;[in_i]&#x27;) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/Comparable/Comparable2 | dict | 1 &#x27;cm&#x27;.comparable(1 &#x27;[s]&#x27;) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/Comparable/Comparable2 | model | 1 &#x27;cm&#x27;.comparable(1 &#x27;[s]&#x27;) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/Comparable/Comparable3 | dict | 1 &#x27;cm&#x27;.comparable(1 &#x27;s&#x27;) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/Comparable/Comparable3 | model | 1 &#x27;cm&#x27;.comparable(1 &#x27;s&#x27;) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: HTMLChecks

## Summary

Investigate recorded FHIRPath failures in upstream group **HTMLChecks**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R5 | R5/HTMLChecks/htmlTest04 | dict | %resource.parameter.where(name=&#x27;notString&#x27;).value.htmlChecks().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-html.xml | html | [XPASS(strict)] FHIRPath suite mode &#x27;html&#x27; requires optional host features |
| R5 | R5/HTMLChecks/htmlTest04 | model | %resource.parameter.where(name=&#x27;notString&#x27;).value.htmlChecks().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-html.xml | html | [XPASS(strict)] FHIRPath suite mode &#x27;html&#x27; requires optional host features |


---

# Investigate FHIRPath conformance failures: HighBoundary

## Summary

Investigate recorded FHIRPath failures in upstream group **HighBoundary**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/HighBoundary/HighBoundaryDateMonth | dict | @2014.highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-12&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDateMonth | model | @2014.highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-12&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDateTimeMillisecond1 | dict | @2014-01-01T08.highBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:59.999-12:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDateTimeMillisecond1 | model | @2014-01-01T08.highBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:59.999-12:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDateTimeMillisecond2 | dict | @2014-01-01T08:05-05:00.highBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:05:59.999-05:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDateTimeMillisecond2 | model | @2014-01-01T08:05-05:00.highBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:05:59.999-05:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDateTimeMillisecond3 | dict | @2014-01-01T08.highBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:59.999-12:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDateTimeMillisecond3 | model | @2014-01-01T08.highBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:59.999-12:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal | dict | 1.587.highBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal | model | 1.587.highBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal1 | dict | 1.587.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal1 | model | 1.587.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal10 | dict | 1.highBoundary(5) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.50000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal10 | model | 1.highBoundary(5) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.50000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal11 | dict | 12.587.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal11 | model | 12.587.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal12 | dict | 12.500.highBoundary(4) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.5005&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal12 | model | 12.500.highBoundary(4) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.5005&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal13 | dict | 120.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal13 | model | 120.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal14 | dict | -120.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal14 | model | -120.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal15 | dict | 0.0034.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal15 | model | 0.0034.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal16 | dict | -0.0034.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal16 | model | -0.0034.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal2 | dict | 1.587.highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.587500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal2 | model | 1.587.highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.587500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal3 | dict | 1.587.highBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal3 | model | 1.587.highBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal4 | dict | (-1.587).highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58650000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/HighBoundary/HighBoundaryDecimal4 | model | (-1.587).highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58650000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/HighBoundary/HighBoundaryDecimal5 | dict | (-1.587).highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal5 | model | (-1.587).highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal6 | dict | (-1.587).highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.586500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal6 | model | (-1.587).highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.586500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal7 | dict | 1.587.highBoundary(39) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal7 | model | 1.587.highBoundary(39) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal8 | dict | 1.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.50000000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/HighBoundary/HighBoundaryDecimal8 | model | 1.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.50000000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/HighBoundary/HighBoundaryDecimal9 | dict | 1.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;2&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimal9 | model | 1.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;2&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimalCarry1 | dict | 9.95.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;10.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimalCarry1 | model | 9.95.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;10.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimalCarry2 | dict | 0.996.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimalCarry2 | model | 0.996.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimalCarry3 | dict | 99.96.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;100.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimalCarry3 | model | 99.96.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;100.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimalCarry4 | dict | 9.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;10&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimalCarry4 | model | 9.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;10&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimalDefault | dict | 1.587.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/HighBoundary/HighBoundaryDecimalDefault | model | 1.587.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/HighBoundary/HighBoundaryDecimalExponent1 | dict | Parameters.parameter[0].value.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;955&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimalExponent1 | model | Parameters.parameter[0].value.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;955&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimalExponent2 | dict | Parameters.parameter[0].value.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;955.00000000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/HighBoundary/HighBoundaryDecimalExponent2 | model | Parameters.parameter[0].value.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;955.00000000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/HighBoundary/HighBoundaryDecimalExponent3 | dict | Parameters.parameter[1].value.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.00155000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/HighBoundary/HighBoundaryDecimalExponent3 | model | Parameters.parameter[1].value.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.00155000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/HighBoundary/HighBoundaryDecimalExponent4 | dict | Parameters.parameter[2].value.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-945&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimalExponent4 | model | Parameters.parameter[2].value.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-945&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimalExponent5 | dict | Parameters.parameter[3].value.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;155.0&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryDecimalExponent5 | model | Parameters.parameter[3].value.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;155.0&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryQuantity | dict | 1.587 &#x27;m&#x27;.highBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000 &#x27;m&#x27;&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryQuantity | model | 1.587 &#x27;m&#x27;.highBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000 &#x27;m&#x27;&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryTimeMillisecond | dict | @T10:30.highBoundary(9) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@T10:30:59.999&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/HighBoundary/HighBoundaryTimeMillisecond | model | @T10:30.highBoundary(9) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@T10:30:59.999&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDateMonth | dict | @2014.highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-12&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDateMonth | model | @2014.highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-12&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDateTimeMillisecond1 | dict | @2014-01-01T08.highBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:59.999-12:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDateTimeMillisecond1 | model | @2014-01-01T08.highBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:59.999-12:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDateTimeMillisecond2 | dict | @2014-01-01T08:05-05:00.highBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:05:59.999-05:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDateTimeMillisecond2 | model | @2014-01-01T08:05-05:00.highBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:05:59.999-05:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDateTimeMillisecond3 | dict | @2014-01-01T08.highBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:59.999-12:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDateTimeMillisecond3 | model | @2014-01-01T08.highBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:59.999-12:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal | dict | 1.587.highBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal | model | 1.587.highBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal1 | dict | 1.587.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal1 | model | 1.587.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal10 | dict | 1.highBoundary(5) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.50000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal10 | model | 1.highBoundary(5) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.50000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal11 | dict | 12.587.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal11 | model | 12.587.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal12 | dict | 12.500.highBoundary(4) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.5005&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal12 | model | 12.500.highBoundary(4) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.5005&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal13 | dict | 120.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal13 | model | 120.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal14 | dict | -120.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal14 | model | -120.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal15 | dict | 0.0034.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal15 | model | 0.0034.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal16 | dict | -0.0034.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal16 | model | -0.0034.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal2 | dict | 1.587.highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.587500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal2 | model | 1.587.highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.587500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal3 | dict | 1.587.highBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal3 | model | 1.587.highBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal4 | dict | (-1.587).highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58650000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/HighBoundary/HighBoundaryDecimal4 | model | (-1.587).highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58650000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/HighBoundary/HighBoundaryDecimal5 | dict | (-1.587).highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal5 | model | (-1.587).highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal6 | dict | (-1.587).highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.586500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal6 | model | (-1.587).highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.586500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal7 | dict | 1.587.highBoundary(39) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal7 | model | 1.587.highBoundary(39) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal8 | dict | 1.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.50000000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/HighBoundary/HighBoundaryDecimal8 | model | 1.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.50000000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/HighBoundary/HighBoundaryDecimal9 | dict | 1.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;2&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimal9 | model | 1.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;2&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimalCarry1 | dict | 9.95.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;10.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimalCarry1 | model | 9.95.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;10.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimalCarry2 | dict | 0.996.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimalCarry2 | model | 0.996.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimalCarry3 | dict | 99.96.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;100.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimalCarry3 | model | 99.96.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;100.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimalCarry4 | dict | 9.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;10&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimalCarry4 | model | 9.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;10&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimalDefault | dict | 1.587.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/HighBoundary/HighBoundaryDecimalDefault | model | 1.587.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/HighBoundary/HighBoundaryDecimalExponent1 | dict | Parameters.parameter[0].value.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;955&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimalExponent1 | model | Parameters.parameter[0].value.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;955&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimalExponent2 | dict | Parameters.parameter[0].value.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;955.00000000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/HighBoundary/HighBoundaryDecimalExponent2 | model | Parameters.parameter[0].value.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;955.00000000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/HighBoundary/HighBoundaryDecimalExponent3 | dict | Parameters.parameter[1].value.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.00155000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/HighBoundary/HighBoundaryDecimalExponent3 | model | Parameters.parameter[1].value.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.00155000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/HighBoundary/HighBoundaryDecimalExponent4 | dict | Parameters.parameter[2].value.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-945&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimalExponent4 | model | Parameters.parameter[2].value.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-945&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimalExponent5 | dict | Parameters.parameter[3].value.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;155.0&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryDecimalExponent5 | model | Parameters.parameter[3].value.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;155.0&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryQuantity | dict | 1.587 &#x27;m&#x27;.highBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000 &#x27;m&#x27;&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryQuantity | model | 1.587 &#x27;m&#x27;.highBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000 &#x27;m&#x27;&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryTimeMillisecond | dict | @T10:30.highBoundary(9) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@T10:30:59.999&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/HighBoundary/HighBoundaryTimeMillisecond | model | @T10:30.highBoundary(9) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@T10:30:59.999&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDateMonth | dict | @2014.highBoundary(6) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-12&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDateMonth | model | @2014.highBoundary(6) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-12&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDateTimeMillisecond1 | dict | @2014-01-01T08.highBoundary(17) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:59.999-12:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDateTimeMillisecond1 | model | @2014-01-01T08.highBoundary(17) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:59.999-12:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDateTimeMillisecond2 | dict | @2014-01-01T08:05-05:00.highBoundary(17) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-01-01T08:05:59.999-05:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDateTimeMillisecond2 | model | @2014-01-01T08:05-05:00.highBoundary(17) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-01-01T08:05:59.999-05:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDateTimeMillisecond3 | dict | @2014-01-01T08.highBoundary(17) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:59.999-12:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDateTimeMillisecond3 | model | @2014-01-01T08.highBoundary(17) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:59.999-12:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal | dict | 1.587.highBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal | model | 1.587.highBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal1 | dict | 1.587.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal1 | model | 1.587.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal10 | dict | 1.highBoundary(5) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.50000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal10 | model | 1.highBoundary(5) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.50000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal11 | dict | 12.587.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal11 | model | 12.587.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal12 | dict | 12.500.highBoundary(4) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.5005&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal12 | model | 12.500.highBoundary(4) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.5005&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal13 | dict | 120.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal13 | model | 120.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal14 | dict | -120.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal14 | model | -120.highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal15 | dict | 0.0034.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal15 | model | 0.0034.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal16 | dict | -0.0034.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal16 | model | -0.0034.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal2 | dict | 1.587.highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.587500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal2 | model | 1.587.highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.587500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal3 | dict | 1.587.highBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal3 | model | 1.587.highBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal4 | dict | (-1.587).highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58650000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/HighBoundary/HighBoundaryDecimal4 | model | (-1.587).highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58650000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/HighBoundary/HighBoundaryDecimal5 | dict | (-1.587).highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal5 | model | (-1.587).highBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal6 | dict | (-1.587).highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.586500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal6 | model | (-1.587).highBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.586500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal7 | dict | 1.587.highBoundary(39) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal7 | model | 1.587.highBoundary(39) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal8 | dict | 1.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.50000000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/HighBoundary/HighBoundaryDecimal8 | model | 1.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.50000000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/HighBoundary/HighBoundaryDecimal9 | dict | 1.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;2&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimal9 | model | 1.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;2&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimalCarry1 | dict | 9.95.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;10.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimalCarry1 | model | 9.95.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;10.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimalCarry2 | dict | 0.996.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimalCarry2 | model | 0.996.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimalCarry3 | dict | 99.96.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;100.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimalCarry3 | model | 99.96.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;100.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimalCarry4 | dict | 9.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;10&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimalCarry4 | model | 9.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;10&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimalDefault | dict | 1.587.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/HighBoundary/HighBoundaryDecimalDefault | model | 1.587.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58750000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/HighBoundary/HighBoundaryDecimalExponent1 | dict | Parameters.parameter[0].value.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;955&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimalExponent1 | model | Parameters.parameter[0].value.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;955&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimalExponent2 | dict | Parameters.parameter[0].value.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;955.00000000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/HighBoundary/HighBoundaryDecimalExponent2 | model | Parameters.parameter[0].value.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;955.00000000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/HighBoundary/HighBoundaryDecimalExponent3 | dict | Parameters.parameter[1].value.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.00155000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/HighBoundary/HighBoundaryDecimalExponent3 | model | Parameters.parameter[1].value.highBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.00155000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/HighBoundary/HighBoundaryDecimalExponent4 | dict | Parameters.parameter[2].value.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-945&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimalExponent4 | model | Parameters.parameter[2].value.highBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-945&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimalExponent5 | dict | Parameters.parameter[3].value.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;155.0&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryDecimalExponent5 | model | Parameters.parameter[3].value.highBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;155.0&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryQuantity | dict | 1.587 &#x27;m&#x27;.highBoundary(8) | [{&quot;type&quot;: &quot;Quantity&quot;, &quot;value&quot;: &quot;1.58750000 &#x27;m&#x27;&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryQuantity | model | 1.587 &#x27;m&#x27;.highBoundary(8) | [{&quot;type&quot;: &quot;Quantity&quot;, &quot;value&quot;: &quot;1.58750000 &#x27;m&#x27;&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryTimeMillisecond | dict | @T10:30.highBoundary(9) | [{&quot;type&quot;: &quot;time&quot;, &quot;value&quot;: &quot;@T10:30:59.999&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/HighBoundary/HighBoundaryTimeMillisecond | model | @T10:30.highBoundary(9) | [{&quot;type&quot;: &quot;time&quot;, &quot;value&quot;: &quot;@T10:30:59.999&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: LowBoundary

## Summary

Investigate recorded FHIRPath failures in upstream group **LowBoundary**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/LowBoundary/LowBoundaryDateMonth | dict | @2014.lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDateMonth | model | @2014.lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDateTimeMillisecond1 | dict | @2014-01-01T08.lowBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:00.000+14:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDateTimeMillisecond1 | model | @2014-01-01T08.lowBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:00.000+14:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDateTimeMillisecond2 | dict | @2014-01-01T08:05+08:00.lowBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:05:00.000+08:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDateTimeMillisecond2 | model | @2014-01-01T08:05+08:00.lowBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:05:00.000+08:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDateTimeMillisecond3 | dict | @2014-01-01T08.lowBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDateTimeMillisecond3 | model | @2014-01-01T08.lowBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal1 | dict | 1.587.lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.586500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal1 | model | 1.587.lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.586500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal10 | dict | 12.587.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal10 | model | 12.587.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal11 | dict | 12.500.lowBoundary(4) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.4995&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal11 | model | 12.500.lowBoundary(4) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.4995&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal12 | dict | 120.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;119.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal12 | model | 120.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;119.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal13 | dict | (-120).lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal13 | model | (-120).lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal14 | dict | 0.0034.lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal14 | model | 0.0034.lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal15 | dict | (-0.0034).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal15 | model | (-0.0034).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal2 | dict | 1.587.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal2 | model | 1.587.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal3 | dict | 1.587.lowBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal3 | model | 1.587.lowBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal4 | dict | 1.587.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal4 | model | 1.587.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal5 | dict | 1.587.lowBoundary(32) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal5 | model | 1.587.lowBoundary(32) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal6 | dict | 1.587.lowBoundary(39) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal6 | model | 1.587.lowBoundary(39) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal7 | dict | 1.toDecimal().lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.50000000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/LowBoundary/LowBoundaryDecimal7 | model | 1.toDecimal().lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.50000000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/LowBoundary/LowBoundaryDecimal8 | dict | 1.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal8 | model | 1.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal9 | dict | 1.lowBoundary(5) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.50000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimal9 | model | 1.lowBoundary(5) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.50000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalBorrow1 | dict | 10.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;9&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalBorrow1 | model | 10.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;9&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalBorrow2 | dict | 100.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;99.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalBorrow2 | model | 100.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;99.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalCarry1 | dict | (-9.96).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-10.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalCarry1 | model | (-9.96).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-10.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalCarry2 | dict | (-99.96).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-100.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalCarry2 | model | (-99.96).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-100.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalCarry3 | dict | (-9).lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-10&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalCarry3 | model | (-9).lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-10&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalDefault | dict | 1.587.lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58650000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/LowBoundary/LowBoundaryDecimalDefault | model | 1.587.lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58650000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/LowBoundary/LowBoundaryDecimalExponent1 | dict | Parameters.parameter[0].value.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;945&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalExponent1 | model | Parameters.parameter[0].value.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;945&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalExponent2 | dict | Parameters.parameter[1].value.lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.00145000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/LowBoundary/LowBoundaryDecimalExponent2 | model | Parameters.parameter[1].value.lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.00145000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/LowBoundary/LowBoundaryDecimalExponent3 | dict | Parameters.parameter[2].value.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-955&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalExponent3 | model | Parameters.parameter[2].value.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-955&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalExponent4 | dict | Parameters.parameter[3].value.lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;145.0&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryDecimalExponent4 | model | Parameters.parameter[3].value.lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;145.0&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryNegDecimal1 | dict | (-1.587).lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.587500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryNegDecimal1 | model | (-1.587).lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.587500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryNegDecimal2 | dict | (-1.587).lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryNegDecimal2 | model | (-1.587).lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryNegDecimal3 | dict | (-1.587).lowBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryNegDecimal3 | model | (-1.587).lowBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryNegDecimal4 | dict | (-1.587).lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-2&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryNegDecimal4 | model | (-1.587).lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-2&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryNegDecimal5 | dict | (-1.587).lowBoundary(32) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryNegDecimal5 | model | (-1.587).lowBoundary(32) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryNegDecimalDefault | dict | (-1.587).lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58750000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/LowBoundary/LowBoundaryNegDecimalDefault | model | (-1.587).lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58750000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/LowBoundary/LowBoundaryQuantity | dict | 1.587 &#x27;cm&#x27;.lowBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58650000 &#x27;cm&#x27;&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryQuantity | model | 1.587 &#x27;cm&#x27;.lowBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58650000 &#x27;cm&#x27;&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryTimeMillisecond | dict | @T10:30.lowBoundary(9) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@T10:30:00.000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/LowBoundary/LowBoundaryTimeMillisecond | model | @T10:30.lowBoundary(9) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@T10:30:00.000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDateMonth | dict | @2014.lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDateMonth | model | @2014.lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDateTimeMillisecond1 | dict | @2014-01-01T08.lowBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:00.000+14:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDateTimeMillisecond1 | model | @2014-01-01T08.lowBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:00.000+14:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDateTimeMillisecond2 | dict | @2014-01-01T08:05+08:00.lowBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:05:00.000+08:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDateTimeMillisecond2 | model | @2014-01-01T08:05+08:00.lowBoundary(17) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01T08:05:00.000+08:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDateTimeMillisecond3 | dict | @2014-01-01T08.lowBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDateTimeMillisecond3 | model | @2014-01-01T08.lowBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@2014-01-01&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal1 | dict | 1.587.lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.586500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal1 | model | 1.587.lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.586500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal10 | dict | 12.587.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal10 | model | 12.587.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal11 | dict | 12.500.lowBoundary(4) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.4995&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal11 | model | 12.500.lowBoundary(4) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.4995&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal12 | dict | 120.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;119.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal12 | model | 120.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;119.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal13 | dict | (-120).lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal13 | model | (-120).lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal14 | dict | 0.0034.lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal14 | model | 0.0034.lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal15 | dict | (-0.0034).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal15 | model | (-0.0034).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal2 | dict | 1.587.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal2 | model | 1.587.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal3 | dict | 1.587.lowBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal3 | model | 1.587.lowBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal4 | dict | 1.587.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal4 | model | 1.587.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal5 | dict | 1.587.lowBoundary(32) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal5 | model | 1.587.lowBoundary(32) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal6 | dict | 1.587.lowBoundary(39) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal6 | model | 1.587.lowBoundary(39) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal7 | dict | 1.toDecimal().lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.50000000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/LowBoundary/LowBoundaryDecimal7 | model | 1.toDecimal().lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.50000000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/LowBoundary/LowBoundaryDecimal8 | dict | 1.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal8 | model | 1.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal9 | dict | 1.lowBoundary(5) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.50000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimal9 | model | 1.lowBoundary(5) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.50000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalBorrow1 | dict | 10.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;9&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalBorrow1 | model | 10.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;9&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalBorrow2 | dict | 100.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;99.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalBorrow2 | model | 100.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;99.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalCarry1 | dict | (-9.96).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-10.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalCarry1 | model | (-9.96).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-10.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalCarry2 | dict | (-99.96).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-100.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalCarry2 | model | (-99.96).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-100.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalCarry3 | dict | (-9).lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-10&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalCarry3 | model | (-9).lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-10&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalDefault | dict | 1.587.lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58650000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/LowBoundary/LowBoundaryDecimalDefault | model | 1.587.lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58650000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/LowBoundary/LowBoundaryDecimalExponent1 | dict | Parameters.parameter[0].value.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;945&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalExponent1 | model | Parameters.parameter[0].value.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;945&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalExponent2 | dict | Parameters.parameter[1].value.lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.00145000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/LowBoundary/LowBoundaryDecimalExponent2 | model | Parameters.parameter[1].value.lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.00145000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/LowBoundary/LowBoundaryDecimalExponent3 | dict | Parameters.parameter[2].value.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-955&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalExponent3 | model | Parameters.parameter[2].value.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-955&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalExponent4 | dict | Parameters.parameter[3].value.lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;145.0&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryDecimalExponent4 | model | Parameters.parameter[3].value.lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;145.0&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryNegDecimal1 | dict | (-1.587).lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.587500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryNegDecimal1 | model | (-1.587).lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.587500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryNegDecimal2 | dict | (-1.587).lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryNegDecimal2 | model | (-1.587).lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryNegDecimal3 | dict | (-1.587).lowBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryNegDecimal3 | model | (-1.587).lowBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryNegDecimal4 | dict | (-1.587).lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-2&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryNegDecimal4 | model | (-1.587).lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-2&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryNegDecimal5 | dict | (-1.587).lowBoundary(32) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryNegDecimal5 | model | (-1.587).lowBoundary(32) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryNegDecimalDefault | dict | (-1.587).lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58750000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/LowBoundary/LowBoundaryNegDecimalDefault | model | (-1.587).lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58750000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/LowBoundary/LowBoundaryQuantity | dict | 1.587 &#x27;cm&#x27;.lowBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58650000 &#x27;cm&#x27;&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryQuantity | model | 1.587 &#x27;cm&#x27;.lowBoundary(8) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58650000 &#x27;cm&#x27;&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryTimeMillisecond | dict | @T10:30.lowBoundary(9) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@T10:30:00.000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/LowBoundary/LowBoundaryTimeMillisecond | model | @T10:30.lowBoundary(9) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;@T10:30:00.000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDateMonth | dict | @2014.lowBoundary(6) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-01&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDateMonth | model | @2014.lowBoundary(6) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-01&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDateTimeMillisecond1 | dict | @2014-01-01T08.lowBoundary(17) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:00.000+14:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDateTimeMillisecond1 | model | @2014-01-01T08.lowBoundary(17) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-01-01T08:00:00.000+14:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDateTimeMillisecond2 | dict | @2014-01-01T08:05+08:00.lowBoundary(17) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-01-01T08:05:00.000+08:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDateTimeMillisecond2 | model | @2014-01-01T08:05+08:00.lowBoundary(17) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-01-01T08:05:00.000+08:00&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDateTimeMillisecond3 | dict | @2014-01-01T08.lowBoundary(8) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-01-01&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDateTimeMillisecond3 | model | @2014-01-01T08.lowBoundary(8) | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@2014-01-01&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal1 | dict | 1.587.lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.586500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal1 | model | 1.587.lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.586500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal10 | dict | 12.587.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal10 | model | 12.587.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal11 | dict | 12.500.lowBoundary(4) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.4995&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal11 | model | 12.500.lowBoundary(4) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;12.4995&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal12 | dict | 120.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;119.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal12 | model | 120.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;119.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal13 | dict | (-120).lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal13 | model | (-120).lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-120.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal14 | dict | 0.0034.lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal14 | model | 0.0034.lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal15 | dict | (-0.0034).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal15 | model | (-0.0034).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-0.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal2 | dict | 1.587.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal2 | model | 1.587.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal3 | dict | 1.587.lowBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal3 | model | 1.587.lowBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal4 | dict | 1.587.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal4 | model | 1.587.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal5 | dict | 1.587.lowBoundary(32) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal5 | model | 1.587.lowBoundary(32) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal6 | dict | 1.587.lowBoundary(39) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal6 | model | 1.587.lowBoundary(39) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal7 | dict | 1.toDecimal().lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.50000000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/LowBoundary/LowBoundaryDecimal7 | model | 1.toDecimal().lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.50000000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/LowBoundary/LowBoundaryDecimal8 | dict | 1.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal8 | model | 1.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal9 | dict | 1.lowBoundary(5) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.50000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimal9 | model | 1.lowBoundary(5) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.50000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalBorrow1 | dict | 10.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;9&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalBorrow1 | model | 10.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;9&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalBorrow2 | dict | 100.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;99.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalBorrow2 | model | 100.lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;99.50&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalCarry1 | dict | (-9.96).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-10.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalCarry1 | model | (-9.96).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-10.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalCarry2 | dict | (-99.96).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-100.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalCarry2 | model | (-99.96).lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-100.0&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalCarry3 | dict | (-9).lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-10&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalCarry3 | model | (-9).lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-10&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalDefault | dict | 1.587.lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58650000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/LowBoundary/LowBoundaryDecimalDefault | model | 1.587.lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.58650000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/LowBoundary/LowBoundaryDecimalExponent1 | dict | Parameters.parameter[0].value.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;945&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalExponent1 | model | Parameters.parameter[0].value.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;945&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalExponent2 | dict | Parameters.parameter[1].value.lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.00145000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/LowBoundary/LowBoundaryDecimalExponent2 | model | Parameters.parameter[1].value.lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;0.00145000&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/LowBoundary/LowBoundaryDecimalExponent3 | dict | Parameters.parameter[2].value.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-955&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalExponent3 | model | Parameters.parameter[2].value.lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-955&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalExponent4 | dict | Parameters.parameter[3].value.lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;145.0&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryDecimalExponent4 | model | Parameters.parameter[3].value.lowBoundary(1) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;145.0&quot;}] | null | parameters-example-decimals.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryNegDecimal1 | dict | (-1.587).lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.587500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryNegDecimal1 | model | (-1.587).lowBoundary(6) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.587500&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryNegDecimal2 | dict | (-1.587).lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryNegDecimal2 | model | (-1.587).lowBoundary(2) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.59&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryNegDecimal3 | dict | (-1.587).lowBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryNegDecimal3 | model | (-1.587).lowBoundary(-1) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryNegDecimal4 | dict | (-1.587).lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-2&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryNegDecimal4 | model | (-1.587).lowBoundary(0) | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-2&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryNegDecimal5 | dict | (-1.587).lowBoundary(32) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryNegDecimal5 | model | (-1.587).lowBoundary(32) | [] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryNegDecimalDefault | dict | (-1.587).lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58750000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/LowBoundary/LowBoundaryNegDecimalDefault | model | (-1.587).lowBoundary() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;-1.58750000&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/LowBoundary/LowBoundaryQuantity | dict | 1.587 &#x27;cm&#x27;.lowBoundary(8) | [{&quot;type&quot;: &quot;Quantity&quot;, &quot;value&quot;: &quot;1.58650000 &#x27;cm&#x27;&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryQuantity | model | 1.587 &#x27;cm&#x27;.lowBoundary(8) | [{&quot;type&quot;: &quot;Quantity&quot;, &quot;value&quot;: &quot;1.58650000 &#x27;cm&#x27;&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryTimeMillisecond | dict | @T10:30.lowBoundary(9) | [{&quot;type&quot;: &quot;time&quot;, &quot;value&quot;: &quot;@T10:30:00.000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/LowBoundary/LowBoundaryTimeMillisecond | model | @T10:30.lowBoundary(9) | [{&quot;type&quot;: &quot;time&quot;, &quot;value&quot;: &quot;@T10:30:00.000&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: Precision

## Summary

Investigate recorded FHIRPath failures in upstream group **Precision**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/Precision/PrecisionDateTimeMilliseconds | dict | @2014-01-05T10:30:00.000.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;17&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/Precision/PrecisionDateTimeMilliseconds | model | @2014-01-05T10:30:00.000.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;17&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/Precision/PrecisionDecimal | dict | 1.58700.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;5&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/Precision/PrecisionDecimal | model | 1.58700.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;5&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/Precision/PrecisionTimeMilliseconds | dict | @T10:30:00.000.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;9&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/Precision/PrecisionTimeMilliseconds | model | @T10:30:00.000.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;9&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/Precision/PrecisionTimeMinutes | dict | @T10:30.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;4&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/Precision/PrecisionTimeMinutes | model | @T10:30.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;4&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/Precision/PrecisionYear | dict | @2014.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;4&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/Precision/PrecisionYear | model | @2014.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;4&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/Precision/PrecisionDateTimeMilliseconds | dict | @2014-01-05T10:30:00.000.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;17&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/Precision/PrecisionDateTimeMilliseconds | model | @2014-01-05T10:30:00.000.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;17&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/Precision/PrecisionDecimal | dict | 1.58700.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;5&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/Precision/PrecisionDecimal | model | 1.58700.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;5&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/Precision/PrecisionTimeMilliseconds | dict | @T10:30:00.000.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;9&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/Precision/PrecisionTimeMilliseconds | model | @T10:30:00.000.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;9&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/Precision/PrecisionTimeMinutes | dict | @T10:30.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;4&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/Precision/PrecisionTimeMinutes | model | @T10:30.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;4&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/Precision/PrecisionYear | dict | @2014.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;4&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/Precision/PrecisionYear | model | @2014.precision() | [{&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;4&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/Precision/PrecisionDateTimeMilliseconds | dict | @2014-01-05T10:30:00.000.precision() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;17&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/Precision/PrecisionDateTimeMilliseconds | model | @2014-01-05T10:30:00.000.precision() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;17&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/Precision/PrecisionDecimal | dict | 1.58700.precision() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;5&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/Precision/PrecisionDecimal | model | 1.58700.precision() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;5&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/Precision/PrecisionEmpty | dict | {}.precision().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/Precision/PrecisionEmpty | model | {}.precision().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/Precision/PrecisionTimeMilliseconds | dict | @T10:30:00.000.precision() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;9&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/Precision/PrecisionTimeMilliseconds | model | @T10:30:00.000.precision() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;9&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/Precision/PrecisionTimeMinutes | dict | @T10:30.precision() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;4&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/Precision/PrecisionTimeMinutes | model | @T10:30.precision() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;4&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/Precision/PrecisionYear | dict | @2014.precision() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;4&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/Precision/PrecisionYear | model | @2014.precision() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;4&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: defineVariable

## Summary

Investigate recorded FHIRPath failures in upstream group **defineVariable**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R5 | R5/defineVariable/defineVariable1 | dict | defineVariable(&#x27;v1&#x27;, &#x27;value1&#x27;).select(%v1) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;value1&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable1 | model | defineVariable(&#x27;v1&#x27;, &#x27;value1&#x27;).select(%v1) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;value1&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable13 | dict | Patient.name.defineVariable(&#x27;n2&#x27;, skip(1).first()).defineVariable(&#x27;res&#x27;, %n2.given+%n2.given).select(%res) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;JimJim&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;JimJim&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;JimJim&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable13 | model | Patient.name.defineVariable(&#x27;n2&#x27;, skip(1).first()).defineVariable(&#x27;res&#x27;, %n2.given+%n2.given).select(%res) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;JimJim&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;JimJim&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;JimJim&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable14 | dict | Patient.name.defineVariable(&#x27;n1&#x27;, first()).select(%n1).exists() &#124; Patient.name.defineVariable(&#x27;n2&#x27;, skip(1).first()).defineVariable(&#x27;res&#x27;, %n2.given+%n2.given).select(%res) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;JimJim&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable14 | model | Patient.name.defineVariable(&#x27;n1&#x27;, first()).select(%n1).exists() &#124; Patient.name.defineVariable(&#x27;n2&#x27;, skip(1).first()).defineVariable(&#x27;res&#x27;, %n2.given+%n2.given).select(%res) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;JimJim&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable15 | dict | defineVariable(&#x27;root&#x27;, &#x27;r1-&#x27;).select(defineVariable(&#x27;v1&#x27;, &#x27;v1&#x27;).defineVariable(&#x27;v2&#x27;, &#x27;v2&#x27;).select(%v1 &#124; %v2)).select(%root &amp; $this) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;r1-v1&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;r1-v2&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable15 | model | defineVariable(&#x27;root&#x27;, &#x27;r1-&#x27;).select(defineVariable(&#x27;v1&#x27;, &#x27;v1&#x27;).defineVariable(&#x27;v2&#x27;, &#x27;v2&#x27;).select(%v1 &#124; %v2)).select(%root &amp; $this) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;r1-v1&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;r1-v2&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable19 | dict | defineVariable(defineVariable(&#x27;param&#x27;,&#x27;ppp&#x27;).select(%param), defineVariable(&#x27;param&#x27;,&#x27;value&#x27;).select(%param)).select(%ppp) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;value&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable19 | model | defineVariable(defineVariable(&#x27;param&#x27;,&#x27;ppp&#x27;).select(%param), defineVariable(&#x27;param&#x27;,&#x27;value&#x27;).select(%param)).select(%ppp) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;value&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable2 | dict | defineVariable(&#x27;n1&#x27;, name.first()).select(%n1.given) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable2 | model | defineVariable(&#x27;n1&#x27;, name.first()).select(%n1.given) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable3 | dict | defineVariable(&#x27;n1&#x27;, name.first()).select(%n1.given).first() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable3 | model | defineVariable(&#x27;n1&#x27;, name.first()).select(%n1.given).first() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable4 | dict | defineVariable(&#x27;n1&#x27;, name.first()).select(%n1.given) &#124; defineVariable(&#x27;n1&#x27;, name.skip(1).first()).select(%n1.given) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Jim&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable4 | model | defineVariable(&#x27;n1&#x27;, name.first()).select(%n1.given) &#124; defineVariable(&#x27;n1&#x27;, name.skip(1).first()).select(%n1.given) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Jim&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable5 | dict | defineVariable(&#x27;n1&#x27;, name.first()).where(active.not()) &#124; defineVariable(&#x27;n1&#x27;, name.skip(1).first()).select(%n1.given) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Jim&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable5 | model | defineVariable(&#x27;n1&#x27;, name.first()).where(active.not()) &#124; defineVariable(&#x27;n1&#x27;, name.skip(1).first()).select(%n1.given) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Jim&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable6 | dict | defineVariable(&#x27;n1&#x27;, name.first()).select(id &amp; &#x27;-&#x27; &amp; %n1.given.join(&#x27;&#124;&#x27;)) &#124; defineVariable(&#x27;n2&#x27;, name.skip(1).first()).select(%n2.given) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;example-Peter&#124;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Jim&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable6 | model | defineVariable(&#x27;n1&#x27;, name.first()).select(id &amp; &#x27;-&#x27; &amp; %n1.given.join(&#x27;&#124;&#x27;)) &#124; defineVariable(&#x27;n2&#x27;, name.skip(1).first()).select(%n2.given) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;example-Peter&#124;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Jim&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable7 | dict | defineVariable(&#x27;n1&#x27;, name.first()).active &#124; defineVariable(&#x27;n2&#x27;, name.skip(1).first()).select(%n2.given) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Jim&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable7 | model | defineVariable(&#x27;n1&#x27;, name.first()).active &#124; defineVariable(&#x27;n2&#x27;, name.skip(1).first()).select(%n2.given) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Jim&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable8 | dict | defineVariable(&#x27;v1&#x27;, &#x27;value1&#x27;).select(%v1).trace(&#x27;data&#x27;).defineVariable(&#x27;v2&#x27;, &#x27;value2&#x27;).select($this &amp; &#x27;:&#x27; &amp; %v1 &amp; &#x27;-&#x27; &amp; %v2) &#124; defineVariable(&#x27;v3&#x27;, &#x27;value3&#x27;).select(%v3) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;value1:value1-value2&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;value3&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/defineVariable8 | model | defineVariable(&#x27;v1&#x27;, &#x27;value1&#x27;).select(%v1).trace(&#x27;data&#x27;).defineVariable(&#x27;v2&#x27;, &#x27;value2&#x27;).select($this &amp; &#x27;:&#x27; &amp; %v1 &amp; &#x27;-&#x27; &amp; %v2) &#124; defineVariable(&#x27;v3&#x27;, &#x27;value3&#x27;).select(%v3) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;value1:value1-value2&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;value3&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/dvConceptMapExample | dict | group.select(<br>				defineVariable(&#x27;grp&#x27;)<br>				.element<br>				.select(<br>					defineVariable(&#x27;ele&#x27;)<br>					.target<br>					.select(%grp.source &amp; &#x27;&#124;&#x27; &amp; %ele.code &amp; &#x27; &#x27; &amp; relationship &amp; &#x27; &#x27; &amp; %grp.target &amp; &#x27;&#124;&#x27; &amp; code)<br>				)<br>			)<br>			.trace(&#x27;all&#x27;)<br>			.isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | conceptmap-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/dvConceptMapExample | model | group.select(<br>				defineVariable(&#x27;grp&#x27;)<br>				.element<br>				.select(<br>					defineVariable(&#x27;ele&#x27;)<br>					.target<br>					.select(%grp.source &amp; &#x27;&#124;&#x27; &amp; %ele.code &amp; &#x27; &#x27; &amp; relationship &amp; &#x27; &#x27; &amp; %grp.target &amp; &#x27;&#124;&#x27; &amp; code)<br>				)<br>			)<br>			.trace(&#x27;all&#x27;)<br>			.isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | conceptmap-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/dvParametersDontColide | dict | &#x27;aaa&#x27;.replace(defineVariable(&#x27;param&#x27;, &#x27;aaa&#x27;).select(%param), defineVariable(&#x27;param&#x27;,&#x27;bbb&#x27;).select(%param)) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;bbb&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/defineVariable/dvParametersDontColide | model | &#x27;aaa&#x27;.replace(defineVariable(&#x27;param&#x27;, &#x27;aaa&#x27;).select(%param), defineVariable(&#x27;param&#x27;,&#x27;bbb&#x27;).select(%param)) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;bbb&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: documentFunctions

## Summary

Investigate recorded FHIRPath failures in upstream group **documentFunctions**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/documentFunctions/testDocumentElement1 | dict | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entry(&#x27;http://snomed.info/sct&#x27;, &#x27;38341003&#x27;).id = &#x27;c1&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/documentFunctions/testDocumentElement1 | model | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entry(&#x27;http://snomed.info/sct&#x27;, &#x27;38341003&#x27;).id = &#x27;c1&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/documentFunctions/testDocumentElement2 | dict | Bundle.resources(&#x27;http://snomed.info/sct&#x27;, &#x27;871875004&#x27;).id = &#x27;i1&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/documentFunctions/testDocumentElement2 | model | Bundle.resources(&#x27;http://snomed.info/sct&#x27;, &#x27;871875004&#x27;).id = &#x27;i1&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/documentFunctions/testDocumentElement3 | dict | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entryIn(&#x27;http://hl7.org/fhir/ValueSet/data-absent-reason&#x27;).id = &#x27;c4&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/documentFunctions/testDocumentElement3 | model | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entryIn(&#x27;http://hl7.org/fhir/ValueSet/data-absent-reason&#x27;).id = &#x27;c4&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/documentFunctions/testDocumentElement4 | dict | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;10160-0&#x27;).entry(&#x27;http://snomed.info/sct&#x27;, &#x27;387207008&#x27;).id = &#x27;med2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/documentFunctions/testDocumentElement4 | model | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;10160-0&#x27;).entry(&#x27;http://snomed.info/sct&#x27;, &#x27;387207008&#x27;).id = &#x27;med2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/documentFunctions/testDocumentElement5 | dict | Bundle.entry.resource.ofType(Condition).where(id = &#x27;c5&#x27;).sameSubject() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/documentFunctions/testDocumentElement5 | model | Bundle.entry.resource.ofType(Condition).where(id = &#x27;c5&#x27;).sameSubject() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/documentFunctions/testDocumentElement6 | dict | Bundle.entry.resource.ofType(Observation).where(id = &#x27;o2&#x27;).sameSubject(%resource.entry.resource.ofType(Observation).where(id = &#x27;o3&#x27;)) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/documentFunctions/testDocumentElement6 | model | Bundle.entry.resource.ofType(Observation).where(id = &#x27;o2&#x27;).sameSubject(%resource.entry.resource.ofType(Observation).where(id = &#x27;o3&#x27;)) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/documentFunctions/testDocumentElement1 | dict | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entry(&#x27;http://snomed.info/sct&#x27;, &#x27;38341003&#x27;).id = &#x27;c1&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/documentFunctions/testDocumentElement1 | model | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entry(&#x27;http://snomed.info/sct&#x27;, &#x27;38341003&#x27;).id = &#x27;c1&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/documentFunctions/testDocumentElement2 | dict | Bundle.resources(&#x27;http://snomed.info/sct&#x27;, &#x27;871875004&#x27;).id = &#x27;i1&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/documentFunctions/testDocumentElement2 | model | Bundle.resources(&#x27;http://snomed.info/sct&#x27;, &#x27;871875004&#x27;).id = &#x27;i1&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/documentFunctions/testDocumentElement3 | dict | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entryIn(&#x27;http://hl7.org/fhir/ValueSet/data-absent-reason&#x27;).id = &#x27;c4&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/documentFunctions/testDocumentElement3 | model | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entryIn(&#x27;http://hl7.org/fhir/ValueSet/data-absent-reason&#x27;).id = &#x27;c4&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/documentFunctions/testDocumentElement4 | dict | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;10160-0&#x27;).entry(&#x27;http://snomed.info/sct&#x27;, &#x27;387207008&#x27;).id = &#x27;med2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/documentFunctions/testDocumentElement4 | model | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;10160-0&#x27;).entry(&#x27;http://snomed.info/sct&#x27;, &#x27;387207008&#x27;).id = &#x27;med2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/documentFunctions/testDocumentElement5 | dict | Bundle.entry.resource.ofType(Condition).where(id = &#x27;c5&#x27;).sameSubject() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/documentFunctions/testDocumentElement5 | model | Bundle.entry.resource.ofType(Condition).where(id = &#x27;c5&#x27;).sameSubject() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/documentFunctions/testDocumentElement6 | dict | Bundle.entry.resource.ofType(Observation).where(id = &#x27;o2&#x27;).sameSubject(%resource.entry.resource.ofType(Observation).where(id = &#x27;o3&#x27;)) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/documentFunctions/testDocumentElement6 | model | Bundle.entry.resource.ofType(Observation).where(id = &#x27;o2&#x27;).sameSubject(%resource.entry.resource.ofType(Observation).where(id = &#x27;o3&#x27;)) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/documentFunctions/testEntry12 | dict | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entry(&#x27;http://snomed.info/sct&#x27;) | [] | syntax | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testEntry12 | model | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entry(&#x27;http://snomed.info/sct&#x27;) | [] | syntax | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testEntryIn5 | dict | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entryIn(&#x27;http://example.org/fhir/ValueSet/not-a-value-set&#x27;) | [] | execution | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testEntryIn5 | model | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entryIn(&#x27;http://example.org/fhir/ValueSet/not-a-value-set&#x27;) | [] | execution | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testEntryIn6 | dict | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entryIn(&#x27;not a value set&#x27;) | [] | execution | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testEntryIn6 | model | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entryIn(&#x27;not a value set&#x27;) | [] | execution | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testHasCoding10 | dict | Bundle.entry.resource.ofType(Condition).code.hasCoding(&#x27;http://snomed.info/sct&#x27;) | [] | syntax | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testHasCoding10 | model | Bundle.entry.resource.ofType(Condition).code.hasCoding(&#x27;http://snomed.info/sct&#x27;) | [] | syntax | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testHasCoding11 | dict | Bundle.entry.resource.ofType(Patient).name.hasCoding(&#x27;http://snomed.info/sct&#x27;, &#x27;38341003&#x27;) | [] | semantic | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testHasCoding11 | model | Bundle.entry.resource.ofType(Patient).name.hasCoding(&#x27;http://snomed.info/sct&#x27;, &#x27;38341003&#x27;) | [] | semantic | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testResources7 | dict | Bundle.resources(&#x27;http://snomed.info/sct&#x27;, &#x27;38341003&#x27;, &#x27;condition&#x27;) | [] | execution | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testResources7 | model | Bundle.resources(&#x27;http://snomed.info/sct&#x27;, &#x27;38341003&#x27;, &#x27;condition&#x27;) | [] | execution | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testResourcesAbstract3 | dict | Bundle.resources(&#x27;http://snomed.info/sct&#x27;, &#x27;38341003&#x27;).nonsenseElement | [] | semantic | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testResourcesAbstract3 | model | Bundle.resources(&#x27;http://snomed.info/sct&#x27;, &#x27;38341003&#x27;).nonsenseElement | [] | semantic | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testResourcesIn3 | dict | Bundle.resourcesIn(&#x27;http://example.org/fhir/ValueSet/not-a-value-set&#x27;) | [] | execution | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testResourcesIn3 | model | Bundle.resourcesIn(&#x27;http://example.org/fhir/ValueSet/not-a-value-set&#x27;) | [] | execution | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testSameSubject16 | dict | Bundle.entry.resource.ofType(Condition).where(id = &#x27;c1&#x27;).sameSubject(%resource, %resource) | [] | syntax | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testSameSubject16 | model | Bundle.entry.resource.ofType(Condition).where(id = &#x27;c1&#x27;).sameSubject(%resource, %resource) | [] | syntax | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testSection11 | dict | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;, 2, 1) | [] | execution | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testSection11 | model | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;, 2, 1) | [] | execution | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testSection12 | dict | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;, 1, &#x27;many&#x27;) | [] | execution | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testSection12 | model | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;, 1, &#x27;many&#x27;) | [] | execution | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testSection13 | dict | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;, 1) | [] | syntax | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R4B | R4B/documentFunctions/testSection13 | model | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;, 1) | [] | syntax | bundle-document-ips.json | custom | [XPASS(strict)] FHIRPath suite mode &#x27;custom&#x27; requires optional host features |
| R5 | R5/documentFunctions/testDocumentElement1 | dict | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entry(&#x27;http://snomed.info/sct&#x27;, &#x27;38341003&#x27;).id = &#x27;c1&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/documentFunctions/testDocumentElement1 | model | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entry(&#x27;http://snomed.info/sct&#x27;, &#x27;38341003&#x27;).id = &#x27;c1&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/documentFunctions/testDocumentElement2 | dict | Bundle.resources(&#x27;http://snomed.info/sct&#x27;, &#x27;871875004&#x27;).id = &#x27;i1&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/documentFunctions/testDocumentElement2 | model | Bundle.resources(&#x27;http://snomed.info/sct&#x27;, &#x27;871875004&#x27;).id = &#x27;i1&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/documentFunctions/testDocumentElement3 | dict | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entryIn(&#x27;http://hl7.org/fhir/ValueSet/data-absent-reason&#x27;).id = &#x27;c4&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/documentFunctions/testDocumentElement3 | model | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;11450-4&#x27;).entryIn(&#x27;http://hl7.org/fhir/ValueSet/data-absent-reason&#x27;).id = &#x27;c4&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/documentFunctions/testDocumentElement4 | dict | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;10160-0&#x27;).entry(&#x27;http://snomed.info/sct&#x27;, &#x27;387207008&#x27;).id = &#x27;med2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/documentFunctions/testDocumentElement4 | model | Bundle.section(&#x27;http://loinc.org&#x27;, &#x27;10160-0&#x27;).entry(&#x27;http://snomed.info/sct&#x27;, &#x27;387207008&#x27;).id = &#x27;med2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/documentFunctions/testDocumentElement5 | dict | Bundle.entry.resource.ofType(Condition).where(id = &#x27;c5&#x27;).sameSubject() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/documentFunctions/testDocumentElement5 | model | Bundle.entry.resource.ofType(Condition).where(id = &#x27;c5&#x27;).sameSubject() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/documentFunctions/testDocumentElement6 | dict | Bundle.entry.resource.ofType(Observation).where(id = &#x27;o2&#x27;).sameSubject(%resource.entry.resource.ofType(Observation).where(id = &#x27;o3&#x27;)) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/documentFunctions/testDocumentElement6 | model | Bundle.entry.resource.ofType(Observation).where(id = &#x27;o2&#x27;).sameSubject(%resource.entry.resource.ofType(Observation).where(id = &#x27;o3&#x27;)) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | bundle-document-ips.json | element | fhircraft/fhir/resources/base/models.py:372: ValidationError |


---

# Investigate FHIRPath conformance failures: index-part

## Summary

Investigate recorded FHIRPath failures in upstream group **index-part**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/index-part/testIndex | dict | Patient.telecom.select(iif(value=&#x27;(03) 3410 5613&#x27;, $index, {} )) | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/index-part/testIndex | model | Patient.telecom.select(iif(value=&#x27;(03) 3410 5613&#x27;, $index, {} )) | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/index-part/testIndex | dict | Patient.telecom.select(iif(value=&#x27;(03) 3410 5613&#x27;, $index, {} )) | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/index-part/testIndex | model | Patient.telecom.select(iif(value=&#x27;(03) 3410 5613&#x27;, $index, {} )) | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/index-part/testIndex | dict | Patient.telecom.select(iif(value=&#x27;(03) 3410 5613&#x27;, $index, {} )) | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/index-part/testIndex | model | Patient.telecom.select(iif(value=&#x27;(03) 3410 5613&#x27;, $index, {} )) | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |


---

# Investigate FHIRPath conformance failures: isSemanticChecks

## Summary

Investigate recorded FHIRPath failures in upstream group **isSemanticChecks**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/isSemanticChecks/isEffectOnLogic1Base | dict | $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isEffectOnLogic1Base | model | $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isEffectOnLogic2 | dict | $this is dateTime implies $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/isSemanticChecks/isEffectOnLogic2 | model | $this is dateTime implies $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/isSemanticChecks/isEffectOnLogic2Base | dict | $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isEffectOnLogic2Base | model | $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isEffectOnLogic3 | dict | $this is dateTime implies $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/isSemanticChecks/isEffectOnLogic3 | model | $this is dateTime implies $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/isSemanticChecks/isEffectOnLogic3Base | dict | $this.toString().length() &gt; 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isEffectOnLogic3Base | model | $this.toString().length() &gt; 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardAnd | dict | $this is dateTime and $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/isSemanticChecks/isGuardAnd | model | $this is dateTime and $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/isSemanticChecks/isGuardAndBad | dict | $this is Period and $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardAndBad | model | $this is Period and $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardAs | dict | ($this as dateTime).toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardAs | model | ($this as dateTime).toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardFnImpliesBad | dict | $this.is(Period) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardFnImpliesBad | model | $this.is(Period) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardIifBad | dict | iif($this is Period, $this.toString().length() &gt;= 10, true) | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardIifBad | model | iif($this is Period, $this.toString().length() &gt;= 10, true) | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardIifElse | dict | iif($this is Period, true, $this.toString().length() &gt;= 10) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardIifElse | model | iif($this is Period, true, $this.toString().length() &gt;= 10) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardImpliesBad | dict | $this is Period implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardImpliesBad | model | $this is Period implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardNotImplies | dict | ($this is Period).not() implies $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardNotImplies | model | ($this is Period).not() implies $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardNotImpliesBad | dict | ($this is Period).not() implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardNotImpliesBad | model | ($this is Period).not() implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardOfType | dict | $this.ofType(dateTime).toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardOfType | model | $this.ofType(dateTime).toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardOr | dict | $this is Period or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardOr | model | $this is Period or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardOr2 | dict | $this is Period or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardOr2 | model | $this is Period or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardOrBad | dict | $this is Period or $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardOrBad | model | $this is Period or $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardOrBoth | dict | $this is Period or $this is Timing or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardOrBoth | model | $this is Period or $this is Timing or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardOrFnTypesImpliesBad | dict | ($this.is(dateTime) or $this.is(Period)) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardOrFnTypesImpliesBad | model | ($this.is(dateTime) or $this.is(Period)) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardOrInnerImplies | dict | $this is Period or (%resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardOrInnerImplies | model | $this is Period or (%resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardOrInnerImpliesBad | dict | $this is Period or (%resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10) | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardOrInnerImpliesBad | model | $this is Period or (%resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10) | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardOrOtherImpliesBad | dict | ($this is dateTime or %resource.status = &#x27;final&#x27;) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardOrOtherImpliesBad | model | ($this is dateTime or %resource.status = &#x27;final&#x27;) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardOrOtherImpliesNoParensBad | dict | $this is dateTime or %resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardOrOtherImpliesNoParensBad | model | $this is dateTime or %resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardOrTypesImpliesBad | dict | ($this is dateTime or $this is Period) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardOrTypesImpliesBad | model | ($this is dateTime or $this is Period) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardOtherExpressionBad | dict | $this.start is dateTime implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardOtherExpressionBad | model | $this.start is dateTime implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardSupertypeBad | dict | $this is Element implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardSupertypeBad | model | $this is Element implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardXorBad | dict | $this is dateTime xor $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardXorBad | model | $this is dateTime xor $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/isSemanticChecks/isGuardXorBad2 | dict | $this is dateTime xor $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/isSemanticChecks/isGuardXorBad2 | model | $this is dateTime xor $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isEffectOnLogic1Base | dict | $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isEffectOnLogic1Base | model | $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isEffectOnLogic2 | dict | $this is dateTime implies $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/isSemanticChecks/isEffectOnLogic2 | model | $this is dateTime implies $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/isSemanticChecks/isEffectOnLogic2Base | dict | $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isEffectOnLogic2Base | model | $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isEffectOnLogic3 | dict | $this is dateTime implies $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/isSemanticChecks/isEffectOnLogic3 | model | $this is dateTime implies $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/isSemanticChecks/isEffectOnLogic3Base | dict | $this.toString().length() &gt; 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isEffectOnLogic3Base | model | $this.toString().length() &gt; 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardAnd | dict | $this is dateTime and $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardAnd | model | $this is dateTime and $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardAndBad | dict | $this is Period and $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardAndBad | model | $this is Period and $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardAs | dict | ($this as dateTime).toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardAs | model | ($this as dateTime).toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardFnImpliesBad | dict | $this.is(Period) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardFnImpliesBad | model | $this.is(Period) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardIifBad | dict | iif($this is Period, $this.toString().length() &gt;= 10, true) | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardIifBad | model | iif($this is Period, $this.toString().length() &gt;= 10, true) | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardIifElse | dict | iif($this is Period, true, $this.toString().length() &gt;= 10) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardIifElse | model | iif($this is Period, true, $this.toString().length() &gt;= 10) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardImpliesBad | dict | $this is Period implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardImpliesBad | model | $this is Period implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardNotImplies | dict | ($this is Period).not() implies $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardNotImplies | model | ($this is Period).not() implies $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardNotImpliesBad | dict | ($this is Period).not() implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardNotImpliesBad | model | ($this is Period).not() implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardOfType | dict | $this.ofType(dateTime).toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardOfType | model | $this.ofType(dateTime).toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardOr | dict | $this is Period or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardOr | model | $this is Period or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardOr2 | dict | $this is Period or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardOr2 | model | $this is Period or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardOrBad | dict | $this is Period or $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardOrBad | model | $this is Period or $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardOrBoth | dict | $this is Period or $this is Timing or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardOrBoth | model | $this is Period or $this is Timing or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardOrFnTypesImpliesBad | dict | ($this.is(dateTime) or $this.is(Period)) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardOrFnTypesImpliesBad | model | ($this.is(dateTime) or $this.is(Period)) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardOrInnerImplies | dict | $this is Period or (%resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardOrInnerImplies | model | $this is Period or (%resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardOrInnerImpliesBad | dict | $this is Period or (%resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10) | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardOrInnerImpliesBad | model | $this is Period or (%resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10) | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardOrOtherImpliesBad | dict | ($this is dateTime or %resource.status = &#x27;final&#x27;) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardOrOtherImpliesBad | model | ($this is dateTime or %resource.status = &#x27;final&#x27;) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardOrOtherImpliesNoParensBad | dict | $this is dateTime or %resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardOrOtherImpliesNoParensBad | model | $this is dateTime or %resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardOrTypesImpliesBad | dict | ($this is dateTime or $this is Period) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardOrTypesImpliesBad | model | ($this is dateTime or $this is Period) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardOtherExpressionBad | dict | $this.start is dateTime implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardOtherExpressionBad | model | $this.start is dateTime implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardSupertypeBad | dict | $this is Element implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardSupertypeBad | model | $this is Element implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardXorBad | dict | $this is dateTime xor $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardXorBad | model | $this is dateTime xor $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/isSemanticChecks/isGuardXorBad2 | dict | $this is dateTime xor $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/isSemanticChecks/isGuardXorBad2 | model | $this is dateTime xor $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isEffectOnLogic1Base | dict | $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isEffectOnLogic1Base | model | $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isEffectOnLogic2 | dict | $this is dateTime implies $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/isSemanticChecks/isEffectOnLogic2 | model | $this is dateTime implies $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/isSemanticChecks/isEffectOnLogic2Base | dict | $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isEffectOnLogic2Base | model | $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isEffectOnLogic3 | dict | $this is dateTime implies $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/isSemanticChecks/isEffectOnLogic3 | model | $this is dateTime implies $this.toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/isSemanticChecks/isEffectOnLogic3Base | dict | $this.toString().length() &gt; 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isEffectOnLogic3Base | model | $this.toString().length() &gt; 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardAnd | dict | $this is dateTime and $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/isSemanticChecks/isGuardAnd | model | $this is dateTime and $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/isSemanticChecks/isGuardAndBad | dict | $this is Period and $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardAndBad | model | $this is Period and $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardAs | dict | ($this as dateTime).toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardAs | model | ($this as dateTime).toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardFnImpliesBad | dict | $this.is(Period) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardFnImpliesBad | model | $this.is(Period) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardIifBad | dict | iif($this is Period, $this.toString().length() &gt;= 10, true) | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardIifBad | model | iif($this is Period, $this.toString().length() &gt;= 10, true) | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardIifElse | dict | iif($this is Period, true, $this.toString().length() &gt;= 10) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardIifElse | model | iif($this is Period, true, $this.toString().length() &gt;= 10) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardImpliesBad | dict | $this is Period implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardImpliesBad | model | $this is Period implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardNotImplies | dict | ($this is Period).not() implies $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardNotImplies | model | ($this is Period).not() implies $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardNotImpliesBad | dict | ($this is Period).not() implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardNotImpliesBad | model | ($this is Period).not() implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardOfType | dict | $this.ofType(dateTime).toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardOfType | model | $this.ofType(dateTime).toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardOr | dict | $this is Period or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardOr | model | $this is Period or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardOr2 | dict | $this is Period or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardOr2 | model | $this is Period or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardOrBad | dict | $this is Period or $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardOrBad | model | $this is Period or $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardOrBoth | dict | $this is Period or $this is Timing or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardOrBoth | model | $this is Period or $this is Timing or $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardOrFnTypesImpliesBad | dict | ($this.is(dateTime) or $this.is(Period)) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardOrFnTypesImpliesBad | model | ($this.is(dateTime) or $this.is(Period)) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardOrInnerImplies | dict | $this is Period or (%resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardOrInnerImplies | model | $this is Period or (%resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardOrInnerImpliesBad | dict | $this is Period or (%resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10) | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardOrInnerImpliesBad | model | $this is Period or (%resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10) | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardOrOtherImpliesBad | dict | ($this is dateTime or %resource.status = &#x27;final&#x27;) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardOrOtherImpliesBad | model | ($this is dateTime or %resource.status = &#x27;final&#x27;) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardOrOtherImpliesNoParensBad | dict | $this is dateTime or %resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardOrOtherImpliesNoParensBad | model | $this is dateTime or %resource.status = &#x27;final&#x27; implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardOrTypesImpliesBad | dict | ($this is dateTime or $this is Period) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardOrTypesImpliesBad | model | ($this is dateTime or $this is Period) implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardOtherExpressionBad | dict | $this.start is dateTime implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardOtherExpressionBad | model | $this.start is dateTime implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardSupertypeBad | dict | $this is Element implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardSupertypeBad | model | $this is Element implies $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardXorBad | dict | $this is dateTime xor $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardXorBad | model | $this is dateTime xor $this.toString().length() &gt;= 10 | [] | semantic | observation-example.xml | semantic | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/isSemanticChecks/isGuardXorBad2 | dict | $this is dateTime xor $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/isSemanticChecks/isGuardXorBad2 | model | $this is dateTime xor $this.toString().length() &gt;= 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | semantic | tests/conformance/suites/fhirpath.py:223: AssertionError |


---

# Investigate FHIRPath conformance failures: miscEngineTests

## Summary

Investigate recorded FHIRPath failures in upstream group **miscEngineTests**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/miscEngineTests/testContainedId | dict | contained.id | [{&quot;type&quot;: &quot;id&quot;, &quot;value&quot;: &quot;1&quot;}] | null | patient-container-example.json | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/miscEngineTests/testContainedId | model | contained.id | [{&quot;type&quot;: &quot;id&quot;, &quot;value&quot;: &quot;1&quot;}] | null | patient-container-example.json | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/miscEngineTests/testPrimitiveExtensions | dict | Patient.name.given.select($this.hasValue()) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}, {&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-name-extensions.json | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/miscEngineTests/testContainedId | dict | contained.id | [{&quot;type&quot;: &quot;id&quot;, &quot;value&quot;: &quot;1&quot;}] | null | patient-container-example.json | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/miscEngineTests/testContainedId | model | contained.id | [{&quot;type&quot;: &quot;id&quot;, &quot;value&quot;: &quot;1&quot;}] | null | patient-container-example.json | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/miscEngineTests/testMultipleResolve | dict | composition.exists() <br>			implies <br>			(<br>				composition.resolve().section.entry.reference.where(resolve() is Observation)<br>				.where($this in (%resource.result.reference &#124; %resource.result.reference.resolve().hasMember.reference)).exists()<br>			) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | diagnosticreport-eric.json | element | fhircraft/fhir/path/engine/collection.py:117: FHIRPathRuntimeError |
| R5 | R5/miscEngineTests/testMultipleResolve | model | composition.exists() <br>			implies <br>			(<br>				composition.resolve().section.entry.reference.where(resolve() is Observation)<br>				.where($this in (%resource.result.reference &#124; %resource.result.reference.resolve().hasMember.reference)).exists()<br>			) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | diagnosticreport-eric.json | element | fhircraft/fhir/path/engine/collection.py:117: FHIRPathRuntimeError |
| R5 | R5/miscEngineTests/testPrimitiveExtensions | dict | Patient.name.given.select($this.hasValue()) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}, {&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-name-extensions.json | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/miscEngineTests/testPrimitiveExtensionsElement | dict | Patient.name.given.select($this.hasValue()) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}, {&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-name-extensions.json | element | tests/conformance/suites/fhirpath.py:223: AssertionError |


---

# Investigate FHIRPath conformance failures: period

## Summary

Investigate recorded FHIRPath failures in upstream group **period**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/period/testPeriodInvariantOld | dict | Patient.identifier.period.all(start.hasValue().not() or end.hasValue().not() or (start &lt;= end)) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example-period.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/period/testPeriodInvariantOld | model | Patient.identifier.period.all(start.hasValue().not() or end.hasValue().not() or (start &lt;= end)) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example-period.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/period/testPeriodInvariantOld | dict | Patient.identifier.period.all(start.hasValue().not() or end.hasValue().not() or (start &lt;= end)) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example-period.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/period/testPeriodInvariantOld | model | Patient.identifier.period.all(start.hasValue().not() or end.hasValue().not() or (start &lt;= end)) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example-period.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/period/testPeriodInvariantOld | dict | Patient.identifier.period.all(start.hasValue().not() or end.hasValue().not() or (start &lt;= end)) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example-period.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/period/testPeriodInvariantOld | model | Patient.identifier.period.all(start.hasValue().not() or end.hasValue().not() or (start &lt;= end)) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example-period.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: polymorphics

## Summary

Investigate recorded FHIRPath failures in upstream group **polymorphics**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/polymorphics/testPolymorphicsA | dict | Observation.value.exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/polymorphics/testPolymorphicsB | dict | Observation.valueQuantity.exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | semantic | observation-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/polymorphics/testPolymorphicsB | model | Observation.valueQuantity.exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | semantic | observation-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/polymorphics/testPolymorphicsA | dict | Observation.value.exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/polymorphics/testPolymorphicsB | dict | Observation.valueQuantity.exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | semantic | observation-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/polymorphics/testPolymorphicsB | model | Observation.valueQuantity.exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | semantic | observation-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/polymorphics/testPolymorphicsA | dict | Observation.value.exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/polymorphics/testPolymorphicsB | dict | Observation.valueQuantity.exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | semantic | observation-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/polymorphics/testPolymorphicsB | model | Observation.valueQuantity.exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | semantic | observation-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |


---

# Investigate FHIRPath conformance failures: primitivesWithoutValue

## Summary

Investigate recorded FHIRPath failures in upstream group **primitivesWithoutValue**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R5 | R5/primitivesWithoutValue/testNoValueComparison | model | Patient.name.given.first() &lt; &#x27;x&#x27; | [] | null | patient-name-extensions.json | null | fhircraft/fhir/resources/base/primitives.py:143: TypeError |
| R5 | R5/primitivesWithoutValue/testNoValueExists | dict | Patient.name.given.first().exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-name-extensions.json | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/primitivesWithoutValue/testNoValueExistsElement | dict | Patient.name.given.first().exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-name-extensions.json | element | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/primitivesWithoutValue/testNoValueInvariant | model | Patient.name.given.first().exists() and Patient.name.given.first().length() = 1 | [] | null | patient-name-extensions.json | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/primitivesWithoutValue/testNoValueInvariantElement | model | Patient.name.given.first().exists() and Patient.name.given.first().length() = 1 | [] | null | patient-name-extensions.json | element | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/primitivesWithoutValue/testNoValueLength | model | Patient.name.given.first().length() | [] | null | patient-name-extensions.json | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/primitivesWithoutValue/testNoValueLengthElement | model | Patient.name.given.first().length() | [] | null | patient-name-extensions.json | element | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/primitivesWithoutValue/testNoValueSubstring | model | Patient.name.given.first().substring(0, 1) | [] | null | patient-name-extensions.json | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/primitivesWithoutValue/testNoValueToChars | model | Patient.name.given.first().toChars() | [] | null | patient-name-extensions.json | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/primitivesWithoutValue/testNoValueUpper | model | Patient.name.given.first().upper() | [] | null | patient-name-extensions.json | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testAbs

## Summary

Investigate recorded FHIRPath failures in upstream group **testAbs**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testAbs/testAbs3 | dict | (-5.5 &#x27;mg&#x27;).abs() = 5.5 &#x27;mg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testAbs/testAbs3 | model | (-5.5 &#x27;mg&#x27;).abs() = 5.5 &#x27;mg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testAbs/testAbs3 | dict | (-5.5 &#x27;mg&#x27;).abs() = 5.5 &#x27;mg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testAbs/testAbs3 | model | (-5.5 &#x27;mg&#x27;).abs() = 5.5 &#x27;mg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testAbs/testAbs3 | dict | (-5.5 &#x27;mg&#x27;).abs() = 5.5 &#x27;mg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testAbs/testAbs3 | model | (-5.5 &#x27;mg&#x27;).abs() = 5.5 &#x27;mg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testAbs/testAbsEmpty | dict | {}.abs().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testAbs/testAbsEmpty | model | {}.abs().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testBasics

## Summary

Investigate recorded FHIRPath failures in upstream group **testBasics**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testBasics/testEscapedIdentifierUnicode | dict | Patient.`\u006eame`.given.first() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testBasics/testEscapedIdentifierUnicode | model | Patient.`\u006eame`.given.first() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testBasics/testSimpleBackTick1 | dict | `Patient`.name.`given` | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Jim&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testBasics/testSimpleBackTick1 | model | `Patient`.name.`given` | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Jim&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testBasics/testSimpleFail | dict | name.given1 | [] | semantic | patient-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testBasics/testSimpleFail | model | name.given1 | [] | semantic | patient-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testBasics/testEscapedIdentifierUnicode | dict | Patient.`\u006eame`.given.first() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testBasics/testEscapedIdentifierUnicode | model | Patient.`\u006eame`.given.first() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testBasics/testSimpleBackTick1 | dict | `Patient`.name.`given` | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Jim&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testBasics/testSimpleBackTick1 | model | `Patient`.name.`given` | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Jim&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testBasics/testSimpleFail | dict | name.given1 | [] | semantic | patient-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testBasics/testSimpleFail | model | name.given1 | [] | semantic | patient-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testBasics/testEscapedIdentifierUnicode | dict | Patient.`\u006eame`.given.first() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testBasics/testEscapedIdentifierUnicode | model | Patient.`\u006eame`.given.first() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testBasics/testSimpleBackTick1 | dict | `Patient`.name.`given` | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Jim&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testBasics/testSimpleBackTick1 | model | `Patient`.name.`given` | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Jim&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testBasics/testSimpleFail | dict | name.given1 | [] | semantic | patient-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testBasics/testSimpleFail | model | name.given1 | [] | semantic | patient-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |


---

# Investigate FHIRPath conformance failures: testBooleanImplies

## Summary

Investigate recorded FHIRPath failures in upstream group **testBooleanImplies**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testBooleanImplies/testBooleanImplies3 | dict | (true implies {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanImplies/testBooleanImplies3 | model | (true implies {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanImplies/testBooleanImplies8 | dict | ({} implies false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanImplies/testBooleanImplies8 | model | ({} implies false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanImplies/testBooleanImplies9 | dict | ({} implies {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanImplies/testBooleanImplies9 | model | ({} implies {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanImplies/testBooleanImplies3 | dict | (true implies {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanImplies/testBooleanImplies3 | model | (true implies {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanImplies/testBooleanImplies8 | dict | ({} implies false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanImplies/testBooleanImplies8 | model | ({} implies false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanImplies/testBooleanImplies9 | dict | ({} implies {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanImplies/testBooleanImplies9 | model | ({} implies {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanImplies/testBooleanImplies3 | dict | (true implies {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanImplies/testBooleanImplies3 | model | (true implies {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanImplies/testBooleanImplies8 | dict | ({} implies false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanImplies/testBooleanImplies8 | model | ({} implies false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanImplies/testBooleanImplies9 | dict | ({} implies {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanImplies/testBooleanImplies9 | model | ({} implies {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testBooleanLogicAnd

## Summary

Investigate recorded FHIRPath failures in upstream group **testBooleanLogicAnd**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testBooleanLogicAnd/testBooleanLogicAnd3 | dict | (true and {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicAnd/testBooleanLogicAnd3 | model | (true and {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicAnd/testBooleanLogicAnd7 | dict | ({} and true).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicAnd/testBooleanLogicAnd7 | model | ({} and true).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicAnd/testBooleanLogicAnd9 | dict | ({} and {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicAnd/testBooleanLogicAnd9 | model | ({} and {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicAnd/testBooleanLogicAnd3 | dict | (true and {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicAnd/testBooleanLogicAnd3 | model | (true and {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicAnd/testBooleanLogicAnd7 | dict | ({} and true).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicAnd/testBooleanLogicAnd7 | model | ({} and true).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicAnd/testBooleanLogicAnd9 | dict | ({} and {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicAnd/testBooleanLogicAnd9 | model | ({} and {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicAnd/testBooleanLogicAnd3 | dict | (true and {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicAnd/testBooleanLogicAnd3 | model | (true and {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicAnd/testBooleanLogicAnd7 | dict | ({} and true).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicAnd/testBooleanLogicAnd7 | model | ({} and true).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicAnd/testBooleanLogicAnd9 | dict | ({} and {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicAnd/testBooleanLogicAnd9 | model | ({} and {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testBooleanLogicOr

## Summary

Investigate recorded FHIRPath failures in upstream group **testBooleanLogicOr**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testBooleanLogicOr/testBooleanLogicOr6 | dict | (false or {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicOr/testBooleanLogicOr6 | model | (false or {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicOr/testBooleanLogicOr8 | dict | ({} or false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicOr/testBooleanLogicOr8 | model | ({} or false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicOr/testBooleanLogicOr9 | dict | ({} or {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicOr/testBooleanLogicOr9 | model | ({} or {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicOr/testBooleanLogicOr6 | dict | (false or {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicOr/testBooleanLogicOr6 | model | (false or {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicOr/testBooleanLogicOr8 | dict | ({} or false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicOr/testBooleanLogicOr8 | model | ({} or false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicOr/testBooleanLogicOr9 | dict | ({} or {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicOr/testBooleanLogicOr9 | model | ({} or {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicOr/testBooleanLogicOr6 | dict | (false or {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicOr/testBooleanLogicOr6 | model | (false or {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicOr/testBooleanLogicOr8 | dict | ({} or false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicOr/testBooleanLogicOr8 | model | ({} or false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicOr/testBooleanLogicOr9 | dict | ({} or {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicOr/testBooleanLogicOr9 | model | ({} or {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testBooleanLogicXOr

## Summary

Investigate recorded FHIRPath failures in upstream group **testBooleanLogicXOr**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testBooleanLogicXOr/testBooleanLogicXOr3 | dict | (true xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicXOr/testBooleanLogicXOr3 | model | (true xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicXOr/testBooleanLogicXOr6 | dict | (false xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicXOr/testBooleanLogicXOr6 | model | (false xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicXOr/testBooleanLogicXOr7 | dict | ({} xor true).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicXOr/testBooleanLogicXOr7 | model | ({} xor true).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicXOr/testBooleanLogicXOr8 | dict | ({} xor false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicXOr/testBooleanLogicXOr8 | model | ({} xor false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicXOr/testBooleanLogicXOr9 | dict | ({} xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testBooleanLogicXOr/testBooleanLogicXOr9 | model | ({} xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicXOr/testBooleanLogicXOr3 | dict | (true xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicXOr/testBooleanLogicXOr3 | model | (true xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicXOr/testBooleanLogicXOr6 | dict | (false xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicXOr/testBooleanLogicXOr6 | model | (false xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicXOr/testBooleanLogicXOr7 | dict | ({} xor true).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicXOr/testBooleanLogicXOr7 | model | ({} xor true).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicXOr/testBooleanLogicXOr8 | dict | ({} xor false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicXOr/testBooleanLogicXOr8 | model | ({} xor false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicXOr/testBooleanLogicXOr9 | dict | ({} xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testBooleanLogicXOr/testBooleanLogicXOr9 | model | ({} xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicXOr/testBooleanLogicXOr3 | dict | (true xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicXOr/testBooleanLogicXOr3 | model | (true xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicXOr/testBooleanLogicXOr6 | dict | (false xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicXOr/testBooleanLogicXOr6 | model | (false xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicXOr/testBooleanLogicXOr7 | dict | ({} xor true).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicXOr/testBooleanLogicXOr7 | model | ({} xor true).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicXOr/testBooleanLogicXOr8 | dict | ({} xor false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicXOr/testBooleanLogicXOr8 | model | ({} xor false).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicXOr/testBooleanLogicXOr9 | dict | ({} xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testBooleanLogicXOr/testBooleanLogicXOr9 | model | ({} xor {}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testCeiling

## Summary

Investigate recorded FHIRPath failures in upstream group **testCeiling**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R5 | R5/testCeiling/testCeilingEmpty | dict | {}.ceiling().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testCeiling/testCeilingEmpty | model | {}.ceiling().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testCollectionBoolean

## Summary

Investigate recorded FHIRPath failures in upstream group **testCollectionBoolean**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testCollectionBoolean/testCollectionBoolean1 | dict | iif(1 &#124; 2 &#124; 3, true, false) | [] | semantic | patient-example.xml | null | fhircraft/fhir/path/collection.py:135: ValueError |
| R4 | R4/testCollectionBoolean/testCollectionBoolean1 | model | iif(1 &#124; 2 &#124; 3, true, false) | [] | semantic | patient-example.xml | null | fhircraft/fhir/path/collection.py:135: ValueError |
| R4 | R4/testCollectionBoolean/testCollectionBoolean4 | dict | iif({} &#124; true, true, false) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/collection.py:135: ValueError |
| R4 | R4/testCollectionBoolean/testCollectionBoolean4 | model | iif({} &#124; true, true, false) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/collection.py:135: ValueError |
| R4B | R4B/testCollectionBoolean/testCollectionBoolean1 | dict | iif(1 &#124; 2 &#124; 3, true, false) | [] | semantic | patient-example.xml | null | fhircraft/fhir/path/collection.py:135: ValueError |
| R4B | R4B/testCollectionBoolean/testCollectionBoolean1 | model | iif(1 &#124; 2 &#124; 3, true, false) | [] | semantic | patient-example.xml | null | fhircraft/fhir/path/collection.py:135: ValueError |
| R4B | R4B/testCollectionBoolean/testCollectionBoolean4 | dict | iif({} &#124; true, true, false) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/collection.py:135: ValueError |
| R4B | R4B/testCollectionBoolean/testCollectionBoolean4 | model | iif({} &#124; true, true, false) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/collection.py:135: ValueError |
| R5 | R5/testCollectionBoolean/testCollectionBoolean1 | dict | iif(1 &#124; 2 &#124; 3, true, false) | [] | semantic | patient-example.xml | null | fhircraft/fhir/path/collection.py:135: ValueError |
| R5 | R5/testCollectionBoolean/testCollectionBoolean1 | model | iif(1 &#124; 2 &#124; 3, true, false) | [] | semantic | patient-example.xml | null | fhircraft/fhir/path/collection.py:135: ValueError |
| R5 | R5/testCollectionBoolean/testCollectionBoolean4 | dict | iif({} &#124; true, true, false) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/collection.py:135: ValueError |
| R5 | R5/testCollectionBoolean/testCollectionBoolean4 | model | iif({} &#124; true, true, false) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/collection.py:135: ValueError |


---

# Investigate FHIRPath conformance failures: testCombine()

## Summary

Investigate recorded FHIRPath failures in upstream group **testCombine()**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testCombine()/testCombine1 | dict | concept.code.combine($this.descendants().concept.code).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | codesystem-example.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testCombine()/testCombine1 | model | concept.code.combine($this.descendants().concept.code).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | codesystem-example.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testCombine()/testCombine2 | dict | name.given.combine(name.family).exclude(&#x27;Jim&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Chalmers&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Windsor&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testCombine()/testCombine2 | model | name.given.combine(name.family).exclude(&#x27;Jim&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Chalmers&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Windsor&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testCombine()/testCombine3 | dict | name.given.combine($this.name.family).exclude(&#x27;Jim&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Chalmers&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Windsor&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testCombine()/testCombine3 | model | name.given.combine($this.name.family).exclude(&#x27;Jim&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Chalmers&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Windsor&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testCombine()/testCombine1 | dict | concept.code.combine($this.descendants().concept.code).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | codesystem-example.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testCombine()/testCombine1 | model | concept.code.combine($this.descendants().concept.code).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | codesystem-example.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testCombine()/testCombine2 | dict | name.given.combine(name.family).exclude(&#x27;Jim&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Chalmers&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Windsor&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testCombine()/testCombine2 | model | name.given.combine(name.family).exclude(&#x27;Jim&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Chalmers&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Windsor&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testCombine()/testCombine3 | dict | name.given.combine($this.name.family).exclude(&#x27;Jim&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Chalmers&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Windsor&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testCombine()/testCombine3 | model | name.given.combine($this.name.family).exclude(&#x27;Jim&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Chalmers&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Windsor&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testCombine()/testCombine1 | dict | concept.code.combine($this.descendants().concept.code).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | codesystem-example.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testCombine()/testCombine1 | model | concept.code.combine($this.descendants().concept.code).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | codesystem-example.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testCombine()/testCombine2 | dict | name.given.combine(name.family).exclude(&#x27;Jim&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Chalmers&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Windsor&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testCombine()/testCombine2 | model | name.given.combine(name.family).exclude(&#x27;Jim&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Chalmers&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Windsor&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testCombine()/testCombine3 | dict | name.given.combine($this.name.family).exclude(&#x27;Jim&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Chalmers&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Windsor&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testCombine()/testCombine3 | model | name.given.combine($this.name.family).exclude(&#x27;Jim&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;James&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Chalmers&quot;}, {&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Windsor&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |


---

# Investigate FHIRPath conformance failures: testConformsTo

## Summary

Investigate recorded FHIRPath failures in upstream group **testConformsTo**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testConformsTo/testConformsTo3 | dict | conformsTo(&#x27;http://trash&#x27;) | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testConformsTo/testConformsTo3 | model | conformsTo(&#x27;http://trash&#x27;) | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testConformsTo/testConformsTo3 | dict | conformsTo(&#x27;http://trash&#x27;) | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testConformsTo/testConformsTo3 | model | conformsTo(&#x27;http://trash&#x27;) | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testConformsTo/testConformsTo3 | dict | conformsTo(&#x27;http://trash&#x27;) | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testConformsTo/testConformsTo3 | model | conformsTo(&#x27;http://trash&#x27;) | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |


---

# Investigate FHIRPath conformance failures: testContainsCollection

## Summary

Investigate recorded FHIRPath failures in upstream group **testContainsCollection**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R5 | R5/testContainsCollection/testContainsCollectionEmptyDateTime | dict | {} contains @2023-01-01 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testContainsCollection/testContainsCollectionEmptyDateTime | model | {} contains @2023-01-01 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |


---

# Investigate FHIRPath conformance failures: testContainsString

## Summary

Investigate recorded FHIRPath failures in upstream group **testContainsString**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testContainsString/testContainsString8 | dict | {}.contains(&#x27;a&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testContainsString/testContainsString8 | model | {}.contains(&#x27;a&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testContainsString/testContainsString9 | dict | {}.contains(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testContainsString/testContainsString9 | model | {}.contains(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testContainsString/testContainsString8 | dict | {}.contains(&#x27;a&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testContainsString/testContainsString8 | model | {}.contains(&#x27;a&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testContainsString/testContainsString9 | dict | {}.contains(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testContainsString/testContainsString9 | model | {}.contains(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testContainsString/testContainsString10a | dict | &#x27;123456789&#x27;.contains(length().toString()) | [] | semantic | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testContainsString/testContainsString10a | model | &#x27;123456789&#x27;.contains(length().toString()) | [] | semantic | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testContainsString/testContainsString8 | dict | {}.contains(&#x27;a&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testContainsString/testContainsString8 | model | {}.contains(&#x27;a&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testContainsString/testContainsString9 | dict | {}.contains(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testContainsString/testContainsString9 | model | {}.contains(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testDistinct

## Summary

Investigate recorded FHIRPath failures in upstream group **testDistinct**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R5 | R5/testDistinct/testDistinct11 | dict | CodeSystem.url.combine(&#x27;http://hl7.org/fhir/CodeSystem/example&#x27;).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | codesystem-example.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testDistinct/testDistinct11 | model | CodeSystem.url.combine(&#x27;http://hl7.org/fhir/CodeSystem/example&#x27;).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | codesystem-example.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testDistinct/testDistinct17 | dict | @T10:00:00.combine(@T11:00:00).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/existence.py:423: TypeError |
| R5 | R5/testDistinct/testDistinct17 | model | @T10:00:00.combine(@T11:00:00).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/existence.py:423: TypeError |
| R5 | R5/testDistinct/testDistinct18 | dict | @T10:00:00.combine(@T10:00:00).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/existence.py:423: TypeError |
| R5 | R5/testDistinct/testDistinct18 | model | @T10:00:00.combine(@T10:00:00).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/existence.py:423: TypeError |
| R5 | R5/testDistinct/testDistinct19 | dict | 1.combine(&#x27;a&#x27;).combine(true).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testDistinct/testDistinct19 | model | 1.combine(&#x27;a&#x27;).combine(true).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testDistinct/testDistinct26 | dict | @2020-01-01.combine(@2020-01-02).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/existence.py:423: TypeError |
| R5 | R5/testDistinct/testDistinct26 | model | @2020-01-01.combine(@2020-01-02).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/existence.py:423: TypeError |
| R5 | R5/testDistinct/testDistinct27 | dict | @2020-01-01.combine(@2020-01-01).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/existence.py:423: TypeError |
| R5 | R5/testDistinct/testDistinct27 | model | @2020-01-01.combine(@2020-01-01).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/existence.py:423: TypeError |
| R5 | R5/testDistinct/testDistinct28 | dict | @2020-01-01T10:00:00+10:00.combine(@2020-01-01T00:00:00Z).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testDistinct/testDistinct28 | model | @2020-01-01T10:00:00+10:00.combine(@2020-01-01T00:00:00Z).isDistinct() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testDistinct/testDistinct29 | dict | @2020.combine(@2020-01-01).isDistinct() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/existence.py:423: TypeError |
| R5 | R5/testDistinct/testDistinct29 | model | @2020.combine(@2020-01-01).isDistinct() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/existence.py:423: TypeError |
| R5 | R5/testDistinct/testDistinct32 | dict | 1.combine(2).combine(1).combine(3).distinct() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}, {&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;1&quot;}, {&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;3&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testDistinct/testDistinct32 | model | 1.combine(2).combine(1).combine(3).distinct() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}, {&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;1&quot;}, {&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;3&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testDistinct/testDistinct33 | dict | 1.combine(2).combine(1.0).distinct() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}, {&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.0&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testDistinct/testDistinct33 | model | 1.combine(2).combine(1.0).distinct() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}, {&quot;type&quot;: &quot;decimal&quot;, &quot;value&quot;: &quot;1.0&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testDistinct/testDistinct35 | dict | @2020-01-01.combine(@2020-01-02).combine(@2020-01-01).distinct() | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@2020-01-02&quot;}, {&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@2020-01-01&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/existence.py:399: TypeError |
| R5 | R5/testDistinct/testDistinct35 | model | @2020-01-01.combine(@2020-01-02).combine(@2020-01-01).distinct() | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@2020-01-02&quot;}, {&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@2020-01-01&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/existence.py:399: TypeError |
| R5 | R5/testDistinct/testDistinct36 | dict | @2020.combine(@2020-01-01).distinct() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/existence.py:399: TypeError |
| R5 | R5/testDistinct/testDistinct36 | model | @2020.combine(@2020-01-01).distinct() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/existence.py:399: TypeError |


---

# Investigate FHIRPath conformance failures: testDiv

## Summary

Investigate recorded FHIRPath failures in upstream group **testDiv**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R5 | R5/testDiv/testDiv6 | dict | -5.5 div 2 = -2 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testDiv/testDiv6 | model | -5.5 div 2 = -2 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testDiv/testDivEmpty1 | dict | 1 div {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testDiv/testDivEmpty1 | model | 1 div {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testDiv/testDivEmpty2 | dict | {} div 1 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testDiv/testDivEmpty2 | model | {} div 1 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testDiv/testDivEmpty3 | dict | {} div {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testDiv/testDivEmpty3 | model | {} div {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testDivide

## Summary

Investigate recorded FHIRPath failures in upstream group **testDivide**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R5 | R5/testDivide/testDivideEmpty1 | dict | 1 / {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testDivide/testDivideEmpty1 | model | 1 / {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testDivide/testDivideEmpty2 | dict | {} / 1 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testDivide/testDivideEmpty2 | model | {} / 1 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testDivide/testDivideEmpty3 | dict | {} / {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testDivide/testDivideEmpty3 | model | {} / {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testDollar

## Summary

Investigate recorded FHIRPath failures in upstream group **testDollar**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testDollar/testDollarOrderNotAllowed | dict | Patient.children().skip(1) | [] | semantic | patient-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testDollar/testDollarOrderNotAllowed | model | Patient.children().skip(1) | [] | semantic | patient-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testDollar/testDollarOrderNotAllowed | dict | Patient.children().skip(1) | [] | semantic | patient-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testDollar/testDollarOrderNotAllowed | model | Patient.children().skip(1) | [] | semantic | patient-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testDollar/testDollarOrderNotAllowed | dict | Patient.children().skip(1) | [] | semantic | patient-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testDollar/testDollarOrderNotAllowed | model | Patient.children().skip(1) | [] | semantic | patient-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |


---

# Investigate FHIRPath conformance failures: testEncodeDecode

## Summary

Investigate recorded FHIRPath failures in upstream group **testEncodeDecode**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testEncodeDecode/testDecodeBase64A | dict | &#x27;dGVzdA==&#x27;.decode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEncodeDecode/testDecodeBase64A | model | &#x27;dGVzdA==&#x27;.decode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEncodeDecode/testDecodeBase64B | dict | &#x27;c3ViamVjdHM/X2Q=&#x27;.decode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;subjects?_d&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEncodeDecode/testDecodeBase64B | model | &#x27;c3ViamVjdHM/X2Q=&#x27;.decode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;subjects?_d&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEncodeDecode/testDecodeHex | dict | &#x27;74657374&#x27;.decode(&#x27;hex&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEncodeDecode/testDecodeHex | model | &#x27;74657374&#x27;.decode(&#x27;hex&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEncodeDecode/testDecodeUrlBase64 | dict | &#x27;c3ViamVjdHM_X2Q=&#x27;.decode(&#x27;urlbase64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;subjects?_d&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEncodeDecode/testDecodeUrlBase64 | model | &#x27;c3ViamVjdHM_X2Q=&#x27;.decode(&#x27;urlbase64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;subjects?_d&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEncodeDecode/testEncodeBase64A | dict | &#x27;test&#x27;.encode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;dGVzdA==&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEncodeDecode/testEncodeBase64A | model | &#x27;test&#x27;.encode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;dGVzdA==&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEncodeDecode/testEncodeBase64B | dict | &#x27;subjects?_d&#x27;.encode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;c3ViamVjdHM/X2Q=&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEncodeDecode/testEncodeBase64B | model | &#x27;subjects?_d&#x27;.encode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;c3ViamVjdHM/X2Q=&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEncodeDecode/testEncodeHex | dict | &#x27;test&#x27;.encode(&#x27;hex&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;74657374&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEncodeDecode/testEncodeHex | model | &#x27;test&#x27;.encode(&#x27;hex&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;74657374&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEncodeDecode/testEncodeUrlBase64 | dict | &#x27;subjects?_d&#x27;.encode(&#x27;urlbase64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;c3ViamVjdHM_X2Q=&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEncodeDecode/testEncodeUrlBase64 | model | &#x27;subjects?_d&#x27;.encode(&#x27;urlbase64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;c3ViamVjdHM_X2Q=&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testDecodeBase64A | dict | &#x27;dGVzdA==&#x27;.decode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testDecodeBase64A | model | &#x27;dGVzdA==&#x27;.decode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testDecodeBase64B | dict | &#x27;c3ViamVjdHM/X2Q=&#x27;.decode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;subjects?_d&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testDecodeBase64B | model | &#x27;c3ViamVjdHM/X2Q=&#x27;.decode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;subjects?_d&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testDecodeHex | dict | &#x27;74657374&#x27;.decode(&#x27;hex&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testDecodeHex | model | &#x27;74657374&#x27;.decode(&#x27;hex&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testDecodeUrlBase64 | dict | &#x27;c3ViamVjdHM_X2Q=&#x27;.decode(&#x27;urlbase64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;subjects?_d&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testDecodeUrlBase64 | model | &#x27;c3ViamVjdHM_X2Q=&#x27;.decode(&#x27;urlbase64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;subjects?_d&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testEncodeBase64A | dict | &#x27;test&#x27;.encode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;dGVzdA==&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testEncodeBase64A | model | &#x27;test&#x27;.encode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;dGVzdA==&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testEncodeBase64B | dict | &#x27;subjects?_d&#x27;.encode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;c3ViamVjdHM/X2Q=&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testEncodeBase64B | model | &#x27;subjects?_d&#x27;.encode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;c3ViamVjdHM/X2Q=&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testEncodeHex | dict | &#x27;test&#x27;.encode(&#x27;hex&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;74657374&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testEncodeHex | model | &#x27;test&#x27;.encode(&#x27;hex&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;74657374&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testEncodeUrlBase64 | dict | &#x27;subjects?_d&#x27;.encode(&#x27;urlbase64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;c3ViamVjdHM_X2Q=&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEncodeDecode/testEncodeUrlBase64 | model | &#x27;subjects?_d&#x27;.encode(&#x27;urlbase64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;c3ViamVjdHM_X2Q=&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testDecodeBase64A | dict | &#x27;dGVzdA==&#x27;.decode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testDecodeBase64A | model | &#x27;dGVzdA==&#x27;.decode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testDecodeBase64B | dict | &#x27;c3ViamVjdHM/X2Q=&#x27;.decode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;subjects?_d&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testDecodeBase64B | model | &#x27;c3ViamVjdHM/X2Q=&#x27;.decode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;subjects?_d&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testDecodeHex | dict | &#x27;74657374&#x27;.decode(&#x27;hex&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testDecodeHex | model | &#x27;74657374&#x27;.decode(&#x27;hex&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testDecodeUrlBase64 | dict | &#x27;c3ViamVjdHM_X2Q=&#x27;.decode(&#x27;urlbase64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;subjects?_d&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testDecodeUrlBase64 | model | &#x27;c3ViamVjdHM_X2Q=&#x27;.decode(&#x27;urlbase64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;subjects?_d&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testEncodeBase64A | dict | &#x27;test&#x27;.encode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;dGVzdA==&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testEncodeBase64A | model | &#x27;test&#x27;.encode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;dGVzdA==&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testEncodeBase64B | dict | &#x27;subjects?_d&#x27;.encode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;c3ViamVjdHM/X2Q=&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testEncodeBase64B | model | &#x27;subjects?_d&#x27;.encode(&#x27;base64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;c3ViamVjdHM/X2Q=&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testEncodeHex | dict | &#x27;test&#x27;.encode(&#x27;hex&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;74657374&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testEncodeHex | model | &#x27;test&#x27;.encode(&#x27;hex&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;74657374&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testEncodeUrlBase64 | dict | &#x27;subjects?_d&#x27;.encode(&#x27;urlbase64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;c3ViamVjdHM_X2Q=&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEncodeDecode/testEncodeUrlBase64 | model | &#x27;subjects?_d&#x27;.encode(&#x27;urlbase64&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;c3ViamVjdHM_X2Q=&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testEndsWith

## Summary

Investigate recorded FHIRPath failures in upstream group **testEndsWith**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testEndsWith/testEndsWith8 | dict | {}.endsWith(&#x27;1&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEndsWith/testEndsWith8 | model | {}.endsWith(&#x27;1&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEndsWith/testEndsWith9 | dict | {}.endsWith(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEndsWith/testEndsWith9 | model | {}.endsWith(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEndsWith/testEndsWith8 | dict | {}.endsWith(&#x27;1&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEndsWith/testEndsWith8 | model | {}.endsWith(&#x27;1&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEndsWith/testEndsWith9 | dict | {}.endsWith(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEndsWith/testEndsWith9 | model | {}.endsWith(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEndsWith/testEndsWith10a | dict | &#x27;123456789&#x27;.endsWith(length().toString()) | [] | semantic | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testEndsWith/testEndsWith10a | model | &#x27;123456789&#x27;.endsWith(length().toString()) | [] | semantic | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testEndsWith/testEndsWith8 | dict | {}.endsWith(&#x27;1&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEndsWith/testEndsWith8 | model | {}.endsWith(&#x27;1&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEndsWith/testEndsWith9 | dict | {}.endsWith(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEndsWith/testEndsWith9 | model | {}.endsWith(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testEquality

## Summary

Investigate recorded FHIRPath failures in upstream group **testEquality**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testEquality/testEquality19 | dict | @2012-04-15 = @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4 | R4/testEquality/testEquality19 | model | @2012-04-15 = @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4 | R4/testEquality/testEquality21 | dict | @2012-04-15T15:30:31 = @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEquality/testEquality21 | model | @2012-04-15T15:30:31 = @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEquality/testEquality22 | dict | @2012-04-15T15:30:31 = @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEquality/testEquality22 | model | @2012-04-15T15:30:31 = @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEquality/testEquality23 | dict | @2012-04-15T15:00:00Z = @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEquality/testEquality23 | model | @2012-04-15T15:00:00Z = @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEquality/testEquality24 | dict | @2012-04-15T15:00:00+02:00 = @2012-04-15T16:00:00+03:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEquality/testEquality24 | model | @2012-04-15T15:00:00+02:00 = @2012-04-15T16:00:00+03:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEquality/testEquality26 | model | name.take(2) = name.take(2).first() &#124; name.take(2).last() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testEquality/testEquality27 | dict | name.take(2) = name.take(2).last() &#124; name.take(2).first() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testEquality/testEquality28 | dict | Observation.value = 185 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testEquality/testEquality28 | model | Observation.value = 185 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testEquality/testEquality40 | dict | @2015-02-04T10:00-05:00 = @2015-02-04T10:00-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEquality/testEquality40 | model | @2015-02-04T10:00-05:00 = @2015-02-04T10:00-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEquality/testEquality19 | dict | @2012-04-15 = @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4B | R4B/testEquality/testEquality19 | model | @2012-04-15 = @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4B | R4B/testEquality/testEquality21 | dict | @2012-04-15T15:30:31 = @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEquality/testEquality21 | model | @2012-04-15T15:30:31 = @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEquality/testEquality22 | dict | @2012-04-15T15:30:31 = @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEquality/testEquality22 | model | @2012-04-15T15:30:31 = @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEquality/testEquality23 | dict | @2012-04-15T15:00:00Z = @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEquality/testEquality23 | model | @2012-04-15T15:00:00Z = @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEquality/testEquality24 | dict | @2012-04-15T15:00:00+02:00 = @2012-04-15T16:00:00+03:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEquality/testEquality24 | model | @2012-04-15T15:00:00+02:00 = @2012-04-15T16:00:00+03:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEquality/testEquality26 | model | name.take(2) = name.take(2).first() &#124; name.take(2).last() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testEquality/testEquality27 | dict | name.take(2) = name.take(2).last() &#124; name.take(2).first() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testEquality/testEquality28 | dict | Observation.value = 185 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testEquality/testEquality28 | model | Observation.value = 185 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testEquality/testEquality40 | dict | @2015-02-04T10:00-05:00 = @2015-02-04T10:00-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEquality/testEquality40 | model | @2015-02-04T10:00-05:00 = @2015-02-04T10:00-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEquality/testEquality19 | dict | @2012-04-15 = @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testEquality/testEquality19 | model | @2012-04-15 = @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testEquality/testEquality21 | dict | @2012-04-15T15:30:31 = @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEquality/testEquality21 | model | @2012-04-15T15:30:31 = @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEquality/testEquality22 | dict | @2012-04-15T15:30:31 = @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEquality/testEquality22 | model | @2012-04-15T15:30:31 = @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEquality/testEquality23 | dict | @2012-04-15T15:00:00Z = @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEquality/testEquality23 | model | @2012-04-15T15:00:00Z = @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEquality/testEquality24 | dict | @2012-04-15T15:00:00+02:00 = @2012-04-15T16:00:00+03:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEquality/testEquality24 | model | @2012-04-15T15:00:00+02:00 = @2012-04-15T16:00:00+03:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEquality/testEquality26 | model | name.take(2) = name.take(2).first() &#124; name.take(2).last() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testEquality/testEquality27 | dict | name.take(2) = name.take(2).last() &#124; name.take(2).first() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testEquality/testEquality28 | dict | Observation.value = 185 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testEquality/testEquality28 | model | Observation.value = 185 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testEquality/testEquality40 | dict | @2015-02-04T10:00-05:00 = @2015-02-04T10:00-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEquality/testEquality40 | model | @2015-02-04T10:00-05:00 = @2015-02-04T10:00-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testEquivalent

## Summary

Investigate recorded FHIRPath failures in upstream group **testEquivalent**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testEquivalent/testEquivalent13 | dict | 0.0 ~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testEquivalent/testEquivalent13 | model | 0.0 ~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testEquivalent/testEquivalent17 | dict | @2012-04-15T15:30:31 ~ @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEquivalent/testEquivalent17 | model | @2012-04-15T15:30:31 ~ @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEquivalent/testEquivalent18 | dict | @2012-04-15T15:30:31 ~ @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEquivalent/testEquivalent18 | model | @2012-04-15T15:30:31 ~ @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEquivalent/testEquivalent22 | dict | Observation.value ~ 185 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testEquivalent/testEquivalent22 | model | Observation.value ~ 185 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testEquivalent/testEquivalent28 | dict | 1 &#x27;x&#x27; ~ 1 year | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | .pyenv/lib/python3.12/site-packages/pint/facets/plain/registry.py:678: UndefinedUnitError |
| R4 | R4/testEquivalent/testEquivalent28 | model | 1 &#x27;x&#x27; ~ 1 year | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | .pyenv/lib/python3.12/site-packages/pint/facets/plain/registry.py:678: UndefinedUnitError |
| R4 | R4/testEquivalent/testEquivalent29 | dict | 1 year ~ 1 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4 | R4/testEquivalent/testEquivalent29 | model | 1 year ~ 1 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4B | R4B/testEquivalent/testEquivalent13 | dict | 0.0 ~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testEquivalent/testEquivalent13 | model | 0.0 ~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testEquivalent/testEquivalent17 | dict | @2012-04-15T15:30:31 ~ @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEquivalent/testEquivalent17 | model | @2012-04-15T15:30:31 ~ @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEquivalent/testEquivalent18 | dict | @2012-04-15T15:30:31 ~ @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEquivalent/testEquivalent18 | model | @2012-04-15T15:30:31 ~ @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEquivalent/testEquivalent22 | dict | Observation.value ~ 185 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testEquivalent/testEquivalent22 | model | Observation.value ~ 185 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testEquivalent/testEquivalent28 | dict | 1 &#x27;x&#x27; ~ 1 year | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | .pyenv/lib/python3.12/site-packages/pint/facets/plain/registry.py:678: UndefinedUnitError |
| R4B | R4B/testEquivalent/testEquivalent28 | model | 1 &#x27;x&#x27; ~ 1 year | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | .pyenv/lib/python3.12/site-packages/pint/facets/plain/registry.py:678: UndefinedUnitError |
| R4B | R4B/testEquivalent/testEquivalent29 | dict | 1 year ~ 1 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4B | R4B/testEquivalent/testEquivalent29 | model | 1 year ~ 1 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R5 | R5/testEquivalent/testEquivalent13 | dict | 0.0 ~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testEquivalent/testEquivalent13 | model | 0.0 ~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testEquivalent/testEquivalent17 | dict | @2012-04-15T15:30:31 ~ @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEquivalent/testEquivalent17 | model | @2012-04-15T15:30:31 ~ @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEquivalent/testEquivalent18 | dict | @2012-04-15T15:30:31 ~ @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEquivalent/testEquivalent18 | model | @2012-04-15T15:30:31 ~ @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEquivalent/testEquivalent22 | dict | Observation.value ~ 185 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testEquivalent/testEquivalent22 | model | Observation.value ~ 185 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testEquivalent/testEquivalent29 | dict | 1 &#x27;x&#x27; ~ 1 year | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | .pyenv/lib/python3.12/site-packages/pint/facets/plain/registry.py:678: UndefinedUnitError |
| R5 | R5/testEquivalent/testEquivalent29 | model | 1 &#x27;x&#x27; ~ 1 year | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | .pyenv/lib/python3.12/site-packages/pint/facets/plain/registry.py:678: UndefinedUnitError |
| R5 | R5/testEquivalent/testEquivalent30 | dict | 1 year ~ 1 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R5 | R5/testEquivalent/testEquivalent30 | model | 1 year ~ 1 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |


---

# Investigate FHIRPath conformance failures: testEscapeUnescape

## Summary

Investigate recorded FHIRPath failures in upstream group **testEscapeUnescape**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testEscapeUnescape/testEscapeHtml | dict | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;html&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;&amp;quot;1&amp;lt;2&amp;quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEscapeUnescape/testEscapeHtml | model | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;html&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;&amp;quot;1&amp;lt;2&amp;quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEscapeUnescape/testEscapeJson | dict | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\\\&quot;1&lt;2\\\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEscapeUnescape/testEscapeJson | model | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\\\&quot;1&lt;2\\\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEscapeUnescape/testUnescapeHtml | dict | &#x27;&amp;quot;1&amp;lt;2&amp;quot;&#x27;.unescape(&#x27;html&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEscapeUnescape/testUnescapeHtml | model | &#x27;&amp;quot;1&amp;lt;2&amp;quot;&#x27;.unescape(&#x27;html&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEscapeUnescape/testUnescapeJson | dict | &#x27;\&quot;1&lt;2\&quot;&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEscapeUnescape/testUnescapeJson | model | &#x27;\&quot;1&lt;2\&quot;&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEscapeUnescape/testUnescapeJson2 | dict | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;json&#x27;).unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEscapeUnescape/testUnescapeJson2 | model | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;json&#x27;).unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEscapeUnescape/testUnescapeJson3 | dict | &#x27;\\u0041B&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;AB&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEscapeUnescape/testUnescapeJson3 | model | &#x27;\\u0041B&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;AB&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEscapeUnescape/testUnescapeJson4 | dict | &#x27;\\&quot;1&lt;2\\&quot;&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testEscapeUnescape/testUnescapeJson4 | model | &#x27;\\&quot;1&lt;2\\&quot;&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEscapeUnescape/testEscapeHtml | dict | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;html&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;&amp;quot;1&amp;lt;2&amp;quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEscapeUnescape/testEscapeHtml | model | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;html&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;&amp;quot;1&amp;lt;2&amp;quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEscapeUnescape/testEscapeJson | dict | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\\\&quot;1&lt;2\\\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEscapeUnescape/testEscapeJson | model | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\\\&quot;1&lt;2\\\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEscapeUnescape/testUnescapeHtml | dict | &#x27;&amp;quot;1&amp;lt;2&amp;quot;&#x27;.unescape(&#x27;html&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEscapeUnescape/testUnescapeHtml | model | &#x27;&amp;quot;1&amp;lt;2&amp;quot;&#x27;.unescape(&#x27;html&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEscapeUnescape/testUnescapeJson | dict | &#x27;\&quot;1&lt;2\&quot;&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEscapeUnescape/testUnescapeJson | model | &#x27;\&quot;1&lt;2\&quot;&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEscapeUnescape/testUnescapeJson2 | dict | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;json&#x27;).unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEscapeUnescape/testUnescapeJson2 | model | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;json&#x27;).unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEscapeUnescape/testUnescapeJson3 | dict | &#x27;\\u0041B&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;AB&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEscapeUnescape/testUnescapeJson3 | model | &#x27;\\u0041B&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;AB&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEscapeUnescape/testUnescapeJson4 | dict | &#x27;\\&quot;1&lt;2\\&quot;&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testEscapeUnescape/testUnescapeJson4 | model | &#x27;\\&quot;1&lt;2\\&quot;&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEscapeUnescape/testEscapeHtml | dict | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;html&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;&amp;quot;1&amp;lt;2&amp;quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEscapeUnescape/testEscapeHtml | model | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;html&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;&amp;quot;1&amp;lt;2&amp;quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEscapeUnescape/testEscapeJson | dict | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\\\&quot;1&lt;2\\\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEscapeUnescape/testEscapeJson | model | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\\\&quot;1&lt;2\\\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEscapeUnescape/testUnescapeHtml | dict | &#x27;&amp;quot;1&amp;lt;2&amp;quot;&#x27;.unescape(&#x27;html&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEscapeUnescape/testUnescapeHtml | model | &#x27;&amp;quot;1&amp;lt;2&amp;quot;&#x27;.unescape(&#x27;html&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEscapeUnescape/testUnescapeJson | dict | &#x27;\&quot;1&lt;2\&quot;&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEscapeUnescape/testUnescapeJson | model | &#x27;\&quot;1&lt;2\&quot;&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEscapeUnescape/testUnescapeJson2 | dict | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;json&#x27;).unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEscapeUnescape/testUnescapeJson2 | model | &#x27;&quot;1&lt;2&quot;&#x27;.escape(&#x27;json&#x27;).unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEscapeUnescape/testUnescapeJson3 | dict | &#x27;\\u0041B&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;AB&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEscapeUnescape/testUnescapeJson3 | model | &#x27;\\u0041B&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;AB&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEscapeUnescape/testUnescapeJson4 | dict | &#x27;\\&quot;1&lt;2\\&quot;&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testEscapeUnescape/testUnescapeJson4 | model | &#x27;\\&quot;1&lt;2\\&quot;&#x27;.unescape(&#x27;json&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;\&quot;1&lt;2\&quot;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testExp

## Summary

Investigate recorded FHIRPath failures in upstream group **testExp**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testExp/testExp3 | dict | {}.exp().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testExp/testExp3 | model | {}.exp().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testExp/testExp3 | dict | {}.exp().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testExp/testExp3 | model | {}.exp().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testExp/testExp3 | dict | {}.exp().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testExp/testExp3 | model | {}.exp().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testExtension

## Summary

Investigate recorded FHIRPath failures in upstream group **testExtension**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testExtension/testExtension1 | dict | Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/patient-birthTime&#x27;).exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testExtension/testExtension2 | dict | Patient.birthDate.extension(%`ext-patient-birthTime`).exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testExtension/testExtension2 | model | Patient.birthDate.extension(%`ext-patient-birthTime`).exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testExtension/testExtension1 | dict | Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/patient-birthTime&#x27;).exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testExtension/testExtension2 | dict | Patient.birthDate.extension(%`ext-patient-birthTime`).exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testExtension/testExtension2 | model | Patient.birthDate.extension(%`ext-patient-birthTime`).exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testExtension/testExtension1 | dict | Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/patient-birthTime&#x27;).exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testExtension/testExtension2 | dict | Patient.birthDate.extension(%`ext-patient-birthTime`).exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testExtension/testExtension2 | model | Patient.birthDate.extension(%`ext-patient-birthTime`).exists() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testExtension/testExtension4 | dict | Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/&#x27; + &#x27;patient-birthTime&#x27;).value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1974-12-25T14:35:45-05:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testExtension/testExtension4 | model | Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/&#x27; + &#x27;patient-birthTime&#x27;).value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1974-12-25T14:35:45-05:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testFirstLast

## Summary

Investigate recorded FHIRPath failures in upstream group **testFirstLast**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testFirstLast/testFirstLast1 | dict | Patient.name.first().given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testFirstLast/testFirstLast1 | model | Patient.name.first().given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testFirstLast/testFirstLast2 | dict | Patient.name.last().given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testFirstLast/testFirstLast2 | model | Patient.name.last().given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testFirstLast/testFirstLast1 | dict | Patient.name.first().given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testFirstLast/testFirstLast1 | model | Patient.name.first().given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testFirstLast/testFirstLast2 | dict | Patient.name.last().given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testFirstLast/testFirstLast2 | model | Patient.name.last().given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testFirstLast/testFirstLast1 | dict | Patient.name.first().given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testFirstLast/testFirstLast1 | model | Patient.name.first().given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testFirstLast/testFirstLast2 | dict | Patient.name.last().given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testFirstLast/testFirstLast2 | model | Patient.name.last().given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testFloor

## Summary

Investigate recorded FHIRPath failures in upstream group **testFloor**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R5 | R5/testFloor/testFloorEmpty | dict | {}.floor().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testFloor/testFloorEmpty | model | {}.floor().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testGreaterThan

## Summary

Investigate recorded FHIRPath failures in upstream group **testGreaterThan**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testGreaterThan/testGreaterThan22 | dict | Observation.value &gt; 100 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testGreaterThan/testGreaterThan23 | dict | @2018-03 &gt; @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4 | R4/testGreaterThan/testGreaterThan23 | model | @2018-03 &gt; @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4 | R4/testGreaterThan/testGreaterThan24 | dict | @2018-03-01T10:30 &gt; @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4 | R4/testGreaterThan/testGreaterThan24 | model | @2018-03-01T10:30 &gt; @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4 | R4/testGreaterThan/testGreaterThan25 | dict | @T10:30 &gt; @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4 | R4/testGreaterThan/testGreaterThan25 | model | @T10:30 &gt; @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4 | R4/testGreaterThan/testGreaterThan26 | dict | @2018-03-01T10:30:00 &gt; @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testGreaterThan/testGreaterThan26 | model | @2018-03-01T10:30:00 &gt; @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testGreaterThan/testGreaterThan27 | dict | @T10:30:00 &gt; @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testGreaterThan/testGreaterThan27 | model | @T10:30:00 &gt; @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testGreaterThan/testGreaterThan30 | dict | Parameters.parameter[1].value &gt; Parameters.parameter[0].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-quantity-unit-text.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testGreaterThan/testGreaterThan22 | dict | Observation.value &gt; 100 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testGreaterThan/testGreaterThan23 | dict | @2018-03 &gt; @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4B | R4B/testGreaterThan/testGreaterThan23 | model | @2018-03 &gt; @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4B | R4B/testGreaterThan/testGreaterThan24 | dict | @2018-03-01T10:30 &gt; @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4B | R4B/testGreaterThan/testGreaterThan24 | model | @2018-03-01T10:30 &gt; @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4B | R4B/testGreaterThan/testGreaterThan25 | dict | @T10:30 &gt; @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4B | R4B/testGreaterThan/testGreaterThan25 | model | @T10:30 &gt; @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4B | R4B/testGreaterThan/testGreaterThan26 | dict | @2018-03-01T10:30:00 &gt; @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testGreaterThan/testGreaterThan26 | model | @2018-03-01T10:30:00 &gt; @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testGreaterThan/testGreaterThan27 | dict | @T10:30:00 &gt; @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testGreaterThan/testGreaterThan27 | model | @T10:30:00 &gt; @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testGreaterThan/testGreaterThan30 | dict | Parameters.parameter[1].value &gt; Parameters.parameter[0].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-quantity-unit-text.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testGreaterThan/testGreaterThan22 | dict | Observation.value &gt; 100 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testGreaterThan/testGreaterThan23 | dict | @2018-03 &gt; @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R5 | R5/testGreaterThan/testGreaterThan23 | model | @2018-03 &gt; @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R5 | R5/testGreaterThan/testGreaterThan24 | dict | @2018-03-01T10:30 &gt; @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R5 | R5/testGreaterThan/testGreaterThan24 | model | @2018-03-01T10:30 &gt; @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R5 | R5/testGreaterThan/testGreaterThan25 | dict | @T10:30 &gt; @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R5 | R5/testGreaterThan/testGreaterThan25 | model | @T10:30 &gt; @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R5 | R5/testGreaterThan/testGreaterThan26 | dict | @2018-03-01T10:30:00 &gt; @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testGreaterThan/testGreaterThan26 | model | @2018-03-01T10:30:00 &gt; @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testGreaterThan/testGreaterThan27 | dict | @T10:30:00 &gt; @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testGreaterThan/testGreaterThan27 | model | @T10:30:00 &gt; @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testGreaterThan/testGreaterThan30 | dict | Parameters.parameter[1].value &gt; Parameters.parameter[0].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-quantity-unit-text.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |


---

# Investigate FHIRPath conformance failures: testGreatorOrEqual

## Summary

Investigate recorded FHIRPath failures in upstream group **testGreatorOrEqual**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testGreatorOrEqual/testGreatorOrEqual22 | dict | Observation.value &gt;= 100 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testGreatorOrEqual/testGreatorOrEqual23 | dict | @2018-03 &gt;= @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4 | R4/testGreatorOrEqual/testGreatorOrEqual23 | model | @2018-03 &gt;= @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4 | R4/testGreatorOrEqual/testGreatorOrEqual24 | dict | @2018-03-01T10:30 &gt;= @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4 | R4/testGreatorOrEqual/testGreatorOrEqual24 | model | @2018-03-01T10:30 &gt;= @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4 | R4/testGreatorOrEqual/testGreatorOrEqual25 | dict | @T10:30 &gt;= @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4 | R4/testGreatorOrEqual/testGreatorOrEqual25 | model | @T10:30 &gt;= @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4 | R4/testGreatorOrEqual/testGreatorOrEqual26 | dict | @2018-03-01T10:30:00 &gt;= @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testGreatorOrEqual/testGreatorOrEqual26 | model | @2018-03-01T10:30:00 &gt;= @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testGreatorOrEqual/testGreatorOrEqual27 | dict | @T10:30:00 &gt;= @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testGreatorOrEqual/testGreatorOrEqual27 | model | @T10:30:00 &gt;= @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testGreatorOrEqual/testGreatorOrEqual29 | dict | 2 &#x27;kg&#x27; &gt;= 1 &#x27;m&#x27; | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4 | R4/testGreatorOrEqual/testGreatorOrEqual29 | model | 2 &#x27;kg&#x27; &gt;= 1 &#x27;m&#x27; | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4B | R4B/testGreatorOrEqual/testGreatorOrEqual22 | dict | Observation.value &gt;= 100 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testGreatorOrEqual/testGreatorOrEqual23 | dict | @2018-03 &gt;= @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4B | R4B/testGreatorOrEqual/testGreatorOrEqual23 | model | @2018-03 &gt;= @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4B | R4B/testGreatorOrEqual/testGreatorOrEqual24 | dict | @2018-03-01T10:30 &gt;= @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4B | R4B/testGreatorOrEqual/testGreatorOrEqual24 | model | @2018-03-01T10:30 &gt;= @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4B | R4B/testGreatorOrEqual/testGreatorOrEqual25 | dict | @T10:30 &gt;= @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4B | R4B/testGreatorOrEqual/testGreatorOrEqual25 | model | @T10:30 &gt;= @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4B | R4B/testGreatorOrEqual/testGreatorOrEqual26 | dict | @2018-03-01T10:30:00 &gt;= @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testGreatorOrEqual/testGreatorOrEqual26 | model | @2018-03-01T10:30:00 &gt;= @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testGreatorOrEqual/testGreatorOrEqual27 | dict | @T10:30:00 &gt;= @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testGreatorOrEqual/testGreatorOrEqual27 | model | @T10:30:00 &gt;= @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testGreatorOrEqual/testGreatorOrEqual29 | dict | 2 &#x27;kg&#x27; &gt;= 1 &#x27;m&#x27; | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4B | R4B/testGreatorOrEqual/testGreatorOrEqual29 | model | 2 &#x27;kg&#x27; &gt;= 1 &#x27;m&#x27; | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R5 | R5/testGreatorOrEqual/testGreatorOrEqual22 | dict | Observation.value &gt;= 100 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testGreatorOrEqual/testGreatorOrEqual23 | dict | @2018-03 &gt;= @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R5 | R5/testGreatorOrEqual/testGreatorOrEqual23 | model | @2018-03 &gt;= @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R5 | R5/testGreatorOrEqual/testGreatorOrEqual24 | dict | @2018-03-01T10:30 &gt;= @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R5 | R5/testGreatorOrEqual/testGreatorOrEqual24 | model | @2018-03-01T10:30 &gt;= @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R5 | R5/testGreatorOrEqual/testGreatorOrEqual25 | dict | @T10:30 &gt;= @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R5 | R5/testGreatorOrEqual/testGreatorOrEqual25 | model | @T10:30 &gt;= @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R5 | R5/testGreatorOrEqual/testGreatorOrEqual26 | dict | @2018-03-01T10:30:00 &gt;= @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testGreatorOrEqual/testGreatorOrEqual26 | model | @2018-03-01T10:30:00 &gt;= @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testGreatorOrEqual/testGreatorOrEqual27 | dict | @T10:30:00 &gt;= @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testGreatorOrEqual/testGreatorOrEqual27 | model | @T10:30:00 &gt;= @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testGreatorOrEqual/testGreatorOrEqual29 | dict | 2 &#x27;kg&#x27; &gt;= 1 &#x27;m&#x27; | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R5 | R5/testGreatorOrEqual/testGreatorOrEqual29 | model | 2 &#x27;kg&#x27; &gt;= 1 &#x27;m&#x27; | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |


---

# Investigate FHIRPath conformance failures: testIndexOf

## Summary

Investigate recorded FHIRPath failures in upstream group **testIndexOf**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testIndexOf/testIndexOf4 | dict | {}.indexOf(&#x27;-&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testIndexOf/testIndexOf4 | model | {}.indexOf(&#x27;-&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testIndexOf/testIndexOf5 | dict | &#x27;LogicalModel-Person&#x27;.indexOf({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testIndexOf/testIndexOf5 | model | &#x27;LogicalModel-Person&#x27;.indexOf({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testIndexOf/testIndexOf6 | dict | {}.indexOf({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testIndexOf/testIndexOf6 | model | {}.indexOf({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testIndexOf/testIndexOf4 | dict | {}.indexOf(&#x27;-&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testIndexOf/testIndexOf4 | model | {}.indexOf(&#x27;-&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testIndexOf/testIndexOf5 | dict | &#x27;LogicalModel-Person&#x27;.indexOf({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testIndexOf/testIndexOf5 | model | &#x27;LogicalModel-Person&#x27;.indexOf({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testIndexOf/testIndexOf6 | dict | {}.indexOf({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testIndexOf/testIndexOf6 | model | {}.indexOf({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testIndexOf/testIndexOf4 | dict | {}.indexOf(&#x27;-&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testIndexOf/testIndexOf4 | model | {}.indexOf(&#x27;-&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testIndexOf/testIndexOf5 | dict | &#x27;LogicalModel-Person&#x27;.indexOf({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testIndexOf/testIndexOf5 | model | &#x27;LogicalModel-Person&#x27;.indexOf({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testIndexOf/testIndexOf6 | dict | {}.indexOf({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testIndexOf/testIndexOf6 | model | {}.indexOf({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testIndexer

## Summary

Investigate recorded FHIRPath failures in upstream group **testIndexer**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testIndexer/testIndexer1 | dict | Patient.name[0].given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testIndexer/testIndexer1 | model | Patient.name[0].given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testIndexer/testIndexer1 | dict | Patient.name[0].given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testIndexer/testIndexer1 | model | Patient.name[0].given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testIndexer/testIndexer1 | dict | Patient.name[0].given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testIndexer/testIndexer1 | model | Patient.name[0].given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testInheritance

## Summary

Investigate recorded FHIRPath failures in upstream group **testInheritance**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testInheritance/testFHIRPathAsFunction14 | dict | ValueSet.version.as(string) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;20150622&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testInheritance/testFHIRPathAsFunction14 | model | ValueSet.version.as(string) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;20150622&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testInheritance/testFHIRPathAsFunction15 | dict | ValueSet.version.as(code) | [] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testInheritance/testFHIRPathAsFunction15 | model | ValueSet.version.as(code) | [] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testInheritance/testFHIRPathAsFunction19 | dict | ValueSet.version.ofType(string) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;20150622&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testInheritance/testFHIRPathAsFunction19 | model | ValueSet.version.ofType(string) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;20150622&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testInheritance/testFHIRPathAsFunction20 | dict | ValueSet.version.ofType(code) | [] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testInheritance/testFHIRPathAsFunction20 | model | ValueSet.version.ofType(code) | [] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testInheritance/testFHIRPathAsFunction23 | dict | Patient.gender.as(string1) | [] | execution | patient-example.xml | null | fhircraft/fhir/resources/datatypes/registry.py:270: AttributeError |
| R4 | R4/testInheritance/testFHIRPathAsFunction23 | model | Patient.gender.as(string1) | [] | execution | patient-example.xml | null | fhircraft/fhir/resources/datatypes/registry.py:270: AttributeError |
| R4 | R4/testInheritance/testFHIRPathAsFunction24 | dict | Patient.gender.ofType(string1) | [] | execution | patient-example.xml | null | fhircraft/fhir/resources/datatypes/registry.py:270: AttributeError |
| R4 | R4/testInheritance/testFHIRPathAsFunction24 | model | Patient.gender.ofType(string1) | [] | execution | patient-example.xml | null | fhircraft/fhir/resources/datatypes/registry.py:270: AttributeError |
| R4 | R4/testInheritance/testFHIRPathIsFunction10 | dict | Observation.extension(&#x27;http://example.com/fhir/StructureDefinition/patient-age&#x27;).value is Duration | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testInheritance/testFHIRPathIsFunction3 | dict | Patient.gender.is(id) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testInheritance/testFHIRPathIsFunction3 | model | Patient.gender.is(id) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testInheritance/testFHIRPathIsFunction5 | dict | Questionnaire.url.is(url) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | questionnaire-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testInheritance/testFHIRPathIsFunction5 | model | Questionnaire.url.is(url) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | questionnaire-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testInheritance/testFHIRPathIsFunction6 | dict | ValueSet.version.is(string) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testInheritance/testFHIRPathIsFunction6 | model | ValueSet.version.is(string) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testInheritance/testFHIRPathIsFunction7 | dict | ValueSet.version.is(code) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testInheritance/testFHIRPathIsFunction7 | model | ValueSet.version.is(code) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testInheritance/testFHIRPathIsFunction8 | dict | Observation.extension(&#x27;http://example.com/fhir/StructureDefinition/patient-age&#x27;).value is Age | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testInheritance/testFHIRPathIsFunction9 | dict | Observation.extension(&#x27;http://example.com/fhir/StructureDefinition/patient-age&#x27;).value is Quantity | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testInheritance/testFHIRPathAsFunction14 | dict | ValueSet.version.as(string) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;20150622&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testInheritance/testFHIRPathAsFunction14 | model | ValueSet.version.as(string) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;20150622&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testInheritance/testFHIRPathAsFunction15 | dict | ValueSet.version.as(code) | [] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testInheritance/testFHIRPathAsFunction15 | model | ValueSet.version.as(code) | [] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testInheritance/testFHIRPathAsFunction19 | dict | ValueSet.version.ofType(string) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;20150622&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testInheritance/testFHIRPathAsFunction19 | model | ValueSet.version.ofType(string) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;20150622&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testInheritance/testFHIRPathAsFunction20 | dict | ValueSet.version.ofType(code) | [] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testInheritance/testFHIRPathAsFunction20 | model | ValueSet.version.ofType(code) | [] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testInheritance/testFHIRPathAsFunction23 | dict | Patient.gender.as(string1) | [] | execution | patient-example.xml | null | fhircraft/fhir/resources/datatypes/registry.py:270: AttributeError |
| R4B | R4B/testInheritance/testFHIRPathAsFunction23 | model | Patient.gender.as(string1) | [] | execution | patient-example.xml | null | fhircraft/fhir/resources/datatypes/registry.py:270: AttributeError |
| R4B | R4B/testInheritance/testFHIRPathAsFunction24 | dict | Patient.gender.ofType(string1) | [] | execution | patient-example.xml | null | fhircraft/fhir/resources/datatypes/registry.py:270: AttributeError |
| R4B | R4B/testInheritance/testFHIRPathAsFunction24 | model | Patient.gender.ofType(string1) | [] | execution | patient-example.xml | null | fhircraft/fhir/resources/datatypes/registry.py:270: AttributeError |
| R4B | R4B/testInheritance/testFHIRPathIsFunction10 | dict | Observation.extension(&#x27;http://example.com/fhir/StructureDefinition/patient-age&#x27;).value is Duration | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testInheritance/testFHIRPathIsFunction3 | dict | Patient.gender.is(id) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testInheritance/testFHIRPathIsFunction3 | model | Patient.gender.is(id) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testInheritance/testFHIRPathIsFunction5 | dict | Questionnaire.url.is(url) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | questionnaire-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testInheritance/testFHIRPathIsFunction5 | model | Questionnaire.url.is(url) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | questionnaire-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testInheritance/testFHIRPathIsFunction6 | dict | ValueSet.version.is(string) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testInheritance/testFHIRPathIsFunction6 | model | ValueSet.version.is(string) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testInheritance/testFHIRPathIsFunction7 | dict | ValueSet.version.is(code) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testInheritance/testFHIRPathIsFunction7 | model | ValueSet.version.is(code) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testInheritance/testFHIRPathIsFunction8 | dict | Observation.extension(&#x27;http://example.com/fhir/StructureDefinition/patient-age&#x27;).value is Age | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testInheritance/testFHIRPathIsFunction9 | dict | Observation.extension(&#x27;http://example.com/fhir/StructureDefinition/patient-age&#x27;).value is Quantity | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testInheritance/testFHIRPathAsFunction14 | dict | ValueSet.version.as(string) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;20150622&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testInheritance/testFHIRPathAsFunction14 | model | ValueSet.version.as(string) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;20150622&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testInheritance/testFHIRPathAsFunction15 | dict | ValueSet.version.as(code) | [] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testInheritance/testFHIRPathAsFunction15 | model | ValueSet.version.as(code) | [] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testInheritance/testFHIRPathAsFunction19 | dict | ValueSet.version.ofType(string) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;20150622&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testInheritance/testFHIRPathAsFunction19 | model | ValueSet.version.ofType(string) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;20150622&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testInheritance/testFHIRPathAsFunction20 | dict | ValueSet.version.ofType(code) | [] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testInheritance/testFHIRPathAsFunction20 | model | ValueSet.version.ofType(code) | [] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testInheritance/testFHIRPathAsFunction23 | dict | Patient.gender.as(string1) | [] | execution | patient-example.xml | null | fhircraft/fhir/resources/datatypes/registry.py:270: AttributeError |
| R5 | R5/testInheritance/testFHIRPathAsFunction23 | model | Patient.gender.as(string1) | [] | execution | patient-example.xml | null | fhircraft/fhir/resources/datatypes/registry.py:270: AttributeError |
| R5 | R5/testInheritance/testFHIRPathAsFunction24 | dict | Patient.gender.ofType(string1) | [] | execution | patient-example.xml | null | fhircraft/fhir/resources/datatypes/registry.py:270: AttributeError |
| R5 | R5/testInheritance/testFHIRPathAsFunction24 | model | Patient.gender.ofType(string1) | [] | execution | patient-example.xml | null | fhircraft/fhir/resources/datatypes/registry.py:270: AttributeError |
| R5 | R5/testInheritance/testFHIRPathIsFunction10 | dict | Observation.extension(&#x27;http://example.com/fhir/StructureDefinition/patient-age&#x27;).value is Duration | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testInheritance/testFHIRPathIsFunction3 | dict | Patient.gender.is(id) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testInheritance/testFHIRPathIsFunction3 | model | Patient.gender.is(id) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testInheritance/testFHIRPathIsFunction5 | dict | Questionnaire.url.is(url) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | questionnaire-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testInheritance/testFHIRPathIsFunction5 | model | Questionnaire.url.is(url) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | questionnaire-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testInheritance/testFHIRPathIsFunction6 | dict | ValueSet.version.is(string) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testInheritance/testFHIRPathIsFunction6 | model | ValueSet.version.is(string) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testInheritance/testFHIRPathIsFunction7 | dict | ValueSet.version.is(code) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testInheritance/testFHIRPathIsFunction7 | model | ValueSet.version.is(code) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testInheritance/testFHIRPathIsFunction8 | dict | Observation.extension(&#x27;http://example.com/fhir/StructureDefinition/patient-age&#x27;).value is Age | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testInheritance/testFHIRPathIsFunction9 | dict | Observation.extension(&#x27;http://example.com/fhir/StructureDefinition/patient-age&#x27;).value is Quantity | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |


---

# Investigate FHIRPath conformance failures: testIntersect

## Summary

Investigate recorded FHIRPath failures in upstream group **testIntersect**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testIntersect/testIntersect4 | dict | 1.combine(1).intersect(1).count() = 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testIntersect/testIntersect4 | model | 1.combine(1).intersect(1).count() = 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testIntersect/testIntersect4 | dict | 1.combine(1).intersect(1).count() = 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testIntersect/testIntersect4 | model | 1.combine(1).intersect(1).count() = 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testIntersect/testIntersect4 | dict | 1.combine(1).intersect(1).count() = 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testIntersect/testIntersect4 | model | 1.combine(1).intersect(1).count() = 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testJoin

## Summary

Investigate recorded FHIRPath failures in upstream group **testJoin**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testJoin/testJoin | dict | name.given.join(&#x27;,&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter,James,Jim,Peter,James&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testJoin/testJoin | model | name.given.join(&#x27;,&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter,James,Jim,Peter,James&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testJoin/testJoinEmpty | dict | name.prefix.join(&#x27;,&#x27;) | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testJoin/testJoinEmpty | model | name.prefix.join(&#x27;,&#x27;) | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testJoin/testJoin | dict | name.given.join(&#x27;,&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter,James,Jim,Peter,James&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testJoin/testJoin | model | name.given.join(&#x27;,&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter,James,Jim,Peter,James&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testJoin/testJoinEmpty | dict | name.prefix.join(&#x27;,&#x27;) | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testJoin/testJoinEmpty | model | name.prefix.join(&#x27;,&#x27;) | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testJoin/testJoin | dict | name.given.join(&#x27;,&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter,James,Jim,Peter,James&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testJoin/testJoin | model | name.given.join(&#x27;,&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Peter,James,Jim,Peter,James&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testJoin/testJoinEmpty | dict | name.prefix.join(&#x27;,&#x27;) | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testJoin/testJoinEmpty | model | name.prefix.join(&#x27;,&#x27;) | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testLargeExponents

## Summary

Investigate recorded FHIRPath failures in upstream group **testLargeExponents**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testLargeExponents/testHugeQtyLowBoundaryPrecision | dict | 1.5 &#x27;kg&#x27;.lowBoundary(999999999) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLargeExponents/testHugeQtyLowBoundaryPrecision | model | 1.5 &#x27;kg&#x27;.lowBoundary(999999999) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLargeExponents/testLargeExponentDateAdd | model | @2020-01-01 + Parameters.parameter[4].value | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLargeExponents/testLargeExponentDecEqual | dict | Parameters.parameter[2].value = 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testLargeExponents/testLargeExponentDecGreater | dict | Parameters.parameter[2].value &gt; 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testLargeExponents/testLargeExponentDecRound | dict | Parameters.parameter[2].value.round(2) | [] | null | parameters-example-large-exponents.xml | null | fhircraft/fhir/path/collection.py:155: IndexError |
| R4 | R4/testLargeExponents/testLargeExponentQtyEqualSameUnit | dict | Parameters.parameter[0].value = 1 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testLargeExponents/testLargeExponentQtyGreaterSameUnit | dict | Parameters.parameter[0].value &gt; 1 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testLargeExponents/testLargeExponentQtyToString | dict | Parameters.parameter[0].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E+999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testLargeExponents/testLargeExponentQtyToString | model | Parameters.parameter[0].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E+999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testLargeExponents/testLargeExponentQtyToStringElement | dict | Parameters.parameter[0].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E+999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | element | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testLargeExponents/testLargeExponentQtyToStringElement | model | Parameters.parameter[0].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E+999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | element | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testLargeExponents/testNegativeQtyHighBoundaryPrecision | dict | 1.5 &#x27;kg&#x27;.highBoundary(-1) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLargeExponents/testNegativeQtyHighBoundaryPrecision | model | 1.5 &#x27;kg&#x27;.highBoundary(-1) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLargeExponents/testNegativeRoundPrecision | dict | 1.5.round(-1) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLargeExponents/testNegativeRoundPrecision | model | 1.5.round(-1) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLargeExponents/testSmallExponentDecEquivalent | dict | Parameters.parameter[3].value ~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testLargeExponents/testSmallExponentDecEquivalent | model | Parameters.parameter[3].value ~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testLargeExponents/testSmallExponentQtyEquivalentSameUnit | dict | Parameters.parameter[1].value ~ 0 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testLargeExponents/testSmallExponentQtyEquivalentSameUnit | model | Parameters.parameter[1].value ~ 0 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testLargeExponents/testSmallExponentQtyToString | dict | Parameters.parameter[1].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E-999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testLargeExponents/testSmallExponentQtyToString | model | Parameters.parameter[1].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E-999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testLargeExponents/testHugeQtyLowBoundaryPrecision | dict | 1.5 &#x27;kg&#x27;.lowBoundary(999999999) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLargeExponents/testHugeQtyLowBoundaryPrecision | model | 1.5 &#x27;kg&#x27;.lowBoundary(999999999) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLargeExponents/testLargeExponentDateAdd | model | @2020-01-01 + Parameters.parameter[4].value | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLargeExponents/testLargeExponentDecEqual | dict | Parameters.parameter[2].value = 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testLargeExponents/testLargeExponentDecGreater | dict | Parameters.parameter[2].value &gt; 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testLargeExponents/testLargeExponentDecRound | dict | Parameters.parameter[2].value.round(2) | [] | null | parameters-example-large-exponents.xml | null | fhircraft/fhir/path/collection.py:155: IndexError |
| R4B | R4B/testLargeExponents/testLargeExponentQtyEqualSameUnit | dict | Parameters.parameter[0].value = 1 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testLargeExponents/testLargeExponentQtyGreaterSameUnit | dict | Parameters.parameter[0].value &gt; 1 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testLargeExponents/testLargeExponentQtyToString | dict | Parameters.parameter[0].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E+999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testLargeExponents/testLargeExponentQtyToString | model | Parameters.parameter[0].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E+999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testLargeExponents/testLargeExponentQtyToStringElement | dict | Parameters.parameter[0].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E+999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | element | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testLargeExponents/testLargeExponentQtyToStringElement | model | Parameters.parameter[0].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E+999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | element | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testLargeExponents/testNegativeQtyHighBoundaryPrecision | dict | 1.5 &#x27;kg&#x27;.highBoundary(-1) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLargeExponents/testNegativeQtyHighBoundaryPrecision | model | 1.5 &#x27;kg&#x27;.highBoundary(-1) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLargeExponents/testNegativeRoundPrecision | dict | 1.5.round(-1) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLargeExponents/testNegativeRoundPrecision | model | 1.5.round(-1) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLargeExponents/testSmallExponentDecEquivalent | dict | Parameters.parameter[3].value ~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testLargeExponents/testSmallExponentDecEquivalent | model | Parameters.parameter[3].value ~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testLargeExponents/testSmallExponentQtyEquivalentSameUnit | dict | Parameters.parameter[1].value ~ 0 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testLargeExponents/testSmallExponentQtyEquivalentSameUnit | model | Parameters.parameter[1].value ~ 0 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testLargeExponents/testSmallExponentQtyToString | dict | Parameters.parameter[1].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E-999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testLargeExponents/testSmallExponentQtyToString | model | Parameters.parameter[1].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E-999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testLargeExponents/testHugeQtyLowBoundaryPrecision | dict | 1.5 &#x27;kg&#x27;.lowBoundary(999999999) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLargeExponents/testHugeQtyLowBoundaryPrecision | model | 1.5 &#x27;kg&#x27;.lowBoundary(999999999) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLargeExponents/testLargeExponentDateAdd | model | @2020-01-01 + Parameters.parameter[4].value | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLargeExponents/testLargeExponentDecEqual | dict | Parameters.parameter[2].value = 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testLargeExponents/testLargeExponentDecGreater | dict | Parameters.parameter[2].value &gt; 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testLargeExponents/testLargeExponentDecRound | dict | Parameters.parameter[2].value.round(2) | [] | null | parameters-example-large-exponents.xml | null | fhircraft/fhir/path/collection.py:155: IndexError |
| R5 | R5/testLargeExponents/testLargeExponentQtyEqualSameUnit | dict | Parameters.parameter[0].value = 1 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testLargeExponents/testLargeExponentQtyGreaterSameUnit | dict | Parameters.parameter[0].value &gt; 1 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testLargeExponents/testLargeExponentQtyToString | dict | Parameters.parameter[0].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E+999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testLargeExponents/testLargeExponentQtyToString | model | Parameters.parameter[0].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E+999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testLargeExponents/testLargeExponentQtyToStringElement | dict | Parameters.parameter[0].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E+999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | element | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testLargeExponents/testLargeExponentQtyToStringElement | model | Parameters.parameter[0].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E+999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | element | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testLargeExponents/testNegativeQtyHighBoundaryPrecision | dict | 1.5 &#x27;kg&#x27;.highBoundary(-1) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLargeExponents/testNegativeQtyHighBoundaryPrecision | model | 1.5 &#x27;kg&#x27;.highBoundary(-1) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLargeExponents/testNegativeRoundPrecision | dict | 1.5.round(-1) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLargeExponents/testNegativeRoundPrecision | model | 1.5.round(-1) | [] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLargeExponents/testSmallExponentDecEquivalent | dict | Parameters.parameter[3].value ~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testLargeExponents/testSmallExponentDecEquivalent | model | Parameters.parameter[3].value ~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testLargeExponents/testSmallExponentQtyEquivalentSameUnit | dict | Parameters.parameter[1].value ~ 0 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testLargeExponents/testSmallExponentQtyEquivalentSameUnit | model | Parameters.parameter[1].value ~ 0 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testLargeExponents/testSmallExponentQtyToString | dict | Parameters.parameter[1].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E-999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testLargeExponents/testSmallExponentQtyToString | model | Parameters.parameter[1].value.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1E-999999999 &#x27;kg&#x27;&quot;}] | null | parameters-example-large-exponents.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testLength

## Summary

Investigate recorded FHIRPath failures in upstream group **testLength**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testLength/testLength6 | dict | {}.length().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLength/testLength6 | model | {}.length().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLength/testLength6 | dict | {}.length().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLength/testLength6 | model | {}.length().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLength/testLength6 | dict | {}.length().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLength/testLength6 | model | {}.length().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testLessOrEqual

## Summary

Investigate recorded FHIRPath failures in upstream group **testLessOrEqual**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testLessOrEqual/testLessOrEqual22 | dict | Observation.value &lt;= 200 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testLessOrEqual/testLessOrEqual23 | dict | @2018-03 &lt;= @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4 | R4/testLessOrEqual/testLessOrEqual23 | model | @2018-03 &lt;= @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4 | R4/testLessOrEqual/testLessOrEqual24 | dict | @2018-03-01T10:30 &lt;= @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4 | R4/testLessOrEqual/testLessOrEqual24 | model | @2018-03-01T10:30 &lt;= @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4 | R4/testLessOrEqual/testLessOrEqual25 | dict | @T10:30 &lt;= @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4 | R4/testLessOrEqual/testLessOrEqual25 | model | @T10:30 &lt;= @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4 | R4/testLessOrEqual/testLessOrEqual26 | dict | @2018-03-01T10:30:00  &lt;= @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLessOrEqual/testLessOrEqual26 | model | @2018-03-01T10:30:00  &lt;= @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLessOrEqual/testLessOrEqual27 | dict | @T10:30:00 &lt;= @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLessOrEqual/testLessOrEqual27 | model | @T10:30:00 &lt;= @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLessOrEqual/testLessOrEqual30 | dict | Parameters.parameter[0].value &lt;= Parameters.parameter[1].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-quantity-unit-text.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testLessOrEqual/testLessOrEqual22 | dict | Observation.value &lt;= 200 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testLessOrEqual/testLessOrEqual23 | dict | @2018-03 &lt;= @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4B | R4B/testLessOrEqual/testLessOrEqual23 | model | @2018-03 &lt;= @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4B | R4B/testLessOrEqual/testLessOrEqual24 | dict | @2018-03-01T10:30 &lt;= @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4B | R4B/testLessOrEqual/testLessOrEqual24 | model | @2018-03-01T10:30 &lt;= @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4B | R4B/testLessOrEqual/testLessOrEqual25 | dict | @T10:30 &lt;= @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4B | R4B/testLessOrEqual/testLessOrEqual25 | model | @T10:30 &lt;= @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4B | R4B/testLessOrEqual/testLessOrEqual26 | dict | @2018-03-01T10:30:00  &lt;= @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLessOrEqual/testLessOrEqual26 | model | @2018-03-01T10:30:00  &lt;= @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLessOrEqual/testLessOrEqual27 | dict | @T10:30:00 &lt;= @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLessOrEqual/testLessOrEqual27 | model | @T10:30:00 &lt;= @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLessOrEqual/testLessOrEqual30 | dict | Parameters.parameter[0].value &lt;= Parameters.parameter[1].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-quantity-unit-text.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testLessOrEqual/testLessOrEqual22 | dict | Observation.value &lt;= 200 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testLessOrEqual/testLessOrEqual23 | dict | @2018-03 &lt;= @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R5 | R5/testLessOrEqual/testLessOrEqual23 | model | @2018-03 &lt;= @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R5 | R5/testLessOrEqual/testLessOrEqual24 | dict | @2018-03-01T10:30 &lt;= @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R5 | R5/testLessOrEqual/testLessOrEqual24 | model | @2018-03-01T10:30 &lt;= @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R5 | R5/testLessOrEqual/testLessOrEqual25 | dict | @T10:30 &lt;= @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R5 | R5/testLessOrEqual/testLessOrEqual25 | model | @T10:30 &lt;= @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R5 | R5/testLessOrEqual/testLessOrEqual26 | dict | @2018-03-01T10:30:00  &lt;= @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLessOrEqual/testLessOrEqual26 | model | @2018-03-01T10:30:00  &lt;= @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLessOrEqual/testLessOrEqual27 | dict | @T10:30:00 &lt;= @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLessOrEqual/testLessOrEqual27 | model | @T10:30:00 &lt;= @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLessOrEqual/testLessOrEqual30 | dict | Parameters.parameter[0].value &lt;= Parameters.parameter[1].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-quantity-unit-text.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |


---

# Investigate FHIRPath conformance failures: testLessThan

## Summary

Investigate recorded FHIRPath failures in upstream group **testLessThan**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testLessThan/testLessThan22 | dict | Observation.value &lt; 200 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testLessThan/testLessThan23 | dict | @2018-03 &lt; @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4 | R4/testLessThan/testLessThan23 | model | @2018-03 &lt; @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4 | R4/testLessThan/testLessThan24 | dict | @2018-03-01T10:30 &lt; @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4 | R4/testLessThan/testLessThan24 | model | @2018-03-01T10:30 &lt; @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4 | R4/testLessThan/testLessThan25 | dict | @T10:30 &lt; @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4 | R4/testLessThan/testLessThan25 | model | @T10:30 &lt; @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4 | R4/testLessThan/testLessThan26 | dict | @2018-03-01T10:30:00 &lt; @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLessThan/testLessThan26 | model | @2018-03-01T10:30:00 &lt; @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLessThan/testLessThan27 | dict | @T10:30:00 &lt; @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLessThan/testLessThan27 | model | @T10:30:00 &lt; @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLessThan/testLessThan28 | dict | (Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/patient-birthTime&#x27;).value &lt; @1975-01-01T00:00:00Z) and Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/patient-birthTime&#x27;).value.toString() = &#x27;1974-12-25T14:35:45-05:00&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLessThan/testLessThan28 | model | (Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/patient-birthTime&#x27;).value &lt; @1975-01-01T00:00:00Z) and Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/patient-birthTime&#x27;).value.toString() = &#x27;1974-12-25T14:35:45-05:00&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLessThan/testLessThan30 | dict | 1 &#x27;kg&#x27; &lt; 2 &#x27;m&#x27; | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4 | R4/testLessThan/testLessThan30 | model | 1 &#x27;kg&#x27; &lt; 2 &#x27;m&#x27; | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4 | R4/testLessThan/testLessThan33 | dict | Parameters.parameter[0].value &lt; Parameters.parameter[1].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-quantity-unit-text.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testLessThan/testLessThan22 | dict | Observation.value &lt; 200 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testLessThan/testLessThan23 | dict | @2018-03 &lt; @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4B | R4B/testLessThan/testLessThan23 | model | @2018-03 &lt; @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R4B | R4B/testLessThan/testLessThan24 | dict | @2018-03-01T10:30 &lt; @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4B | R4B/testLessThan/testLessThan24 | model | @2018-03-01T10:30 &lt; @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R4B | R4B/testLessThan/testLessThan25 | dict | @T10:30 &lt; @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4B | R4B/testLessThan/testLessThan25 | model | @T10:30 &lt; @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R4B | R4B/testLessThan/testLessThan26 | dict | @2018-03-01T10:30:00 &lt; @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLessThan/testLessThan26 | model | @2018-03-01T10:30:00 &lt; @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLessThan/testLessThan27 | dict | @T10:30:00 &lt; @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLessThan/testLessThan27 | model | @T10:30:00 &lt; @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLessThan/testLessThan28 | dict | (Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/patient-birthTime&#x27;).value &lt; @1975-01-01T00:00:00Z) and Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/patient-birthTime&#x27;).value.toString() = &#x27;1974-12-25T14:35:45-05:00&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLessThan/testLessThan28 | model | (Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/patient-birthTime&#x27;).value &lt; @1975-01-01T00:00:00Z) and Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/patient-birthTime&#x27;).value.toString() = &#x27;1974-12-25T14:35:45-05:00&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLessThan/testLessThan30 | dict | 1 &#x27;kg&#x27; &lt; 2 &#x27;m&#x27; | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4B | R4B/testLessThan/testLessThan30 | model | 1 &#x27;kg&#x27; &lt; 2 &#x27;m&#x27; | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4B | R4B/testLessThan/testLessThan33 | dict | Parameters.parameter[0].value &lt; Parameters.parameter[1].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-quantity-unit-text.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testLessThan/testLessThan22 | dict | Observation.value &lt; 200 &#x27;[lb_av]&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testLessThan/testLessThan23 | dict | @2018-03 &lt; @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R5 | R5/testLessThan/testLessThan23 | model | @2018-03 &lt; @2018-03-01 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:312: TypePrecisionError |
| R5 | R5/testLessThan/testLessThan24 | dict | @2018-03-01T10:30 &lt; @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R5 | R5/testLessThan/testLessThan24 | model | @2018-03-01T10:30 &lt; @2018-03-01T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:564: TypePrecisionError |
| R5 | R5/testLessThan/testLessThan25 | dict | @T10:30 &lt; @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R5 | R5/testLessThan/testLessThan25 | model | @T10:30 &lt; @T10:30:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:427: TypePrecisionError |
| R5 | R5/testLessThan/testLessThan26 | dict | @2018-03-01T10:30:00 &lt; @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLessThan/testLessThan26 | model | @2018-03-01T10:30:00 &lt; @2018-03-01T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLessThan/testLessThan27 | dict | @T10:30:00 &lt; @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLessThan/testLessThan27 | model | @T10:30:00 &lt; @T10:30:00.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLessThan/testLessThan28 | dict | (Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/patient-birthTime&#x27;).value &lt; @1975-01-01T00:00:00Z) and Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/patient-birthTime&#x27;).value.toString() = &#x27;1974-12-25T14:35:45-05:00&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLessThan/testLessThan28 | model | (Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/patient-birthTime&#x27;).value &lt; @1975-01-01T00:00:00Z) and Patient.birthDate.extension(&#x27;http://hl7.org/fhir/StructureDefinition/patient-birthTime&#x27;).value.toString() = &#x27;1974-12-25T14:35:45-05:00&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLessThan/testLessThan30 | dict | 1 &#x27;kg&#x27; &lt; 2 &#x27;m&#x27; | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R5 | R5/testLessThan/testLessThan30 | model | 1 &#x27;kg&#x27; &lt; 2 &#x27;m&#x27; | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R5 | R5/testLessThan/testLessThan33 | dict | Parameters.parameter[0].value &lt; Parameters.parameter[1].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-quantity-unit-text.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |


---

# Investigate FHIRPath conformance failures: testLiterals

## Summary

Investigate recorded FHIRPath failures in upstream group **testLiterals**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testLiterals/testDateEqual | dict | Patient.birthDate = @1974-12-25 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4 | R4/testLiterals/testDateEqual | model | Patient.birthDate = @1974-12-25 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4 | R4/testLiterals/testDateGreaterThanDate | dict | today() &gt; Patient.birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4 | R4/testLiterals/testDateGreaterThanDate | model | today() &gt; Patient.birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4 | R4/testLiterals/testDateNotEqual | dict | Patient.birthDate != @1974-12-25T12:34:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4 | R4/testLiterals/testDateNotEqual | model | Patient.birthDate != @1974-12-25T12:34:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4 | R4/testLiterals/testDateNotEqualTimeMinute | dict | Patient.birthDate != @T12:14 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:433: TypeError |
| R4 | R4/testLiterals/testDateNotEqualTimeMinute | model | Patient.birthDate != @T12:14 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:433: TypeError |
| R4 | R4/testLiterals/testDateNotEqualTimeSecond | dict | Patient.birthDate != @T12:14:15 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:433: TypeError |
| R4 | R4/testLiterals/testDateNotEqualTimeSecond | model | Patient.birthDate != @T12:14:15 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:433: TypeError |
| R4 | R4/testLiterals/testDateNotEqualTimezoneOffsetAfter | dict | Patient.birthDate != @1974-12-25T12:34:00+10:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testDateNotEqualTimezoneOffsetAfter | model | Patient.birthDate != @1974-12-25T12:34:00+10:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testDateNotEqualTimezoneOffsetBefore | dict | Patient.birthDate != @1974-12-25T12:34:00-10:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testDateNotEqualTimezoneOffsetBefore | model | Patient.birthDate != @1974-12-25T12:34:00-10:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testDateNotEqualToday | dict | Patient.birthDate &lt; today() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4 | R4/testLiterals/testDateNotEqualToday | model | Patient.birthDate &lt; today() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4 | R4/testLiterals/testDateNotEqualUTC | dict | Patient.birthDate != @1974-12-25T12:34:00Z | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testDateNotEqualUTC | model | Patient.birthDate != @1974-12-25T12:34:00Z | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testDateTimeGreaterThanDate1 | dict | now() &gt; Patient.birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4 | R4/testLiterals/testDateTimeGreaterThanDate1 | model | now() &gt; Patient.birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4 | R4/testLiterals/testDateTimeGreaterThanDate2 | dict | now() &gt; today() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4 | R4/testLiterals/testDateTimeGreaterThanDate2 | model | now() &gt; today() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4 | R4/testLiterals/testIntegerBooleanNotTrue | dict | (0).not() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testLiterals/testIntegerBooleanNotTrue | model | (0).not() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testLiterals/testLiteralDateTimeTZEqualFalse | dict | @2017-11-05T01:30:00.0-04:00 = @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testLiteralDateTimeTZEqualFalse | model | @2017-11-05T01:30:00.0-04:00 = @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testLiteralDateTimeTZEqualTrue | dict | @2017-11-05T01:30:00.0-04:00 = @2017-11-05T00:30:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testLiteralDateTimeTZEqualTrue | model | @2017-11-05T01:30:00.0-04:00 = @2017-11-05T00:30:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testLiteralDateTimeTZGreater | dict | @2017-11-05T01:30:00.0-04:00 &gt; @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testLiteralDateTimeTZGreater | model | @2017-11-05T01:30:00.0-04:00 &gt; @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testLiteralDateTimeTZLess | dict | @2017-11-05T01:30:00.0-04:00 &lt; @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testLiteralDateTimeTZLess | model | @2017-11-05T01:30:00.0-04:00 &lt; @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testLiteralDateTimeTimezoneOffset | dict | @2015-02-04T14:34:28+10:00.is(DateTime) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testLiteralDateTimeTimezoneOffset | model | @2015-02-04T14:34:28+10:00.is(DateTime) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testLiteralDateTimeUTC | dict | @2015-02-04T14:34:28Z.is(DateTime) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testLiteralDateTimeUTC | model | @2015-02-04T14:34:28Z.is(DateTime) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testLiteralDecimalGreaterThanIntegerTrue | dict | Observation.value.value &gt; 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testLiterals/testLiteralDecimalGreaterThanNonZeroTrue | dict | Observation.value.value &gt; 180.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testLiterals/testLiteralDecimalGreaterThanZeroTrue | dict | Observation.value.value &gt; 0.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testLiterals/testLiteralDecimalLessThanInteger | dict | Observation.value.value &lt; 190 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testLiterals/testLiteralDecimalLessThanInvalid | dict | Observation.value.value &lt; &#x27;test&#x27; | [] | execution | observation-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testLiterals/testLiteralDecimalLessThanInvalid | model | Observation.value.value &lt; &#x27;test&#x27; | [] | execution | observation-example.xml | null | fhircraft/fhir/resources/base/primitives.py:143: TypeError |
| R4 | R4/testLiterals/testLiteralDecimalNegative01Invalid | dict | -0.1.convertsToDecimal() | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testLiterals/testLiteralDecimalNegative01Invalid | model | -0.1.convertsToDecimal() | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testLiterals/testLiteralIntegerNegative1Invalid | dict | -1.convertsToInteger() | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testLiterals/testLiteralIntegerNegative1Invalid | model | -1.convertsToInteger() | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testLiterals/testLiteralNotOnEmpty | dict | {}.not().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testLiterals/testLiteralNotOnEmpty | model | {}.not().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testLiterals/testLiteralUnicode | dict | Patient.name.given.first() = &#x27;P\u0065ter&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testLiterals/testLiteralUnicode | model | Patient.name.given.first() = &#x27;P\u0065ter&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testLiterals/testLiteralUnicodeInvalid | dict | &#x27;\u+041&#x27; | [] | syntax | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testLiterals/testLiteralUnicodeInvalid | model | &#x27;\u+041&#x27; | [] | syntax | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testLiterals/testPolarityPrecedence | dict | -Patient.name.given.count() = -5 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLiterals/testPolarityPrecedence | model | -Patient.name.given.count() = -5 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testDateEqual | dict | Patient.birthDate = @1974-12-25 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4B | R4B/testLiterals/testDateEqual | model | Patient.birthDate = @1974-12-25 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4B | R4B/testLiterals/testDateGreaterThanDate | dict | today() &gt; Patient.birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4B | R4B/testLiterals/testDateGreaterThanDate | model | today() &gt; Patient.birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4B | R4B/testLiterals/testDateNotEqual | dict | Patient.birthDate != @1974-12-25T12:34:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4B | R4B/testLiterals/testDateNotEqual | model | Patient.birthDate != @1974-12-25T12:34:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4B | R4B/testLiterals/testDateNotEqualTimeMinute | dict | Patient.birthDate != @T12:14 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:433: TypeError |
| R4B | R4B/testLiterals/testDateNotEqualTimeMinute | model | Patient.birthDate != @T12:14 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:433: TypeError |
| R4B | R4B/testLiterals/testDateNotEqualTimeSecond | dict | Patient.birthDate != @T12:14:15 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:433: TypeError |
| R4B | R4B/testLiterals/testDateNotEqualTimeSecond | model | Patient.birthDate != @T12:14:15 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:433: TypeError |
| R4B | R4B/testLiterals/testDateNotEqualTimezoneOffsetAfter | dict | Patient.birthDate != @1974-12-25T12:34:00+10:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testDateNotEqualTimezoneOffsetAfter | model | Patient.birthDate != @1974-12-25T12:34:00+10:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testDateNotEqualTimezoneOffsetBefore | dict | Patient.birthDate != @1974-12-25T12:34:00-10:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testDateNotEqualTimezoneOffsetBefore | model | Patient.birthDate != @1974-12-25T12:34:00-10:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testDateNotEqualToday | dict | Patient.birthDate &lt; today() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4B | R4B/testLiterals/testDateNotEqualToday | model | Patient.birthDate &lt; today() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4B | R4B/testLiterals/testDateNotEqualUTC | dict | Patient.birthDate != @1974-12-25T12:34:00Z | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testDateNotEqualUTC | model | Patient.birthDate != @1974-12-25T12:34:00Z | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testDateTimeGreaterThanDate1 | dict | now() &gt; Patient.birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4B | R4B/testLiterals/testDateTimeGreaterThanDate1 | model | now() &gt; Patient.birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4B | R4B/testLiterals/testDateTimeGreaterThanDate2 | dict | now() &gt; today() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4B | R4B/testLiterals/testDateTimeGreaterThanDate2 | model | now() &gt; today() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4B | R4B/testLiterals/testIntegerBooleanNotTrue | dict | (0).not() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testLiterals/testIntegerBooleanNotTrue | model | (0).not() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testLiterals/testLiteralDateTimeTZEqualFalse | dict | @2017-11-05T01:30:00.0-04:00 = @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testLiteralDateTimeTZEqualFalse | model | @2017-11-05T01:30:00.0-04:00 = @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testLiteralDateTimeTZEqualTrue | dict | @2017-11-05T01:30:00.0-04:00 = @2017-11-05T00:30:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testLiteralDateTimeTZEqualTrue | model | @2017-11-05T01:30:00.0-04:00 = @2017-11-05T00:30:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testLiteralDateTimeTZGreater | dict | @2017-11-05T01:30:00.0-04:00 &gt; @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testLiteralDateTimeTZGreater | model | @2017-11-05T01:30:00.0-04:00 &gt; @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testLiteralDateTimeTZLess | dict | @2017-11-05T01:30:00.0-04:00 &lt; @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testLiteralDateTimeTZLess | model | @2017-11-05T01:30:00.0-04:00 &lt; @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testLiteralDateTimeTimezoneOffset | dict | @2015-02-04T14:34:28+10:00.is(DateTime) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testLiteralDateTimeTimezoneOffset | model | @2015-02-04T14:34:28+10:00.is(DateTime) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testLiteralDateTimeUTC | dict | @2015-02-04T14:34:28Z.is(DateTime) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testLiteralDateTimeUTC | model | @2015-02-04T14:34:28Z.is(DateTime) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testLiteralDecimalGreaterThanIntegerTrue | dict | Observation.value.value &gt; 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testLiterals/testLiteralDecimalGreaterThanNonZeroTrue | dict | Observation.value.value &gt; 180.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testLiterals/testLiteralDecimalGreaterThanZeroTrue | dict | Observation.value.value &gt; 0.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testLiterals/testLiteralDecimalLessThanInteger | dict | Observation.value.value &lt; 190 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testLiterals/testLiteralDecimalLessThanInvalid | dict | Observation.value.value &lt; &#x27;test&#x27; | [] | execution | observation-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testLiterals/testLiteralDecimalLessThanInvalid | model | Observation.value.value &lt; &#x27;test&#x27; | [] | execution | observation-example.xml | null | fhircraft/fhir/resources/base/primitives.py:143: TypeError |
| R4B | R4B/testLiterals/testLiteralDecimalNegative01Invalid | dict | -0.1.convertsToDecimal() | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testLiterals/testLiteralDecimalNegative01Invalid | model | -0.1.convertsToDecimal() | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testLiterals/testLiteralIntegerNegative1Invalid | dict | -1.convertsToInteger() | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testLiterals/testLiteralIntegerNegative1Invalid | model | -1.convertsToInteger() | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testLiterals/testLiteralNotOnEmpty | dict | {}.not().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testLiterals/testLiteralNotOnEmpty | model | {}.not().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testLiterals/testLiteralUnicode | dict | Patient.name.given.first() = &#x27;P\u0065ter&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testLiterals/testLiteralUnicode | model | Patient.name.given.first() = &#x27;P\u0065ter&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testLiterals/testLiteralUnicodeInvalid | dict | &#x27;\u+041&#x27; | [] | syntax | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testLiterals/testLiteralUnicodeInvalid | model | &#x27;\u+041&#x27; | [] | syntax | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testLiterals/testPolarityPrecedence | dict | -Patient.name.given.count() = -5 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLiterals/testPolarityPrecedence | model | -Patient.name.given.count() = -5 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testDateEqual | dict | Patient.birthDate = @1974-12-25 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testLiterals/testDateEqual | model | Patient.birthDate = @1974-12-25 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testLiterals/testDateGreaterThanDate | dict | today() &gt; Patient.birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testLiterals/testDateGreaterThanDate | model | today() &gt; Patient.birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testLiterals/testDateNotEqual | dict | Patient.birthDate != @1974-12-25T12:34:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R5 | R5/testLiterals/testDateNotEqual | model | Patient.birthDate != @1974-12-25T12:34:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R5 | R5/testLiterals/testDateNotEqualTimeMinute | dict | Patient.birthDate != @T12:14 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:433: TypeError |
| R5 | R5/testLiterals/testDateNotEqualTimeMinute | model | Patient.birthDate != @T12:14 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:433: TypeError |
| R5 | R5/testLiterals/testDateNotEqualTimeSecond | dict | Patient.birthDate != @T12:14:15 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:433: TypeError |
| R5 | R5/testLiterals/testDateNotEqualTimeSecond | model | Patient.birthDate != @T12:14:15 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:433: TypeError |
| R5 | R5/testLiterals/testDateNotEqualTimezoneOffsetAfter | dict | Patient.birthDate != @1974-12-25T12:34:00+10:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testDateNotEqualTimezoneOffsetAfter | model | Patient.birthDate != @1974-12-25T12:34:00+10:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testDateNotEqualTimezoneOffsetBefore | dict | Patient.birthDate != @1974-12-25T12:34:00-10:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testDateNotEqualTimezoneOffsetBefore | model | Patient.birthDate != @1974-12-25T12:34:00-10:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testDateNotEqualToday | dict | Patient.birthDate &lt; today() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testLiterals/testDateNotEqualToday | model | Patient.birthDate &lt; today() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testLiterals/testDateNotEqualUTC | dict | Patient.birthDate != @1974-12-25T12:34:00Z | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testDateNotEqualUTC | model | Patient.birthDate != @1974-12-25T12:34:00Z | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testDateTimeGreaterThanDate1 | dict | now() &gt; Patient.birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R5 | R5/testLiterals/testDateTimeGreaterThanDate1 | model | now() &gt; Patient.birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R5 | R5/testLiterals/testDateTimeGreaterThanDate2 | dict | now() &gt; today() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R5 | R5/testLiterals/testDateTimeGreaterThanDate2 | model | now() &gt; today() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R5 | R5/testLiterals/testIntegerBooleanNotTrue | dict | (0).not() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testLiterals/testIntegerBooleanNotTrue | model | (0).not() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testLiterals/testLiteralDateTimeTZEqualFalse | dict | @2017-11-05T01:30:00.0-04:00 = @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testLiteralDateTimeTZEqualFalse | model | @2017-11-05T01:30:00.0-04:00 = @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testLiteralDateTimeTZEqualTrue | dict | @2017-11-05T01:30:00.0-04:00 = @2017-11-05T00:30:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testLiteralDateTimeTZEqualTrue | model | @2017-11-05T01:30:00.0-04:00 = @2017-11-05T00:30:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testLiteralDateTimeTZGreater | dict | @2017-11-05T01:30:00.0-04:00 &gt; @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testLiteralDateTimeTZGreater | model | @2017-11-05T01:30:00.0-04:00 &gt; @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testLiteralDateTimeTZLess | dict | @2017-11-05T01:30:00.0-04:00 &lt; @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testLiteralDateTimeTZLess | model | @2017-11-05T01:30:00.0-04:00 &lt; @2017-11-05T01:15:00.0-05:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testLiteralDateTimeTimezoneOffset | dict | @2015-02-04T14:34:28+10:00.is(DateTime) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testLiteralDateTimeTimezoneOffset | model | @2015-02-04T14:34:28+10:00.is(DateTime) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testLiteralDateTimeUTC | dict | @2015-02-04T14:34:28Z.is(DateTime) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testLiteralDateTimeUTC | model | @2015-02-04T14:34:28Z.is(DateTime) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testLiteralDecimalGreaterThanIntegerTrue | dict | Observation.value.value &gt; 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testLiterals/testLiteralDecimalGreaterThanNonZeroTrue | dict | Observation.value.value &gt; 180.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testLiterals/testLiteralDecimalGreaterThanZeroTrue | dict | Observation.value.value &gt; 0.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testLiterals/testLiteralDecimalLessThanInteger | dict | Observation.value.value &lt; 190 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testLiterals/testLiteralDecimalLessThanInvalid | dict | Observation.value.value &lt; &#x27;test&#x27; | [] | execution | observation-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testLiterals/testLiteralDecimalLessThanInvalid | model | Observation.value.value &lt; &#x27;test&#x27; | [] | execution | observation-example.xml | null | fhircraft/fhir/resources/base/primitives.py:143: TypeError |
| R5 | R5/testLiterals/testLiteralDecimalNegative01Invalid | dict | -0.1.convertsToDecimal() | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testLiterals/testLiteralDecimalNegative01Invalid | model | -0.1.convertsToDecimal() | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testLiterals/testLiteralIntegerNegative1Invalid | dict | -1.convertsToInteger() | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testLiterals/testLiteralIntegerNegative1Invalid | model | -1.convertsToInteger() | [] | execution | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testLiterals/testLiteralNotOnEmpty | dict | {}.not().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testLiterals/testLiteralNotOnEmpty | model | {}.not().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testLiterals/testLiteralUnicode | dict | Patient.name.given.first() = &#x27;P\u0065ter&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testLiterals/testLiteralUnicode | model | Patient.name.given.first() = &#x27;P\u0065ter&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testLiterals/testLiteralUnicodeInvalid | dict | &#x27;\u+041&#x27; | [] | syntax | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testLiterals/testLiteralUnicodeInvalid | model | &#x27;\u+041&#x27; | [] | syntax | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testLiterals/testPolarityPrecedence | dict | -Patient.name.given.count() = -5 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLiterals/testPolarityPrecedence | model | -Patient.name.given.count() = -5 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testLn

## Summary

Investigate recorded FHIRPath failures in upstream group **testLn**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R5 | R5/testLn/testLnEmpty | dict | {}.ln().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLn/testLnEmpty | model | {}.ln().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testLog

## Summary

Investigate recorded FHIRPath failures in upstream group **testLog**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testLog/testLog2 | dict | 100.0.log(10.0) = 2.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testLog/testLog2 | model | 100.0.log(10.0) = 2.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLog/testLog2 | dict | 100.0.log(10.0) = 2.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testLog/testLog2 | model | 100.0.log(10.0) = 2.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLog/testLog2 | dict | 100.0.log(10.0) = 2.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLog/testLog2 | model | 100.0.log(10.0) = 2.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLog/testLogEmpty | dict | {}.log(10).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLog/testLogEmpty | model | {}.log(10).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLog/testLogEmpty2 | dict | {}.log({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLog/testLogEmpty2 | model | {}.log({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLog/testLogEmpty3 | dict | 16.log({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testLog/testLogEmpty3 | model | 16.log({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testMatches

## Summary

Investigate recorded FHIRPath failures in upstream group **testMatches**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testMatches/testMatchesEmpty | dict | &#x27;FHIR&#x27;.matches({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesEmpty | model | &#x27;FHIR&#x27;.matches({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesEmpty2 | dict | {}.matches(&#x27;FHIR&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesEmpty2 | model | {}.matches(&#x27;FHIR&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesEmpty3 | dict | {}.matches({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesEmpty3 | model | {}.matches({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesFullWithinUrl1 | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesFullWithinUrl1 | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesFullWithinUrl1a | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;.*Library.*&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesFullWithinUrl1a | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;.*Library.*&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesFullWithinUrl2 | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;Measure&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesFullWithinUrl2 | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;Measure&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesFullWithinUrl3 | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;Library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesFullWithinUrl3 | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;Library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesFullWithinUrl4 | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;^Library$&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesFullWithinUrl4 | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;^Library$&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMatches/testMatchesSingleLineMode1 | dict | &#x27;A<br>			B&#x27;.matches(&#x27;A.*B&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testMatches/testMatchesSingleLineMode1 | model | &#x27;A<br>			B&#x27;.matches(&#x27;A.*B&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testMatches/testMatchesWithinUrl2 | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matches(&#x27;Library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testMatches/testMatchesWithinUrl2 | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matches(&#x27;Library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testMatches/testMatchesEmpty | dict | &#x27;FHIR&#x27;.matches({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesEmpty | model | &#x27;FHIR&#x27;.matches({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesEmpty2 | dict | {}.matches(&#x27;FHIR&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesEmpty2 | model | {}.matches(&#x27;FHIR&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesEmpty3 | dict | {}.matches({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesEmpty3 | model | {}.matches({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesFullWithinUrl1 | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesFullWithinUrl1 | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesFullWithinUrl1a | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;.*Library.*&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesFullWithinUrl1a | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;.*Library.*&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesFullWithinUrl2 | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;Measure&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesFullWithinUrl2 | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;Measure&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesFullWithinUrl3 | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;Library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesFullWithinUrl3 | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;Library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesFullWithinUrl4 | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;^Library$&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesFullWithinUrl4 | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;^Library$&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMatches/testMatchesSingleLineMode1 | dict | &#x27;A<br>			B&#x27;.matches(&#x27;A.*B&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testMatches/testMatchesSingleLineMode1 | model | &#x27;A<br>			B&#x27;.matches(&#x27;A.*B&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testMatches/testMatchesWithinUrl2 | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matches(&#x27;Library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testMatches/testMatchesWithinUrl2 | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matches(&#x27;Library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testMatches/testMatchesEmpty | dict | &#x27;FHIR&#x27;.matches({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesEmpty | model | &#x27;FHIR&#x27;.matches({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesEmpty2 | dict | {}.matches(&#x27;FHIR&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesEmpty2 | model | {}.matches(&#x27;FHIR&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesEmpty3 | dict | {}.matches({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesEmpty3 | model | {}.matches({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesFullWithinUrl1 | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesFullWithinUrl1 | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesFullWithinUrl1a | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;.*Library.*&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesFullWithinUrl1a | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;.*Library.*&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesFullWithinUrl2 | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;Measure&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesFullWithinUrl2 | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;Measure&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesFullWithinUrl3 | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;Library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesFullWithinUrl3 | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;Library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesFullWithinUrl4 | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;^Library$&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesFullWithinUrl4 | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matchesFull(&#x27;^Library$&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | null | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMatches/testMatchesSingleLineMode1 | dict | &#x27;A<br>			B&#x27;.matches(&#x27;A.*B&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testMatches/testMatchesSingleLineMode1 | model | &#x27;A<br>			B&#x27;.matches(&#x27;A.*B&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testMatches/testMatchesWithinUrl2 | dict | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matches(&#x27;Library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testMatches/testMatchesWithinUrl2 | model | &#x27;http://fhir.org/guides/cqf/common/Library/FHIR-ModelInfo&#124;4.0.1&#x27;.matches(&#x27;Library&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testMinus

## Summary

Investigate recorded FHIRPath failures in upstream group **testMinus**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testMinus/testMinus3 | dict | 1.8 - 1.2 = 0.6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testMinus/testMinus3 | model | 1.8 - 1.2 = 0.6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testMinus/testMinus5 | dict | @1974-12-25 - 1 &#x27;month&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-11-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMinus/testMinus5 | model | @1974-12-25 - 1 &#x27;month&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-11-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMinus/testMinus7 | dict | @2015-02-04T10:00Z - 1 day = @2015-02-03T10:00Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testMinus/testMinus7 | model | @2015-02-04T10:00Z - 1 day = @2015-02-03T10:00Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMinus/testMinus3 | dict | 1.8 - 1.2 = 0.6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testMinus/testMinus3 | model | 1.8 - 1.2 = 0.6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testMinus/testMinus5 | dict | @1974-12-25 - 1 &#x27;month&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-11-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMinus/testMinus5 | model | @1974-12-25 - 1 &#x27;month&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-11-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMinus/testMinus7 | dict | @2015-02-04T10:00Z - 1 day = @2015-02-03T10:00Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testMinus/testMinus7 | model | @2015-02-04T10:00Z - 1 day = @2015-02-03T10:00Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMinus/testMinus3 | dict | 1.8 - 1.2 = 0.6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testMinus/testMinus3 | model | 1.8 - 1.2 = 0.6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testMinus/testMinus5 | dict | @1974-12-25 - 1 &#x27;month&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-11-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMinus/testMinus5 | model | @1974-12-25 - 1 &#x27;month&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-11-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMinus/testMinus7 | dict | @T00:30:00 - 1 hour | [{&quot;type&quot;: &quot;time&quot;, &quot;value&quot;: &quot;@T23:30:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMinus/testMinus7 | model | @T00:30:00 - 1 hour | [{&quot;type&quot;: &quot;time&quot;, &quot;value&quot;: &quot;@T23:30:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMinus/testMinus8 | dict | @T01:00:00 - 2 hours | [{&quot;type&quot;: &quot;time&quot;, &quot;value&quot;: &quot;@T23:00:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMinus/testMinus8 | model | @T01:00:00 - 2 hours | [{&quot;type&quot;: &quot;time&quot;, &quot;value&quot;: &quot;@T23:00:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMinus/testMinus9 | dict | @2015-02-04T10:00Z - 1 day = @2015-02-03T10:00Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMinus/testMinus9 | model | @2015-02-04T10:00Z - 1 day = @2015-02-03T10:00Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMinus/testMinusEmpty1 | dict | 1 - {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMinus/testMinusEmpty1 | model | 1 - {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMinus/testMinusEmpty2 | dict | {} - 1 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMinus/testMinusEmpty2 | model | {} - 1 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMinus/testMinusEmpty3 | dict | {} - {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMinus/testMinusEmpty3 | model | {} - {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testMiscellaneousAccessorTests

## Summary

Investigate recorded FHIRPath failures in upstream group **testMiscellaneousAccessorTests**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testMiscellaneousAccessorTests/testPatientHasBirthDate | dict | birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testMiscellaneousAccessorTests/testPatientHasBirthDate | model | birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testMiscellaneousAccessorTests/testPatientHasBirthDate | dict | birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testMiscellaneousAccessorTests/testPatientHasBirthDate | model | birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testMiscellaneousAccessorTests/testPatientHasBirthDate | dict | birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testMiscellaneousAccessorTests/testPatientHasBirthDate | model | birthDate | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testMod

## Summary

Investigate recorded FHIRPath failures in upstream group **testMod**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testMod/testMod4 | dict | 2.2 mod 1.8 = 0.4 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testMod/testMod4 | model | 2.2 mod 1.8 = 0.4 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testMod/testMod5 | dict | 5 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R4 | R4/testMod/testMod5 | model | 5 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R4 | R4/testMod/testMod6 | dict | 5.5 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R4 | R4/testMod/testMod6 | model | 5.5 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R4 | R4/testMod/testMod7 | dict | 5 mod 0.0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R4 | R4/testMod/testMod7 | model | 5 mod 0.0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R4 | R4/testMod/testMod8 | dict | 0.0 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R4 | R4/testMod/testMod8 | model | 0.0 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R4B | R4B/testMod/testMod4 | dict | 2.2 mod 1.8 = 0.4 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testMod/testMod4 | model | 2.2 mod 1.8 = 0.4 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testMod/testMod5 | dict | 5 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R4B | R4B/testMod/testMod5 | model | 5 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R4B | R4B/testMod/testMod6 | dict | 5.5 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R4B | R4B/testMod/testMod6 | model | 5.5 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R4B | R4B/testMod/testMod7 | dict | 5 mod 0.0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R4B | R4B/testMod/testMod7 | model | 5 mod 0.0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R4B | R4B/testMod/testMod8 | dict | 0.0 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R4B | R4B/testMod/testMod8 | model | 0.0 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R5 | R5/testMod/testMod4 | dict | 2.2 mod 1.8 = 0.4 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testMod/testMod4 | model | 2.2 mod 1.8 = 0.4 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testMod/testMod5 | dict | 5 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R5 | R5/testMod/testMod5 | model | 5 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R5 | R5/testMod/testMod6 | dict | -5.5 mod 2 = -1.5 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testMod/testMod6 | model | -5.5 mod 2 = -1.5 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testMod/testMod7 | dict | 5.5 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R5 | R5/testMod/testMod7 | model | 5.5 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R5 | R5/testMod/testMod8 | dict | 5 mod 0.0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R5 | R5/testMod/testMod8 | model | 5 mod 0.0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R5 | R5/testMod/testMod9 | dict | 0.0 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R5 | R5/testMod/testMod9 | model | 0.0 mod 0 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:377: ZeroDivisionError |
| R5 | R5/testMod/testModEmpty1 | dict | 1 mod {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMod/testModEmpty1 | model | 1 mod {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMod/testModEmpty2 | dict | {} mod 1 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMod/testModEmpty2 | model | {} mod 1 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMod/testModEmpty3 | dict | {} mod {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMod/testModEmpty3 | model | {} mod {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testMultiply

## Summary

Investigate recorded FHIRPath failures in upstream group **testMultiply**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R5 | R5/testMultiply/testMultiplyEmpty1 | dict | 1 * {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMultiply/testMultiplyEmpty1 | model | 1 * {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMultiply/testMultiplyEmpty2 | dict | {} * 1 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMultiply/testMultiplyEmpty2 | model | {} * 1 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMultiply/testMultiplyEmpty3 | dict | {} * {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testMultiply/testMultiplyEmpty3 | model | {} * {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testNEquality

## Summary

Investigate recorded FHIRPath failures in upstream group **testNEquality**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testNEquality/testNEquality13 | dict | @2012-04-15 != @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4 | R4/testNEquality/testNEquality13 | model | @2012-04-15 != @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4 | R4/testNEquality/testNEquality15 | dict | @2012-04-15T15:30:31 != @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testNEquality/testNEquality15 | model | @2012-04-15T15:30:31 != @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testNEquality/testNEquality16 | dict | @2012-04-15T15:30:31 != @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testNEquality/testNEquality16 | model | @2012-04-15T15:30:31 != @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testNEquality/testNEquality17 | dict | @2012-04-15T15:00:00Z != @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testNEquality/testNEquality17 | model | @2012-04-15T15:00:00Z != @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testNEquality/testNEquality18 | dict | @2012-04-15T15:00:00+02:00 != @2012-04-15T16:00:00+03:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testNEquality/testNEquality18 | model | @2012-04-15T15:00:00+02:00 != @2012-04-15T16:00:00+03:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testNEquality/testNEquality20 | model | name.take(2) != name.take(2).first() &#124; name.take(2).last() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testNEquality/testNEquality21 | dict | name.take(2) != name.take(2).last() &#124; name.take(2).first() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testNEquality/testNEquality24 | dict | Observation.value != 185 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testNEquality/testNEquality13 | dict | @2012-04-15 != @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4B | R4B/testNEquality/testNEquality13 | model | @2012-04-15 != @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4B | R4B/testNEquality/testNEquality15 | dict | @2012-04-15T15:30:31 != @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testNEquality/testNEquality15 | model | @2012-04-15T15:30:31 != @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testNEquality/testNEquality16 | dict | @2012-04-15T15:30:31 != @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testNEquality/testNEquality16 | model | @2012-04-15T15:30:31 != @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testNEquality/testNEquality17 | dict | @2012-04-15T15:00:00Z != @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testNEquality/testNEquality17 | model | @2012-04-15T15:00:00Z != @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testNEquality/testNEquality18 | dict | @2012-04-15T15:00:00+02:00 != @2012-04-15T16:00:00+03:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testNEquality/testNEquality18 | model | @2012-04-15T15:00:00+02:00 != @2012-04-15T16:00:00+03:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testNEquality/testNEquality20 | model | name.take(2) != name.take(2).first() &#124; name.take(2).last() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testNEquality/testNEquality21 | dict | name.take(2) != name.take(2).last() &#124; name.take(2).first() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testNEquality/testNEquality24 | dict | Observation.value != 185 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testNEquality/testNEquality13 | dict | @2012-04-15 != @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testNEquality/testNEquality13 | model | @2012-04-15 != @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testNEquality/testNEquality15 | dict | @2012-04-15T15:30:31 != @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testNEquality/testNEquality15 | model | @2012-04-15T15:30:31 != @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testNEquality/testNEquality16 | dict | @2012-04-15T15:30:31 != @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testNEquality/testNEquality16 | model | @2012-04-15T15:30:31 != @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testNEquality/testNEquality17 | dict | @2012-04-15T15:00:00Z != @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testNEquality/testNEquality17 | model | @2012-04-15T15:00:00Z != @2012-04-15T10:00:00 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testNEquality/testNEquality18 | dict | @2012-04-15T15:00:00+02:00 != @2012-04-15T16:00:00+03:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testNEquality/testNEquality18 | model | @2012-04-15T15:00:00+02:00 != @2012-04-15T16:00:00+03:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testNEquality/testNEquality20 | model | name.take(2) != name.take(2).first() &#124; name.take(2).last() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testNEquality/testNEquality21 | dict | name.take(2) != name.take(2).last() &#124; name.take(2).first() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testNEquality/testNEquality24 | dict | Observation.value != 185 &#x27;kg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |


---

# Investigate FHIRPath conformance failures: testNotEquivalent

## Summary

Investigate recorded FHIRPath failures in upstream group **testNotEquivalent**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testNotEquivalent/testNotEquivalent12 | dict | 0.0 !~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testNotEquivalent/testNotEquivalent12 | model | 0.0 !~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testNotEquivalent/testNotEquivalent17 | dict | @2012-04-15T15:30:31 !~ @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testNotEquivalent/testNotEquivalent17 | model | @2012-04-15T15:30:31 !~ @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testNotEquivalent/testNotEquivalent18 | dict | @2012-04-15T15:30:31 !~ @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testNotEquivalent/testNotEquivalent18 | model | @2012-04-15T15:30:31 !~ @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testNotEquivalent/testNotEquivalent12 | dict | 0.0 !~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testNotEquivalent/testNotEquivalent12 | model | 0.0 !~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testNotEquivalent/testNotEquivalent17 | dict | @2012-04-15T15:30:31 !~ @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testNotEquivalent/testNotEquivalent17 | model | @2012-04-15T15:30:31 !~ @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testNotEquivalent/testNotEquivalent18 | dict | @2012-04-15T15:30:31 !~ @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testNotEquivalent/testNotEquivalent18 | model | @2012-04-15T15:30:31 !~ @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testNotEquivalent/testNotEquivalent12 | dict | 0.0 !~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testNotEquivalent/testNotEquivalent12 | model | 0.0 !~ 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testNotEquivalent/testNotEquivalent17 | dict | @2012-04-15T15:30:31 !~ @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testNotEquivalent/testNotEquivalent17 | model | @2012-04-15T15:30:31 !~ @2012-04-15T15:30:31.0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testNotEquivalent/testNotEquivalent18 | dict | @2012-04-15T15:30:31 !~ @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testNotEquivalent/testNotEquivalent18 | model | @2012-04-15T15:30:31 !~ @2012-04-15T15:30:31.1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testNow

## Summary

Investigate recorded FHIRPath failures in upstream group **testNow**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testNow/testNow1 | dict | Patient.birthDate &lt; now() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4 | R4/testNow/testNow1 | model | Patient.birthDate &lt; now() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4 | R4/testNow/testNow2 | dict | now().toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testNow/testNow2 | model | now().toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testNow/testNow1 | dict | Patient.birthDate &lt; now() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4B | R4B/testNow/testNow1 | model | Patient.birthDate &lt; now() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R4B | R4B/testNow/testNow2 | dict | now().toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testNow/testNow2 | model | now().toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testNow/testNow1 | dict | Patient.birthDate &lt; now() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R5 | R5/testNow/testNow1 | model | Patient.birthDate &lt; now() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R5 | R5/testNow/testNow2 | dict | now().toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testNow/testNow2 | model | now().toString().length() &gt; 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |


---

# Investigate FHIRPath conformance failures: testObservations

## Summary

Investigate recorded FHIRPath failures in upstream group **testObservations**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testObservations/testPolymorphismA | dict | Observation.value.unit | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;lbs&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testObservations/testPolymorphismAsA | dict | Observation.value.as(Quantity).unit | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;lbs&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testObservations/testPolymorphismAsAFunction | dict | (Observation.value as Quantity).unit | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;lbs&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testObservations/testPolymorphismAsB | dict | (Observation.value as Period).unit | [] | semantic | observation-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testObservations/testPolymorphismAsB | model | (Observation.value as Period).unit | [] | semantic | observation-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testObservations/testPolymorphismB | dict | Observation.valueQuantity.unit | [] | semantic | observation-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testObservations/testPolymorphismB | model | Observation.valueQuantity.unit | [] | semantic | observation-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testObservations/testPolymorphismIsA1 | dict | Observation.value.is(Quantity) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testObservations/testPolymorphismIsA2 | dict | Observation.value is Quantity | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testObservations/testPolymorphismIsB | dict | Observation.value.is(Period).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testObservations/testPolymorphismA | dict | Observation.value.unit | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;lbs&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testObservations/testPolymorphismAsA | dict | Observation.value.as(Quantity).unit | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;lbs&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testObservations/testPolymorphismAsAFunction | dict | (Observation.value as Quantity).unit | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;lbs&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testObservations/testPolymorphismAsB | dict | (Observation.value as Period).unit | [] | semantic | observation-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testObservations/testPolymorphismAsB | model | (Observation.value as Period).unit | [] | semantic | observation-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testObservations/testPolymorphismB | dict | Observation.valueQuantity.unit | [] | semantic | observation-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testObservations/testPolymorphismB | model | Observation.valueQuantity.unit | [] | semantic | observation-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testObservations/testPolymorphismIsA1 | dict | Observation.value.is(Quantity) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testObservations/testPolymorphismIsA2 | dict | Observation.value is Quantity | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testObservations/testPolymorphismIsB | dict | Observation.value.is(Period).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testObservations/testPolymorphismA | dict | Observation.value.unit | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;lbs&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testObservations/testPolymorphismAsA | dict | Observation.value.as(Quantity).unit | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;lbs&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testObservations/testPolymorphismAsAFunction | dict | (Observation.value as Quantity).unit | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;lbs&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testObservations/testPolymorphismAsB | dict | (Observation.value as Period).unit | [] | semantic | observation-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testObservations/testPolymorphismAsB | model | (Observation.value as Period).unit | [] | semantic | observation-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testObservations/testPolymorphismB | dict | Observation.valueQuantity.unit | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;lbs&quot;}] | semantic | observation-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testObservations/testPolymorphismB | model | Observation.valueQuantity.unit | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;lbs&quot;}] | semantic | observation-example.xml | strict | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testObservations/testPolymorphismIsA1 | dict | Observation.value.is(Quantity) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testObservations/testPolymorphismIsA2 | dict | Observation.value is Quantity | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testObservations/testPolymorphismIsB | dict | Observation.value.is(Period).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | observation-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |


---

# Investigate FHIRPath conformance failures: testPlus

## Summary

Investigate recorded FHIRPath failures in upstream group **testPlus**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testPlus/testPlusDate1 | dict | @1973-12-25 + 7 days | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate1 | model | @1973-12-25 + 7 days | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate10 | dict | @1973-12-25 + 1 month | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate10 | model | @1973-12-25 + 1 month | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate11 | dict | @1973-12-25 + 1 week | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate11 | model | @1973-12-25 + 1 week | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate12 | dict | @1973-12-25 + 1 year | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-12-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate12 | model | @1973-12-25 + 1 year | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-12-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate13 | dict | @1973-12-25 + 1 &#x27;d&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1973-12-26&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate13 | model | @1973-12-25 + 1 &#x27;d&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1973-12-26&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate15 | dict | @1973-12-25 + 1 &#x27;wk&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate15 | model | @1973-12-25 + 1 &#x27;wk&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate18 | dict | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;s&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:01.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate18 | model | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;s&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:01.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate19 | dict | @1973-12-25T00:00:00.000+10:00 + 0.1 &#x27;s&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate19 | model | @1973-12-25T00:00:00.000+10:00 + 0.1 &#x27;s&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate2 | dict | @1973-12-25 + 7.7 days | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate2 | model | @1973-12-25 + 7.7 days | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate20 | dict | @1973-12-25T00:00:00.000+10:00 + 10 &#x27;ms&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.010+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate20 | model | @1973-12-25T00:00:00.000+10:00 + 10 &#x27;ms&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.010+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate21 | dict | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;min&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:01:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate21 | model | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;min&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:01:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate22 | dict | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;h&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T01:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate22 | model | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;h&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T01:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate23 | dict | @2015-02-04T10:00Z + 1 hour = @2015-02-04T11:00Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate23 | model | @2015-02-04T10:00Z + 1 hour = @2015-02-04T11:00Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate24 | dict | @2015-02-04T10Z + 1 hour = @2015-02-04T11Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate24 | model | @2015-02-04T10Z + 1 hour = @2015-02-04T11Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate3 | dict | @1973-12-25T00:00:00.000+10:00 + 7 days | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1974-01-01T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate3 | model | @1973-12-25T00:00:00.000+10:00 + 7 days | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1974-01-01T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate4 | dict | @1973-12-25T00:00:00.000+10:00 + 7.7 days | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1974-01-01T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate4 | model | @1973-12-25T00:00:00.000+10:00 + 7.7 days | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1974-01-01T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate5 | dict | @1973-12-25T00:00:00.000+10:00 + 1 second | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:01.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate5 | model | @1973-12-25T00:00:00.000+10:00 + 1 second | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:01.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate6 | dict | @1973-12-25T00:00:00.000+10:00 + 10 millisecond | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.010+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate6 | model | @1973-12-25T00:00:00.000+10:00 + 10 millisecond | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.010+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate7 | dict | @1973-12-25T00:00:00.000+10:00 + 1 minute | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:01:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate7 | model | @1973-12-25T00:00:00.000+10:00 + 1 minute | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:01:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate8 | dict | @1973-12-25T00:00:00.000+10:00 + 1 hour | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T01:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate8 | model | @1973-12-25T00:00:00.000+10:00 + 1 hour | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T01:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate9 | dict | @1973-12-25 + 1 day | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1973-12-26&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testPlus/testPlusDate9 | model | @1973-12-25 + 1 day | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1973-12-26&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate1 | dict | @1973-12-25 + 7 days | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate1 | model | @1973-12-25 + 7 days | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate10 | dict | @1973-12-25 + 1 month | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate10 | model | @1973-12-25 + 1 month | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate11 | dict | @1973-12-25 + 1 week | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate11 | model | @1973-12-25 + 1 week | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate12 | dict | @1973-12-25 + 1 year | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-12-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate12 | model | @1973-12-25 + 1 year | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-12-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate13 | dict | @1973-12-25 + 1 &#x27;d&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1973-12-26&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate13 | model | @1973-12-25 + 1 &#x27;d&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1973-12-26&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate15 | dict | @1973-12-25 + 1 &#x27;wk&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate15 | model | @1973-12-25 + 1 &#x27;wk&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate18 | dict | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;s&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:01.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate18 | model | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;s&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:01.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate19 | dict | @1973-12-25T00:00:00.000+10:00 + 0.1 &#x27;s&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate19 | model | @1973-12-25T00:00:00.000+10:00 + 0.1 &#x27;s&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate2 | dict | @1973-12-25 + 7.7 days | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate2 | model | @1973-12-25 + 7.7 days | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate20 | dict | @1973-12-25T00:00:00.000+10:00 + 10 &#x27;ms&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.010+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate20 | model | @1973-12-25T00:00:00.000+10:00 + 10 &#x27;ms&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.010+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate21 | dict | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;min&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:01:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate21 | model | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;min&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:01:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate22 | dict | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;h&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T01:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate22 | model | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;h&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T01:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate23 | dict | @2015-02-04T10:00Z + 1 hour = @2015-02-04T11:00Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate23 | model | @2015-02-04T10:00Z + 1 hour = @2015-02-04T11:00Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate24 | dict | @2015-02-04T10Z + 1 hour = @2015-02-04T11Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate24 | model | @2015-02-04T10Z + 1 hour = @2015-02-04T11Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate3 | dict | @1973-12-25T00:00:00.000+10:00 + 7 days | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1974-01-01T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate3 | model | @1973-12-25T00:00:00.000+10:00 + 7 days | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1974-01-01T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate4 | dict | @1973-12-25T00:00:00.000+10:00 + 7.7 days | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1974-01-01T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate4 | model | @1973-12-25T00:00:00.000+10:00 + 7.7 days | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1974-01-01T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate5 | dict | @1973-12-25T00:00:00.000+10:00 + 1 second | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:01.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate5 | model | @1973-12-25T00:00:00.000+10:00 + 1 second | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:01.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate6 | dict | @1973-12-25T00:00:00.000+10:00 + 10 millisecond | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.010+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate6 | model | @1973-12-25T00:00:00.000+10:00 + 10 millisecond | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.010+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate7 | dict | @1973-12-25T00:00:00.000+10:00 + 1 minute | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:01:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate7 | model | @1973-12-25T00:00:00.000+10:00 + 1 minute | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:01:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate8 | dict | @1973-12-25T00:00:00.000+10:00 + 1 hour | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T01:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate8 | model | @1973-12-25T00:00:00.000+10:00 + 1 hour | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T01:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate9 | dict | @1973-12-25 + 1 day | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1973-12-26&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testPlus/testPlusDate9 | model | @1973-12-25 + 1 day | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1973-12-26&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlus5 | dict | &#x27;a&#x27;+{} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlus5 | model | &#x27;a&#x27;+{} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate1 | dict | @1973-12-25 + 7 days | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate1 | model | @1973-12-25 + 7 days | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate10 | dict | @1973-12-25 + 1 month | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate10 | model | @1973-12-25 + 1 month | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate11 | dict | @1973-12-25 + 1 week | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate11 | model | @1973-12-25 + 1 week | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate12 | dict | @1973-12-25 + 1 year | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-12-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate12 | model | @1973-12-25 + 1 year | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-12-25&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate13 | dict | @1973-12-25 + 1 &#x27;d&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1973-12-26&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate13 | model | @1973-12-25 + 1 &#x27;d&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1973-12-26&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate15 | dict | @1973-12-25 + 1 &#x27;wk&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate15 | model | @1973-12-25 + 1 &#x27;wk&#x27; | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate18 | dict | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;s&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:01.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate18 | model | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;s&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:01.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate19 | dict | @1973-12-25T00:00:00.000+10:00 + 0.1 &#x27;s&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.100+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate19 | model | @1973-12-25T00:00:00.000+10:00 + 0.1 &#x27;s&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.100+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate2 | dict | @1973-12-25 + 7.7 days | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate2 | model | @1973-12-25 + 7.7 days | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1974-01-01&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate20 | dict | @1973-12-25T00:00:00.000+10:00 + 10 &#x27;ms&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.010+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate20 | model | @1973-12-25T00:00:00.000+10:00 + 10 &#x27;ms&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.010+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate21 | dict | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;min&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:01:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate21 | model | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;min&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:01:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate22 | dict | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;h&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T01:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate22 | model | @1973-12-25T00:00:00.000+10:00 + 1 &#x27;h&#x27; | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T01:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate23 | dict | @2015-02-04T10:00Z + 1 hour = @2015-02-04T11:00Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate23 | model | @2015-02-04T10:00Z + 1 hour = @2015-02-04T11:00Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate24 | dict | @2015-02-04T10Z + 1 hour = @2015-02-04T11Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate24 | model | @2015-02-04T10Z + 1 hour = @2015-02-04T11Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate3 | dict | @1973-12-25T00:00:00.000+10:00 + 7 days | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1974-01-01T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate3 | model | @1973-12-25T00:00:00.000+10:00 + 7 days | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1974-01-01T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate4 | dict | @1973-12-25T00:00:00.000+10:00 + 7.7 days | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1974-01-01T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate4 | model | @1973-12-25T00:00:00.000+10:00 + 7.7 days | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1974-01-01T00:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate5 | dict | @1973-12-25T00:00:00.000+10:00 + 1 second | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:01.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate5 | model | @1973-12-25T00:00:00.000+10:00 + 1 second | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:01.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate6 | dict | @1973-12-25T00:00:00.000+10:00 + 10 millisecond | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.010+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate6 | model | @1973-12-25T00:00:00.000+10:00 + 10 millisecond | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:00:00.010+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate7 | dict | @1973-12-25T00:00:00.000+10:00 + 1 minute | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:01:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate7 | model | @1973-12-25T00:00:00.000+10:00 + 1 minute | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T00:01:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate8 | dict | @1973-12-25T00:00:00.000+10:00 + 1 hour | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T01:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate8 | model | @1973-12-25T00:00:00.000+10:00 + 1 hour | [{&quot;type&quot;: &quot;dateTime&quot;, &quot;value&quot;: &quot;@1973-12-25T01:00:00.000+10:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate9 | dict | @1973-12-25 + 1 day | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1973-12-26&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusDate9 | model | @1973-12-25 + 1 day | [{&quot;type&quot;: &quot;date&quot;, &quot;value&quot;: &quot;@1973-12-26&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusEmpty1 | dict | 1 + {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusEmpty1 | model | 1 + {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusEmpty2 | dict | {} + 1 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusEmpty2 | model | {} + 1 | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusEmpty3 | dict | {} + {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusEmpty3 | model | {} + {} | [] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusTime1 | dict | @T01:00:00 + 2 hours | [{&quot;type&quot;: &quot;time&quot;, &quot;value&quot;: &quot;@T03:00:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusTime1 | model | @T01:00:00 + 2 hours | [{&quot;type&quot;: &quot;time&quot;, &quot;value&quot;: &quot;@T03:00:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusTime2 | dict | @T23:00:00 + 2 hours | [{&quot;type&quot;: &quot;time&quot;, &quot;value&quot;: &quot;@T01:00:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusTime2 | model | @T23:00:00 + 2 hours | [{&quot;type&quot;: &quot;time&quot;, &quot;value&quot;: &quot;@T01:00:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusTime3 | dict | @T23:00:00 + 50 hours | [{&quot;type&quot;: &quot;time&quot;, &quot;value&quot;: &quot;@T01:00:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPlus/testPlusTime3 | model | @T23:00:00 + 50 hours | [{&quot;type&quot;: &quot;time&quot;, &quot;value&quot;: &quot;@T01:00:00&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testPower

## Summary

Investigate recorded FHIRPath failures in upstream group **testPower**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R5 | R5/testPower/testPowerEmpty | dict | {}.power(2).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPower/testPowerEmpty | model | {}.power(2).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPower/testPowerEmpty2 | dict | {}.power({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPower/testPowerEmpty2 | model | {}.power({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPower/testPowerEmpty3 | dict | 2.5.power({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testPower/testPowerEmpty3 | model | 2.5.power({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testPrecedence

## Summary

Investigate recorded FHIRPath failures in upstream group **testPrecedence**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testPrecedence/testPrecedence1 | dict | -1.convertsToInteger() | [] | execution | null | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testPrecedence/testPrecedence1 | model | -1.convertsToInteger() | [] | execution | null | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testPrecedence/testPrecedence2 | dict | 1+2*3+4 = 11 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testPrecedence/testPrecedence2 | model | 1+2*3+4 = 11 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testPrecedence/testPrecedence3 | dict | 1 &gt; 2 is Boolean | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | execution | null | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testPrecedence/testPrecedence3 | model | 1 &gt; 2 is Boolean | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | execution | null | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4 | R4/testPrecedence/testPrecedence4 | dict | (1 &#124; 1 is Integer).count() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testPrecedence/testPrecedence4 | model | (1 &#124; 1 is Integer).count() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testPrecedence/testPrecedence1 | dict | -1.convertsToInteger() | [] | execution | null | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testPrecedence/testPrecedence1 | model | -1.convertsToInteger() | [] | execution | null | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testPrecedence/testPrecedence2 | dict | 1+2*3+4 = 11 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testPrecedence/testPrecedence2 | model | 1+2*3+4 = 11 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testPrecedence/testPrecedence3 | dict | 1 &gt; 2 is Boolean | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | execution | null | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testPrecedence/testPrecedence3 | model | 1 &gt; 2 is Boolean | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | execution | null | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R4B | R4B/testPrecedence/testPrecedence4 | dict | (1 &#124; 1 is Integer).count() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testPrecedence/testPrecedence4 | model | (1 &#124; 1 is Integer).count() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testPrecedence/testPrecedence1 | dict | -1.convertsToInteger() | [] | execution | null | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testPrecedence/testPrecedence1 | model | -1.convertsToInteger() | [] | execution | null | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testPrecedence/testPrecedence2 | dict | 1+2*3+4 = 11 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testPrecedence/testPrecedence2 | model | 1+2*3+4 = 11 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testPrecedence/testPrecedence3 | dict | 1 &gt; 2 is Boolean | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | execution | null | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testPrecedence/testPrecedence3 | model | 1 &gt; 2 is Boolean | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | execution | null | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testPrecedence/testPrecedence4 | dict | (1 &#124; 1 is Integer).count() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testPrecedence/testPrecedence4 | model | (1 &#124; 1 is Integer).count() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;2&quot;}] | null | null | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testQuantity

## Summary

Investigate recorded FHIRPath failures in upstream group **testQuantity**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testQuantity/testQuantity4 | dict | 4 &#x27;g&#x27; ~ 4040 &#x27;mg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testQuantity/testQuantity4 | model | 4 &#x27;g&#x27; ~ 4040 &#x27;mg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testQuantity/testQuantity9 | dict | 2.0 &#x27;cm&#x27; * 2.0 &#x27;m&#x27; = 0.040 &#x27;m2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | .pyenv/lib/python3.12/site-packages/pint/facets/plain/registry.py:678: UndefinedUnitError |
| R4 | R4/testQuantity/testQuantity9 | model | 2.0 &#x27;cm&#x27; * 2.0 &#x27;m&#x27; = 0.040 &#x27;m2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | .pyenv/lib/python3.12/site-packages/pint/facets/plain/registry.py:678: UndefinedUnitError |
| R4B | R4B/testQuantity/testQuantity4 | dict | 4 &#x27;g&#x27; ~ 4040 &#x27;mg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testQuantity/testQuantity4 | model | 4 &#x27;g&#x27; ~ 4040 &#x27;mg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testQuantity/testQuantity9 | dict | 2.0 &#x27;cm&#x27; * 2.0 &#x27;m&#x27; = 0.040 &#x27;m2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | .pyenv/lib/python3.12/site-packages/pint/facets/plain/registry.py:678: UndefinedUnitError |
| R4B | R4B/testQuantity/testQuantity9 | model | 2.0 &#x27;cm&#x27; * 2.0 &#x27;m&#x27; = 0.040 &#x27;m2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | .pyenv/lib/python3.12/site-packages/pint/facets/plain/registry.py:678: UndefinedUnitError |
| R5 | R5/testQuantity/testQuantity4 | dict | 4 &#x27;g&#x27; ~ 4040 &#x27;mg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testQuantity/testQuantity4 | model | 4 &#x27;g&#x27; ~ 4040 &#x27;mg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testQuantity/testQuantity9 | dict | 2.0 &#x27;cm&#x27; * 2.0 &#x27;m&#x27; = 0.040 &#x27;m2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | .pyenv/lib/python3.12/site-packages/pint/facets/plain/registry.py:678: UndefinedUnitError |
| R5 | R5/testQuantity/testQuantity9 | model | 2.0 &#x27;cm&#x27; * 2.0 &#x27;m&#x27; = 0.040 &#x27;m2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | .pyenv/lib/python3.12/site-packages/pint/facets/plain/registry.py:678: UndefinedUnitError |


---

# Investigate FHIRPath conformance failures: testQuantityUnitComparison

## Summary

Investigate recorded FHIRPath failures in upstream group **testQuantityUnitComparison**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testQuantityUnitComparison/testQuantityNoUnitEqual | dict | Parameters.parameter[0].value = Parameters.parameter[1].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-quantities.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testQuantityUnitComparison/testQuantityNoUnitVsUnitEquivalent | dict | Parameters.parameter[0].value ~ Parameters.parameter[2].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | parameters-example-quantities.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testQuantityUnitComparison/testQuantityUnitTextEqual | dict | Parameters.parameter[2].value = Parameters.parameter[3].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-quantities.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testQuantityUnitComparison/testQuantityUnitVsNoUnitEquivalent | dict | Parameters.parameter[2].value ~ Parameters.parameter[0].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | parameters-example-quantities.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testQuantityUnitComparison/testQuantityNoUnitEqual | dict | Parameters.parameter[0].value = Parameters.parameter[1].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-quantities.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testQuantityUnitComparison/testQuantityNoUnitVsUnitEquivalent | dict | Parameters.parameter[0].value ~ Parameters.parameter[2].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | parameters-example-quantities.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testQuantityUnitComparison/testQuantityUnitTextEqual | dict | Parameters.parameter[2].value = Parameters.parameter[3].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-quantities.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testQuantityUnitComparison/testQuantityUnitVsNoUnitEquivalent | dict | Parameters.parameter[2].value ~ Parameters.parameter[0].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | parameters-example-quantities.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testQuantityUnitComparison/testQuantityNoUnitEqual | dict | Parameters.parameter[0].value = Parameters.parameter[1].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-quantities.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testQuantityUnitComparison/testQuantityNoUnitVsUnitEquivalent | dict | Parameters.parameter[0].value ~ Parameters.parameter[2].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | parameters-example-quantities.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testQuantityUnitComparison/testQuantityUnitTextEqual | dict | Parameters.parameter[2].value = Parameters.parameter[3].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-quantities.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testQuantityUnitComparison/testQuantityUnitVsNoUnitEquivalent | dict | Parameters.parameter[2].value ~ Parameters.parameter[0].value | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | parameters-example-quantities.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testRepeat

## Summary

Investigate recorded FHIRPath failures in upstream group **testRepeat**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testRepeat/testRepeat1 | dict | ValueSet.expansion.repeat(contains).count() = 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testRepeat/testRepeat1 | model | ValueSet.expansion.repeat(contains).count() = 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testRepeat/testRepeat5 | dict | Patient.name.repeat(&#x27;test&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | !!! Recursion detected (same locals &amp; position) |
| R4 | R4/testRepeat/testRepeat5 | model | Patient.name.repeat(&#x27;test&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | !!! Recursion detected (same locals &amp; position) |
| R4 | R4/testRepeat/testRepeat6 | dict | (1 &#124; 2).repeat($this).count() = 2 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | !!! Recursion detected (same locals &amp; position) |
| R4 | R4/testRepeat/testRepeat6 | model | (1 &#124; 2).repeat($this).count() = 2 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | !!! Recursion detected (same locals &amp; position) |
| R4B | R4B/testRepeat/testRepeat1 | dict | ValueSet.expansion.repeat(contains).count() = 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testRepeat/testRepeat1 | model | ValueSet.expansion.repeat(contains).count() = 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testRepeat/testRepeat5 | dict | Patient.name.repeat(&#x27;test&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | !!! Recursion detected (same locals &amp; position) |
| R4B | R4B/testRepeat/testRepeat5 | model | Patient.name.repeat(&#x27;test&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | !!! Recursion detected (same locals &amp; position) |
| R4B | R4B/testRepeat/testRepeat6 | dict | (1 &#124; 2).repeat($this).count() = 2 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | !!! Recursion detected (same locals &amp; position) |
| R4B | R4B/testRepeat/testRepeat6 | model | (1 &#124; 2).repeat($this).count() = 2 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | !!! Recursion detected (same locals &amp; position) |
| R5 | R5/testRepeat/testRepeat1 | dict | ValueSet.expansion.repeat(contains).count() = 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testRepeat/testRepeat1 | model | ValueSet.expansion.repeat(contains).count() = 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | valueset-example-expansion.xml | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testRepeat/testRepeat5 | dict | Patient.name.repeat(&#x27;test&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | !!! Recursion detected (same locals &amp; position) |
| R5 | R5/testRepeat/testRepeat5 | model | Patient.name.repeat(&#x27;test&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;test&quot;}] | null | patient-example.xml | null | !!! Recursion detected (same locals &amp; position) |
| R5 | R5/testRepeat/testRepeat6 | dict | (1 &#124; 2).repeat($this).count() = 2 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | !!! Recursion detected (same locals &amp; position) |
| R5 | R5/testRepeat/testRepeat6 | model | (1 &#124; 2).repeat($this).count() = 2 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | !!! Recursion detected (same locals &amp; position) |


---

# Investigate FHIRPath conformance failures: testReplace

## Summary

Investigate recorded FHIRPath failures in upstream group **testReplace**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testReplace/testReplace4 | dict | {}.replace(&#x27;234&#x27;, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testReplace/testReplace4 | model | {}.replace(&#x27;234&#x27;, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testReplace/testReplace5 | dict | &#x27;123&#x27;.replace({}, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testReplace/testReplace5 | model | &#x27;123&#x27;.replace({}, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testReplace/testReplace6 | dict | &#x27;123&#x27;.replace(&#x27;2&#x27;, {}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testReplace/testReplace6 | model | &#x27;123&#x27;.replace(&#x27;2&#x27;, {}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testReplace/testReplace4 | dict | {}.replace(&#x27;234&#x27;, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testReplace/testReplace4 | model | {}.replace(&#x27;234&#x27;, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testReplace/testReplace5 | dict | &#x27;123&#x27;.replace({}, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testReplace/testReplace5 | model | &#x27;123&#x27;.replace({}, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testReplace/testReplace6 | dict | &#x27;123&#x27;.replace(&#x27;2&#x27;, {}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testReplace/testReplace6 | model | &#x27;123&#x27;.replace(&#x27;2&#x27;, {}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testReplace/testReplace4 | dict | {}.replace(&#x27;234&#x27;, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testReplace/testReplace4 | model | {}.replace(&#x27;234&#x27;, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testReplace/testReplace5 | dict | &#x27;123&#x27;.replace({}, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testReplace/testReplace5 | model | &#x27;123&#x27;.replace({}, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testReplace/testReplace6 | dict | &#x27;123&#x27;.replace(&#x27;2&#x27;, {}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testReplace/testReplace6 | model | &#x27;123&#x27;.replace(&#x27;2&#x27;, {}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testReplaceMatches

## Summary

Investigate recorded FHIRPath failures in upstream group **testReplaceMatches**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testReplaceMatches/testReplaceMatches2 | dict | &#x27;abc&#x27;.replaceMatches(&#x27;&#x27;, &#x27;x&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;abc&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testReplaceMatches/testReplaceMatches2 | model | &#x27;abc&#x27;.replaceMatches(&#x27;&#x27;, &#x27;x&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;abc&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testReplaceMatches/testReplaceMatches4 | dict | {}.replaceMatches(&#x27;234&#x27;, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testReplaceMatches/testReplaceMatches4 | model | {}.replaceMatches(&#x27;234&#x27;, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testReplaceMatches/testReplaceMatches5 | dict | &#x27;123&#x27;.replaceMatches({}, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testReplaceMatches/testReplaceMatches5 | model | &#x27;123&#x27;.replaceMatches({}, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testReplaceMatches/testReplaceMatches6 | dict | &#x27;123&#x27;.replaceMatches(&#x27;2&#x27;, {}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testReplaceMatches/testReplaceMatches6 | model | &#x27;123&#x27;.replaceMatches(&#x27;2&#x27;, {}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testReplaceMatches/testReplaceMatches2 | dict | &#x27;abc&#x27;.replaceMatches(&#x27;&#x27;, &#x27;x&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;abc&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testReplaceMatches/testReplaceMatches2 | model | &#x27;abc&#x27;.replaceMatches(&#x27;&#x27;, &#x27;x&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;abc&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testReplaceMatches/testReplaceMatches4 | dict | {}.replaceMatches(&#x27;234&#x27;, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testReplaceMatches/testReplaceMatches4 | model | {}.replaceMatches(&#x27;234&#x27;, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testReplaceMatches/testReplaceMatches5 | dict | &#x27;123&#x27;.replaceMatches({}, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testReplaceMatches/testReplaceMatches5 | model | &#x27;123&#x27;.replaceMatches({}, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testReplaceMatches/testReplaceMatches6 | dict | &#x27;123&#x27;.replaceMatches(&#x27;2&#x27;, {}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testReplaceMatches/testReplaceMatches6 | model | &#x27;123&#x27;.replaceMatches(&#x27;2&#x27;, {}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testReplaceMatches/testReplaceMatches2 | dict | &#x27;abc&#x27;.replaceMatches(&#x27;&#x27;, &#x27;x&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;abc&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testReplaceMatches/testReplaceMatches2 | model | &#x27;abc&#x27;.replaceMatches(&#x27;&#x27;, &#x27;x&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;abc&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testReplaceMatches/testReplaceMatches4 | dict | {}.replaceMatches(&#x27;234&#x27;, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testReplaceMatches/testReplaceMatches4 | model | {}.replaceMatches(&#x27;234&#x27;, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testReplaceMatches/testReplaceMatches5 | dict | &#x27;123&#x27;.replaceMatches({}, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testReplaceMatches/testReplaceMatches5 | model | &#x27;123&#x27;.replaceMatches({}, &#x27;X&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testReplaceMatches/testReplaceMatches6 | dict | &#x27;123&#x27;.replaceMatches(&#x27;2&#x27;, {}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testReplaceMatches/testReplaceMatches6 | model | &#x27;123&#x27;.replaceMatches(&#x27;2&#x27;, {}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testRound

## Summary

Investigate recorded FHIRPath failures in upstream group **testRound**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testRound/testRound1 | dict | 1.round() = 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testRound/testRound1 | model | 1.round() = 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testRound/testRound1 | dict | 1.round() = 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testRound/testRound1 | model | 1.round() = 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testRound/testRound1 | dict | 1.round() = 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testRound/testRound1 | model | 1.round() = 1 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testRound/testRoundEmpty | dict | {}.round().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testRound/testRoundEmpty | model | {}.round().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testSkip

## Summary

Investigate recorded FHIRPath failures in upstream group **testSkip**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testSkip/testSkip3 | dict | Patient.name.skip(1).given.trace(&#x27;test&#x27;) = &#x27;Jim&#x27; &#124; &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSkip/testSkip3 | model | Patient.name.skip(1).given.trace(&#x27;test&#x27;) = &#x27;Jim&#x27; &#124; &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSkip/testSkip5 | dict | Patient.name.skip(-1).count() = Patient.name.count() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSkip/testSkip5 | model | Patient.name.skip(-1).count() = Patient.name.count() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSkip/testSkip6 | dict | Patient.name.skip(0).count() = Patient.name.count() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSkip/testSkip6 | model | Patient.name.skip(0).count() = Patient.name.count() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSkip/testSkip7 | dict | (0 &#124; 1 &#124; 2).skip({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSkip/testSkip7 | model | (0 &#124; 1 &#124; 2).skip({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSkip/testSkip8 | dict | {}.skip({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSkip/testSkip8 | model | {}.skip({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSkip/testSkip3 | dict | Patient.name.skip(1).given.trace(&#x27;test&#x27;) = &#x27;Jim&#x27; &#124; &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSkip/testSkip3 | model | Patient.name.skip(1).given.trace(&#x27;test&#x27;) = &#x27;Jim&#x27; &#124; &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSkip/testSkip5 | dict | Patient.name.skip(-1).count() = Patient.name.count() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSkip/testSkip5 | model | Patient.name.skip(-1).count() = Patient.name.count() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSkip/testSkip6 | dict | Patient.name.skip(0).count() = Patient.name.count() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSkip/testSkip6 | model | Patient.name.skip(0).count() = Patient.name.count() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSkip/testSkip7 | dict | (0 &#124; 1 &#124; 2).skip({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSkip/testSkip7 | model | (0 &#124; 1 &#124; 2).skip({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSkip/testSkip8 | dict | {}.skip({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSkip/testSkip8 | model | {}.skip({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSkip/testSkip3 | dict | Patient.name.skip(1).given.trace(&#x27;test&#x27;) = &#x27;Jim&#x27; &#124; &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSkip/testSkip3 | model | Patient.name.skip(1).given.trace(&#x27;test&#x27;) = &#x27;Jim&#x27; &#124; &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSkip/testSkip5 | dict | Patient.name.skip(-1).count() = Patient.name.count() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSkip/testSkip5 | model | Patient.name.skip(-1).count() = Patient.name.count() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSkip/testSkip6 | dict | Patient.name.skip(0).count() = Patient.name.count() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSkip/testSkip6 | model | Patient.name.skip(0).count() = Patient.name.count() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSkip/testSkip7 | dict | (0 &#124; 1 &#124; 2).skip({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSkip/testSkip7 | model | (0 &#124; 1 &#124; 2).skip({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSkip/testSkip8 | dict | {}.skip({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSkip/testSkip8 | model | {}.skip({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testSort

## Summary

Investigate recorded FHIRPath failures in upstream group **testSort**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testSort/testSort1 | dict | (1 &#124; 2 &#124; 3).sort() = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort1 | model | (1 &#124; 2 &#124; 3).sort() = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort10 | dict | Patient.name.sort(-family, -given.first()).first().use = &#x27;usual&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort10 | model | Patient.name.sort(-family, -given.first()).first().use = &#x27;usual&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort2 | dict | (3 &#124; 2 &#124; 1).sort() = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort2 | model | (3 &#124; 2 &#124; 1).sort() = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort3 | dict | (1 &#124; 2 &#124; 3).sort($this) = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort3 | model | (1 &#124; 2 &#124; 3).sort($this) = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort4 | dict | (3 &#124; 2 &#124; 1).sort($this) = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort4 | model | (3 &#124; 2 &#124; 1).sort($this) = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort5 | dict | (1 &#124; 2 &#124; 3).sort(-$this) = (3 &#124; 2 &#124; 1) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort5 | model | (1 &#124; 2 &#124; 3).sort(-$this) = (3 &#124; 2 &#124; 1) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort6 | dict | (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;).sort($this) = (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort6 | model | (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;).sort($this) = (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort7 | dict | (&#x27;c&#x27; &#124; &#x27;b&#x27; &#124; &#x27;a&#x27;).sort($this) = (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort7 | model | (&#x27;c&#x27; &#124; &#x27;b&#x27; &#124; &#x27;a&#x27;).sort($this) = (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort8 | dict | (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;).sort(-$this) = (&#x27;c&#x27; &#124; &#x27;b&#x27; &#124; &#x27;a&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort8 | model | (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;).sort(-$this) = (&#x27;c&#x27; &#124; &#x27;b&#x27; &#124; &#x27;a&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort9 | dict | Patient.name[0].given.sort() = (&#x27;James&#x27; &#124; &#x27;Peter&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSort/testSort9 | model | Patient.name[0].given.sort() = (&#x27;James&#x27; &#124; &#x27;Peter&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort1 | dict | (1 &#124; 2 &#124; 3).sort() = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort1 | model | (1 &#124; 2 &#124; 3).sort() = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort10 | dict | Patient.name.sort(-family, -given.first()).first().use = &#x27;usual&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort10 | model | Patient.name.sort(-family, -given.first()).first().use = &#x27;usual&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort2 | dict | (3 &#124; 2 &#124; 1).sort() = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort2 | model | (3 &#124; 2 &#124; 1).sort() = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort3 | dict | (1 &#124; 2 &#124; 3).sort($this) = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort3 | model | (1 &#124; 2 &#124; 3).sort($this) = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort4 | dict | (3 &#124; 2 &#124; 1).sort($this) = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort4 | model | (3 &#124; 2 &#124; 1).sort($this) = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort5 | dict | (1 &#124; 2 &#124; 3).sort(-$this) = (3 &#124; 2 &#124; 1) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort5 | model | (1 &#124; 2 &#124; 3).sort(-$this) = (3 &#124; 2 &#124; 1) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort6 | dict | (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;).sort($this) = (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort6 | model | (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;).sort($this) = (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort7 | dict | (&#x27;c&#x27; &#124; &#x27;b&#x27; &#124; &#x27;a&#x27;).sort($this) = (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort7 | model | (&#x27;c&#x27; &#124; &#x27;b&#x27; &#124; &#x27;a&#x27;).sort($this) = (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort8 | dict | (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;).sort(-$this) = (&#x27;c&#x27; &#124; &#x27;b&#x27; &#124; &#x27;a&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort8 | model | (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;).sort(-$this) = (&#x27;c&#x27; &#124; &#x27;b&#x27; &#124; &#x27;a&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort9 | dict | Patient.name[0].given.sort() = (&#x27;James&#x27; &#124; &#x27;Peter&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSort/testSort9 | model | Patient.name[0].given.sort() = (&#x27;James&#x27; &#124; &#x27;Peter&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort1 | dict | (1 &#124; 2 &#124; 3).sort() = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort1 | model | (1 &#124; 2 &#124; 3).sort() = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort10 | dict | Patient.name.sort(-family, -given.first()).first().use = &#x27;usual&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort10 | model | Patient.name.sort(-family, -given.first()).first().use = &#x27;usual&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort2 | dict | (3 &#124; 2 &#124; 1).sort() = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort2 | model | (3 &#124; 2 &#124; 1).sort() = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort3 | dict | (1 &#124; 2 &#124; 3).sort($this) = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort3 | model | (1 &#124; 2 &#124; 3).sort($this) = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort4 | dict | (3 &#124; 2 &#124; 1).sort($this) = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort4 | model | (3 &#124; 2 &#124; 1).sort($this) = (1 &#124; 2 &#124; 3) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort5 | dict | (1 &#124; 2 &#124; 3).sort(-$this) = (3 &#124; 2 &#124; 1) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort5 | model | (1 &#124; 2 &#124; 3).sort(-$this) = (3 &#124; 2 &#124; 1) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort6 | dict | (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;).sort($this) = (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort6 | model | (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;).sort($this) = (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort7 | dict | (&#x27;c&#x27; &#124; &#x27;b&#x27; &#124; &#x27;a&#x27;).sort($this) = (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort7 | model | (&#x27;c&#x27; &#124; &#x27;b&#x27; &#124; &#x27;a&#x27;).sort($this) = (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort8 | dict | (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;).sort(-$this) = (&#x27;c&#x27; &#124; &#x27;b&#x27; &#124; &#x27;a&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort8 | model | (&#x27;a&#x27; &#124; &#x27;b&#x27; &#124; &#x27;c&#x27;).sort(-$this) = (&#x27;c&#x27; &#124; &#x27;b&#x27; &#124; &#x27;a&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort9 | dict | Patient.name[0].given.sort() = (&#x27;James&#x27; &#124; &#x27;Peter&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSort/testSort9 | model | Patient.name[0].given.sort() = (&#x27;James&#x27; &#124; &#x27;Peter&#x27;) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testSplit

## Summary

Investigate recorded FHIRPath failures in upstream group **testSplit**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testSplit/testSplit1 | dict | &#x27;Peter,James,Jim,Peter,James&#x27;.split(&#x27;,&#x27;).count() = 5 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSplit/testSplit1 | model | &#x27;Peter,James,Jim,Peter,James&#x27;.split(&#x27;,&#x27;).count() = 5 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSplit/testSplit2 | dict | &#x27;A,,C&#x27;.split(&#x27;,&#x27;).join(&#x27;,&#x27;) = &#x27;A,,C&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSplit/testSplit2 | model | &#x27;A,,C&#x27;.split(&#x27;,&#x27;).join(&#x27;,&#x27;) = &#x27;A,,C&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSplit/testSplit3 | dict | &#x27;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&#x27;.split(&#x27;[stop]&#x27;).trace(&#x27;n&#x27;).count() = 9 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSplit/testSplit3 | model | &#x27;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&#x27;.split(&#x27;[stop]&#x27;).trace(&#x27;n&#x27;).count() = 9 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSplit/testSplit4 | dict | &#x27;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&#x27;.split(&#x27;[stop]&#x27;).join(&#x27;[stop]&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSplit/testSplit4 | model | &#x27;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&#x27;.split(&#x27;[stop]&#x27;).join(&#x27;[stop]&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSplit/testSplit5 | dict | &#x27;fr-BE&#x27;.split(&#x27;-&#x27;).first() = &#x27;fr&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSplit/testSplit5 | model | &#x27;fr-BE&#x27;.split(&#x27;-&#x27;).first() = &#x27;fr&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSplit/testSplit6 | dict | &#x27;fr-BE&#x27;.split(&#x27;-&#x27;).last() = &#x27;BE&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSplit/testSplit6 | model | &#x27;fr-BE&#x27;.split(&#x27;-&#x27;).last() = &#x27;BE&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSplit/testSplit7 | dict | &#x27;a-b-c&#x27;.split(&#x27;-&#x27;).skip(1).first() = &#x27;b&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSplit/testSplit7 | model | &#x27;a-b-c&#x27;.split(&#x27;-&#x27;).skip(1).first() = &#x27;b&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSplit/testSplit8 | dict | &#x27;a-b-c&#x27;.split(&#x27;-&#x27;).take(2).join(&#x27;-&#x27;) = &#x27;a-b&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSplit/testSplit8 | model | &#x27;a-b-c&#x27;.split(&#x27;-&#x27;).take(2).join(&#x27;-&#x27;) = &#x27;a-b&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit1 | dict | &#x27;Peter,James,Jim,Peter,James&#x27;.split(&#x27;,&#x27;).count() = 5 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit1 | model | &#x27;Peter,James,Jim,Peter,James&#x27;.split(&#x27;,&#x27;).count() = 5 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit2 | dict | &#x27;A,,C&#x27;.split(&#x27;,&#x27;).join(&#x27;,&#x27;) = &#x27;A,,C&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit2 | model | &#x27;A,,C&#x27;.split(&#x27;,&#x27;).join(&#x27;,&#x27;) = &#x27;A,,C&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit3 | dict | &#x27;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&#x27;.split(&#x27;[stop]&#x27;).trace(&#x27;n&#x27;).count() = 9 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit3 | model | &#x27;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&#x27;.split(&#x27;[stop]&#x27;).trace(&#x27;n&#x27;).count() = 9 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit4 | dict | &#x27;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&#x27;.split(&#x27;[stop]&#x27;).join(&#x27;[stop]&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit4 | model | &#x27;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&#x27;.split(&#x27;[stop]&#x27;).join(&#x27;[stop]&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit5 | dict | &#x27;fr-BE&#x27;.split(&#x27;-&#x27;).first() = &#x27;fr&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit5 | model | &#x27;fr-BE&#x27;.split(&#x27;-&#x27;).first() = &#x27;fr&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit6 | dict | &#x27;fr-BE&#x27;.split(&#x27;-&#x27;).last() = &#x27;BE&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit6 | model | &#x27;fr-BE&#x27;.split(&#x27;-&#x27;).last() = &#x27;BE&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit7 | dict | &#x27;a-b-c&#x27;.split(&#x27;-&#x27;).skip(1).first() = &#x27;b&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit7 | model | &#x27;a-b-c&#x27;.split(&#x27;-&#x27;).skip(1).first() = &#x27;b&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit8 | dict | &#x27;a-b-c&#x27;.split(&#x27;-&#x27;).take(2).join(&#x27;-&#x27;) = &#x27;a-b&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSplit/testSplit8 | model | &#x27;a-b-c&#x27;.split(&#x27;-&#x27;).take(2).join(&#x27;-&#x27;) = &#x27;a-b&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit1 | dict | &#x27;Peter,James,Jim,Peter,James&#x27;.split(&#x27;,&#x27;).count() = 5 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit1 | model | &#x27;Peter,James,Jim,Peter,James&#x27;.split(&#x27;,&#x27;).count() = 5 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit2 | dict | &#x27;A,,C&#x27;.split(&#x27;,&#x27;).join(&#x27;,&#x27;) = &#x27;A,,C&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit2 | model | &#x27;A,,C&#x27;.split(&#x27;,&#x27;).join(&#x27;,&#x27;) = &#x27;A,,C&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit3 | dict | &#x27;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&#x27;.split(&#x27;[stop]&#x27;).trace(&#x27;n&#x27;).count() = 9 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit3 | model | &#x27;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&#x27;.split(&#x27;[stop]&#x27;).trace(&#x27;n&#x27;).count() = 9 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit4 | dict | &#x27;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&#x27;.split(&#x27;[stop]&#x27;).join(&#x27;[stop]&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit4 | model | &#x27;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&#x27;.split(&#x27;[stop]&#x27;).join(&#x27;[stop]&#x27;) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;[stop]ONE[stop][stop]TWO[stop][stop][stop]THREE[stop][stop]&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit5 | dict | &#x27;fr-BE&#x27;.split(&#x27;-&#x27;).first() = &#x27;fr&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit5 | model | &#x27;fr-BE&#x27;.split(&#x27;-&#x27;).first() = &#x27;fr&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit6 | dict | &#x27;fr-BE&#x27;.split(&#x27;-&#x27;).last() = &#x27;BE&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit6 | model | &#x27;fr-BE&#x27;.split(&#x27;-&#x27;).last() = &#x27;BE&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit7 | dict | &#x27;a-b-c&#x27;.split(&#x27;-&#x27;).skip(1).first() = &#x27;b&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit7 | model | &#x27;a-b-c&#x27;.split(&#x27;-&#x27;).skip(1).first() = &#x27;b&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit8 | dict | &#x27;a-b-c&#x27;.split(&#x27;-&#x27;).take(2).join(&#x27;-&#x27;) = &#x27;a-b&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSplit/testSplit8 | model | &#x27;a-b-c&#x27;.split(&#x27;-&#x27;).take(2).join(&#x27;-&#x27;) = &#x27;a-b&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testSqrt

## Summary

Investigate recorded FHIRPath failures in upstream group **testSqrt**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testSqrt/testSqrt2 | dict | (-1).sqrt() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:423: ValueError |
| R4 | R4/testSqrt/testSqrt2 | model | (-1).sqrt() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:423: ValueError |
| R4B | R4B/testSqrt/testSqrt2 | dict | (-1).sqrt() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:423: ValueError |
| R4B | R4B/testSqrt/testSqrt2 | model | (-1).sqrt() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:423: ValueError |
| R5 | R5/testSqrt/testSqrt2 | dict | (-1).sqrt() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:423: ValueError |
| R5 | R5/testSqrt/testSqrt2 | model | (-1).sqrt() | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/math.py:423: ValueError |
| R5 | R5/testSqrt/testSqrtEmpty | dict | {}.sqrt().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSqrt/testSqrtEmpty | model | {}.sqrt().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testStartsWith

## Summary

Investigate recorded FHIRPath failures in upstream group **testStartsWith**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testStartsWith/testStartsWith11 | dict | {}.startsWith(&#x27;&#x27;).exists() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testStartsWith/testStartsWith11 | model | {}.startsWith(&#x27;&#x27;).exists() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testStartsWith/testStartsWith8 | dict | {}.startsWith(&#x27;1&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testStartsWith/testStartsWith8 | model | {}.startsWith(&#x27;1&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testStartsWith/testStartsWith9 | dict | {}.startsWith(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testStartsWith/testStartsWith9 | model | {}.startsWith(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testStartsWith/testStartsWith11 | dict | {}.startsWith(&#x27;&#x27;).exists() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testStartsWith/testStartsWith11 | model | {}.startsWith(&#x27;&#x27;).exists() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testStartsWith/testStartsWith8 | dict | {}.startsWith(&#x27;1&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testStartsWith/testStartsWith8 | model | {}.startsWith(&#x27;1&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testStartsWith/testStartsWith9 | dict | {}.startsWith(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testStartsWith/testStartsWith9 | model | {}.startsWith(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testStartsWith/testStartsWith11 | dict | {}.startsWith(&#x27;&#x27;).exists() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testStartsWith/testStartsWith11 | model | {}.startsWith(&#x27;&#x27;).exists() = false | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testStartsWith/testStartsWith12a | dict | &#x27;987654321&#x27;.startsWith(length().toString()) | [] | semantic | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testStartsWith/testStartsWith12a | model | &#x27;987654321&#x27;.startsWith(length().toString()) | [] | semantic | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testStartsWith/testStartsWith8 | dict | {}.startsWith(&#x27;1&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testStartsWith/testStartsWith8 | model | {}.startsWith(&#x27;1&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testStartsWith/testStartsWith9 | dict | {}.startsWith(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testStartsWith/testStartsWith9 | model | {}.startsWith(&#x27;&#x27;).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testSubSetOf

## Summary

Investigate recorded FHIRPath failures in upstream group **testSubSetOf**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testSubSetOf/testSubSetOf1 | dict | Patient.name.first().subsetOf($this.name) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSubSetOf/testSubSetOf1 | model | Patient.name.first().subsetOf($this.name) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSubSetOf/testSubSetOf3 | dict | supportingInfo.where(category.coding.code = &#x27;additionalbodysite&#x27;).sequence.subsetOf($this.item.informationSequence) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | explanationofbenefit-example.json | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4 | R4/testSubSetOf/testSubSetOf3 | model | supportingInfo.where(category.coding.code = &#x27;additionalbodysite&#x27;).sequence.subsetOf($this.item.informationSequence) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | explanationofbenefit-example.json | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R4B | R4B/testSubSetOf/testSubSetOf1 | dict | Patient.name.first().subsetOf($this.name) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSubSetOf/testSubSetOf1 | model | Patient.name.first().subsetOf($this.name) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSubSetOf/testSubSetOf3 | dict | supportingInfo.where(category.coding.code = &#x27;additionalbodysite&#x27;).sequence.subsetOf($this.item.informationSequence) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | explanationofbenefit-example.json | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSubSetOf/testSubSetOf3 | model | supportingInfo.where(category.coding.code = &#x27;additionalbodysite&#x27;).sequence.subsetOf($this.item.informationSequence) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | explanationofbenefit-example.json | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSubSetOf/testSubSetOf1 | dict | Patient.name.first().subsetOf($this.name) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSubSetOf/testSubSetOf1 | model | Patient.name.first().subsetOf($this.name) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSubSetOf/testSubSetOf3 | dict | supportingInfo.where(category.coding.code = &#x27;additionalbodysite&#x27;).sequence.subsetOf($this.item.informationSequence) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | explanationofbenefit-example.json | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |
| R5 | R5/testSubSetOf/testSubSetOf3 | model | supportingInfo.where(category.coding.code = &#x27;additionalbodysite&#x27;).sequence.subsetOf($this.item.informationSequence) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | explanationofbenefit-example.json | null | fhircraft/fhir/resources/base/models.py:372: ValidationError |


---

# Investigate FHIRPath conformance failures: testSubstring

## Summary

Investigate recorded FHIRPath failures in upstream group **testSubstring**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testSubstring/testSubstring11 | dict | {}.substring({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSubstring/testSubstring11 | model | {}.substring({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSubstring/testSubstring12 | dict | &#x27;string&#x27;.substring({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSubstring/testSubstring12 | model | &#x27;string&#x27;.substring({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSubstring/testSubstring13 | dict | &#x27;abcdefg&#x27;.substring(3, -1) = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSubstring/testSubstring13 | model | &#x27;abcdefg&#x27;.substring(3, -1) = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSubstring/testSubstring14 | dict | &#x27;abcdefg&#x27;.substring(0, -1) = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSubstring/testSubstring14 | model | &#x27;abcdefg&#x27;.substring(0, -1) = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSubstring/testSubstring17 | dict | &#x27;abcdefg&#x27;.substring(3, {}) = &#x27;defg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/strings.py:226: TypeError |
| R4 | R4/testSubstring/testSubstring17 | model | &#x27;abcdefg&#x27;.substring(3, {}) = &#x27;defg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/strings.py:226: TypeError |
| R4 | R4/testSubstring/testSubstring18 | dict | &#x27;abcdefg&#x27;.substring(0, {}) = &#x27;abcdefg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/strings.py:226: TypeError |
| R4 | R4/testSubstring/testSubstring18 | model | &#x27;abcdefg&#x27;.substring(0, {}) = &#x27;abcdefg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/strings.py:226: TypeError |
| R4 | R4/testSubstring/testSubstring2 | dict | &#x27;12345&#x27;.substring(2,1) = &#x27;3&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSubstring/testSubstring2 | model | &#x27;12345&#x27;.substring(2,1) = &#x27;3&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSubstring/testSubstring5 | dict | &#x27;12345&#x27;.substring(-1).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSubstring/testSubstring5 | model | &#x27;12345&#x27;.substring(-1).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSubstring/testSubstring9 | dict | {}.substring(25).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testSubstring/testSubstring9 | model | {}.substring(25).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSubstring/testSubstring11 | dict | {}.substring({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSubstring/testSubstring11 | model | {}.substring({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSubstring/testSubstring12 | dict | &#x27;string&#x27;.substring({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSubstring/testSubstring12 | model | &#x27;string&#x27;.substring({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSubstring/testSubstring13 | dict | &#x27;abcdefg&#x27;.substring(3, -1) = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSubstring/testSubstring13 | model | &#x27;abcdefg&#x27;.substring(3, -1) = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSubstring/testSubstring14 | dict | &#x27;abcdefg&#x27;.substring(0, -1) = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSubstring/testSubstring14 | model | &#x27;abcdefg&#x27;.substring(0, -1) = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSubstring/testSubstring17 | dict | &#x27;abcdefg&#x27;.substring(3, {}) = &#x27;defg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/strings.py:226: TypeError |
| R4B | R4B/testSubstring/testSubstring17 | model | &#x27;abcdefg&#x27;.substring(3, {}) = &#x27;defg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/strings.py:226: TypeError |
| R4B | R4B/testSubstring/testSubstring18 | dict | &#x27;abcdefg&#x27;.substring(0, {}) = &#x27;abcdefg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/strings.py:226: TypeError |
| R4B | R4B/testSubstring/testSubstring18 | model | &#x27;abcdefg&#x27;.substring(0, {}) = &#x27;abcdefg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/strings.py:226: TypeError |
| R4B | R4B/testSubstring/testSubstring2 | dict | &#x27;12345&#x27;.substring(2,1) = &#x27;3&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSubstring/testSubstring2 | model | &#x27;12345&#x27;.substring(2,1) = &#x27;3&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSubstring/testSubstring5 | dict | &#x27;12345&#x27;.substring(-1).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSubstring/testSubstring5 | model | &#x27;12345&#x27;.substring(-1).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSubstring/testSubstring9 | dict | {}.substring(25).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testSubstring/testSubstring9 | model | {}.substring(25).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSubstring/testSubstring10 | dict | Patient.name.family.first().select(substring(2, length()-5)) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;alm&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSubstring/testSubstring10 | model | Patient.name.family.first().select(substring(2, length()-5)) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;alm&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSubstring/testSubstring10a | dict | Patient.name.family.first().substring(2, length()-5) | [] | semantic | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testSubstring/testSubstring10a | model | Patient.name.family.first().substring(2, length()-5) | [] | semantic | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:42: Failed |
| R5 | R5/testSubstring/testSubstring11 | dict | {}.substring({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSubstring/testSubstring11 | model | {}.substring({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSubstring/testSubstring12 | dict | &#x27;string&#x27;.substring({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSubstring/testSubstring12 | model | &#x27;string&#x27;.substring({}).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSubstring/testSubstring13 | dict | &#x27;abcdefg&#x27;.substring(3, -1) = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSubstring/testSubstring13 | model | &#x27;abcdefg&#x27;.substring(3, -1) = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSubstring/testSubstring14 | dict | &#x27;abcdefg&#x27;.substring(0, -1) = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSubstring/testSubstring14 | model | &#x27;abcdefg&#x27;.substring(0, -1) = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSubstring/testSubstring17 | dict | &#x27;abcdefg&#x27;.substring(3, {}) = &#x27;defg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/strings.py:226: TypeError |
| R5 | R5/testSubstring/testSubstring17 | model | &#x27;abcdefg&#x27;.substring(3, {}) = &#x27;defg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/strings.py:226: TypeError |
| R5 | R5/testSubstring/testSubstring18 | dict | &#x27;abcdefg&#x27;.substring(0, {}) = &#x27;abcdefg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/strings.py:226: TypeError |
| R5 | R5/testSubstring/testSubstring18 | model | &#x27;abcdefg&#x27;.substring(0, {}) = &#x27;abcdefg&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/strings.py:226: TypeError |
| R5 | R5/testSubstring/testSubstring19 | dict | &#x27;abcdefghijklmnopqrstuvwxyz&#x27;.substring(Appointment.minutesDuration) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;pqrstuvwxyz&quot;}] | null | appointment-examplereq.json | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSubstring/testSubstring19 | model | &#x27;abcdefghijklmnopqrstuvwxyz&#x27;.substring(Appointment.minutesDuration) | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;pqrstuvwxyz&quot;}] | null | appointment-examplereq.json | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSubstring/testSubstring2 | dict | &#x27;12345&#x27;.substring(2,1) = &#x27;3&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSubstring/testSubstring2 | model | &#x27;12345&#x27;.substring(2,1) = &#x27;3&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSubstring/testSubstring5 | dict | &#x27;12345&#x27;.substring(-1).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSubstring/testSubstring5 | model | &#x27;12345&#x27;.substring(-1).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSubstring/testSubstring9 | dict | {}.substring(25).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testSubstring/testSubstring9 | model | {}.substring(25).empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testSuperSetOf

## Summary

Investigate recorded FHIRPath failures in upstream group **testSuperSetOf**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testSuperSetOf/testSuperSetOf1 | dict | Patient.name.first().supersetOf($this.name).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testSuperSetOf/testSuperSetOf1 | model | Patient.name.first().supersetOf($this.name).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSuperSetOf/testSuperSetOf1 | dict | Patient.name.first().supersetOf($this.name).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testSuperSetOf/testSuperSetOf1 | model | Patient.name.first().supersetOf($this.name).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSuperSetOf/testSuperSetOf1 | dict | Patient.name.first().supersetOf($this.name).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testSuperSetOf/testSuperSetOf1 | model | Patient.name.first().supersetOf($this.name).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testTail

## Summary

Investigate recorded FHIRPath failures in upstream group **testTail**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testTail/testTail2 | dict | Patient.name.tail().given = &#x27;Jim&#x27; &#124; &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTail/testTail2 | model | Patient.name.tail().given = &#x27;Jim&#x27; &#124; &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTail/testTail2 | dict | Patient.name.tail().given = &#x27;Jim&#x27; &#124; &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTail/testTail2 | model | Patient.name.tail().given = &#x27;Jim&#x27; &#124; &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTail/testTail2 | dict | Patient.name.tail().given = &#x27;Jim&#x27; &#124; &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTail/testTail2 | model | Patient.name.tail().given = &#x27;Jim&#x27; &#124; &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testTake

## Summary

Investigate recorded FHIRPath failures in upstream group **testTake**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testTake/testTake3 | dict | Patient.name.take(1).given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTake/testTake3 | model | Patient.name.take(1).given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTake/testTake4 | dict | Patient.name.take(2).given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; &#124; &#x27;Jim&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTake/testTake4 | model | Patient.name.take(2).given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; &#124; &#x27;Jim&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTake/testTake8 | dict | (0 &#124; 1 &#124; 2).take({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testTake/testTake8 | model | (0 &#124; 1 &#124; 2).take({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testTake/testTake9 | dict | {}.take({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testTake/testTake9 | model | {}.take({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTake/testTake3 | dict | Patient.name.take(1).given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTake/testTake3 | model | Patient.name.take(1).given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTake/testTake4 | dict | Patient.name.take(2).given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; &#124; &#x27;Jim&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTake/testTake4 | model | Patient.name.take(2).given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; &#124; &#x27;Jim&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTake/testTake8 | dict | (0 &#124; 1 &#124; 2).take({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTake/testTake8 | model | (0 &#124; 1 &#124; 2).take({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTake/testTake9 | dict | {}.take({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTake/testTake9 | model | {}.take({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTake/testTake3 | dict | Patient.name.take(1).given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTake/testTake3 | model | Patient.name.take(1).given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTake/testTake4 | dict | Patient.name.take(2).given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; &#124; &#x27;Jim&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTake/testTake4 | model | Patient.name.take(2).given = &#x27;Peter&#x27; &#124; &#x27;James&#x27; &#124; &#x27;Jim&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTake/testTake8 | dict | (0 &#124; 1 &#124; 2).take({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTake/testTake8 | model | (0 &#124; 1 &#124; 2).take({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTake/testTake9 | dict | {}.take({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTake/testTake9 | model | {}.take({}).empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testToChars

## Summary

Investigate recorded FHIRPath failures in upstream group **testToChars**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testToChars/testToChars1 | dict | &#x27;t2&#x27;.toChars() = &#x27;t&#x27; &#124; &#x27;2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testToChars/testToChars1 | model | &#x27;t2&#x27;.toChars() = &#x27;t&#x27; &#124; &#x27;2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testToChars/testToChars1 | dict | &#x27;t2&#x27;.toChars() = &#x27;t&#x27; &#124; &#x27;2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testToChars/testToChars1 | model | &#x27;t2&#x27;.toChars() = &#x27;t&#x27; &#124; &#x27;2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testToChars/testToChars1 | dict | &#x27;t2&#x27;.toChars() = &#x27;t&#x27; &#124; &#x27;2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testToChars/testToChars1 | model | &#x27;t2&#x27;.toChars() = &#x27;t&#x27; &#124; &#x27;2&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testToString

## Summary

Investigate recorded FHIRPath failures in upstream group **testToString**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testToString/testToString5 | dict | @2014-12-14.toString() = &#x27;2014-12-14&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testToString/testToString5 | model | @2014-12-14.toString() = &#x27;2014-12-14&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testToString/testToString5 | dict | @2014-12-14.toString() = &#x27;2014-12-14&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testToString/testToString5 | model | @2014-12-14.toString() = &#x27;2014-12-14&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testToString/testToString5 | dict | @2014-12-14.toString() = &#x27;2014-12-14&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testToString/testToString5 | model | @2014-12-14.toString() = &#x27;2014-12-14&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |


---

# Investigate FHIRPath conformance failures: testToday

## Summary

Investigate recorded FHIRPath failures in upstream group **testToday**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testToday/testToday1 | dict | Patient.birthDate &lt; today() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4 | R4/testToday/testToday1 | model | Patient.birthDate &lt; today() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4 | R4/testToday/testToday2 | dict | today().toString().length() = 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testToday/testToday2 | model | today().toString().length() = 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testToday/testToday1 | dict | Patient.birthDate &lt; today() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4B | R4B/testToday/testToday1 | model | Patient.birthDate &lt; today() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R4B | R4B/testToday/testToday2 | dict | today().toString().length() = 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testToday/testToday2 | model | today().toString().length() = 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testToday/testToday1 | dict | Patient.birthDate &lt; today() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testToday/testToday1 | model | Patient.birthDate &lt; today() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testToday/testToday2 | dict | today().toString().length() = 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testToday/testToday2 | model | today().toString().length() = 10 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |


---

# Investigate FHIRPath conformance failures: testTrim

## Summary

Investigate recorded FHIRPath failures in upstream group **testTrim**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testTrim/testTrim1 | dict | &#x27;123456&#x27;.trim().length() = 6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testTrim/testTrim1 | model | &#x27;123456&#x27;.trim().length() = 6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testTrim/testTrim2 | dict | &#x27;123 456&#x27;.trim().length() = 7 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testTrim/testTrim2 | model | &#x27;123 456&#x27;.trim().length() = 7 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testTrim/testTrim3 | dict | &#x27; 123456 &#x27;.trim().length() = 6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testTrim/testTrim3 | model | &#x27; 123456 &#x27;.trim().length() = 6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testTrim/testTrim4 | dict | &#x27;  &#x27;.trim().length() = 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testTrim/testTrim4 | model | &#x27;  &#x27;.trim().length() = 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testTrim/testTrim5 | dict | {}.trim().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testTrim/testTrim5 | model | {}.trim().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testTrim/testTrim6 | dict | &#x27;      &#x27;.trim() = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testTrim/testTrim6 | model | &#x27;      &#x27;.trim() = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTrim/testTrim1 | dict | &#x27;123456&#x27;.trim().length() = 6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTrim/testTrim1 | model | &#x27;123456&#x27;.trim().length() = 6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTrim/testTrim2 | dict | &#x27;123 456&#x27;.trim().length() = 7 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTrim/testTrim2 | model | &#x27;123 456&#x27;.trim().length() = 7 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTrim/testTrim3 | dict | &#x27; 123456 &#x27;.trim().length() = 6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTrim/testTrim3 | model | &#x27; 123456 &#x27;.trim().length() = 6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTrim/testTrim4 | dict | &#x27;  &#x27;.trim().length() = 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTrim/testTrim4 | model | &#x27;  &#x27;.trim().length() = 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTrim/testTrim5 | dict | {}.trim().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTrim/testTrim5 | model | {}.trim().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTrim/testTrim6 | dict | &#x27;      &#x27;.trim() = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testTrim/testTrim6 | model | &#x27;      &#x27;.trim() = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTrim/testTrim1 | dict | &#x27;123456&#x27;.trim().length() = 6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTrim/testTrim1 | model | &#x27;123456&#x27;.trim().length() = 6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTrim/testTrim2 | dict | &#x27;123 456&#x27;.trim().length() = 7 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTrim/testTrim2 | model | &#x27;123 456&#x27;.trim().length() = 7 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTrim/testTrim3 | dict | &#x27; 123456 &#x27;.trim().length() = 6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTrim/testTrim3 | model | &#x27; 123456 &#x27;.trim().length() = 6 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTrim/testTrim4 | dict | &#x27;  &#x27;.trim().length() = 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTrim/testTrim4 | model | &#x27;  &#x27;.trim().length() = 0 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTrim/testTrim5 | dict | {}.trim().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTrim/testTrim5 | model | {}.trim().empty() = true | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTrim/testTrim6 | dict | &#x27;      &#x27;.trim() = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTrim/testTrim6 | model | &#x27;      &#x27;.trim() = &#x27;&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testTruncate

## Summary

Investigate recorded FHIRPath failures in upstream group **testTruncate**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R5 | R5/testTruncate/testTruncateEmpty | dict | {}.truncate().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTruncate/testTruncateEmpty | model | {}.truncate().empty() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |


---

# Investigate FHIRPath conformance failures: testType

## Summary

Investigate recorded FHIRPath failures in upstream group **testType**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testType/testType1 | dict | 1.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType1 | model | 1.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType10 | dict | Patient.active.type().name = &#x27;boolean&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType10 | model | Patient.active.type().name = &#x27;boolean&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType12 | dict | Patient.active.is(Boolean).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testType/testType12 | model | Patient.active.is(Boolean).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testType/testType14 | dict | Patient.active.is(System.Boolean).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testType/testType15 | dict | Patient.type().namespace = &#x27;FHIR&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType15 | model | Patient.type().namespace = &#x27;FHIR&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType16 | dict | Patient.type().name = &#x27;Patient&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType16 | model | Patient.type().name = &#x27;Patient&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType1a | dict | 1.type().name = &#x27;Integer&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType1a | model | 1.type().name = &#x27;Integer&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType2 | dict | &#x27;1&#x27;.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType2 | model | &#x27;1&#x27;.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType20 | dict | Patient.ofType(Patient).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType20 | model | Patient.ofType(Patient).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType21 | dict | Patient.ofType(FHIR.Patient).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType21 | model | Patient.ofType(FHIR.Patient).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType22 | dict | Patient.is(System.Patient).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/core.py:713: NameError |
| R4 | R4/testType/testType22 | model | Patient.is(System.Patient).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/core.py:713: NameError |
| R4 | R4/testType/testType23 | dict | Patient.ofType(FHIR.`Patient`).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType23 | model | Patient.ofType(FHIR.`Patient`).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType2a | dict | &#x27;1&#x27;.type().name = &#x27;String&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType2a | model | &#x27;1&#x27;.type().name = &#x27;String&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType3 | dict | true.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType3 | model | true.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType4 | dict | true.type().name = &#x27;Boolean&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType4 | model | true.type().name = &#x27;Boolean&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType9 | dict | Patient.active.type().namespace = &#x27;FHIR&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testType9 | model | Patient.active.type().namespace = &#x27;FHIR&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testType/testTypeA | dict | Parameters.parameter[3].value.is(FHIR.decimal) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-types.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testType/testTypeA1 | dict | Parameters.parameter[0].value.is(FHIR.string) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-types.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testType/testTypeA2 | dict | Parameters.parameter[1].value.is(FHIR.integer) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-types.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testType/testTypeA3 | dict | Parameters.parameter[2].value.is(FHIR.uuid) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-types.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4 | R4/testType/testTypeA4 | dict | Parameters.parameter[2].value.is(FHIR.uri) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-types.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testType/testType1 | dict | 1.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType1 | model | 1.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType10 | dict | Patient.active.type().name = &#x27;boolean&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType10 | model | Patient.active.type().name = &#x27;boolean&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType12 | dict | Patient.active.is(Boolean).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testType/testType12 | model | Patient.active.is(Boolean).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testType/testType14 | dict | Patient.active.is(System.Boolean).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testType/testType15 | dict | Patient.type().namespace = &#x27;FHIR&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType15 | model | Patient.type().namespace = &#x27;FHIR&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType16 | dict | Patient.type().name = &#x27;Patient&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType16 | model | Patient.type().name = &#x27;Patient&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType1a | dict | 1.type().name = &#x27;Integer&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType1a | model | 1.type().name = &#x27;Integer&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType2 | dict | &#x27;1&#x27;.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType2 | model | &#x27;1&#x27;.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType20 | dict | Patient.ofType(Patient).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType20 | model | Patient.ofType(Patient).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType21 | dict | Patient.ofType(FHIR.Patient).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType21 | model | Patient.ofType(FHIR.Patient).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType22 | dict | Patient.is(System.Patient).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/core.py:713: NameError |
| R4B | R4B/testType/testType22 | model | Patient.is(System.Patient).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/core.py:713: NameError |
| R4B | R4B/testType/testType23 | dict | Patient.ofType(FHIR.`Patient`).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType23 | model | Patient.ofType(FHIR.`Patient`).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType2a | dict | &#x27;1&#x27;.type().name = &#x27;String&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType2a | model | &#x27;1&#x27;.type().name = &#x27;String&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType3 | dict | true.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType3 | model | true.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType4 | dict | true.type().name = &#x27;Boolean&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType4 | model | true.type().name = &#x27;Boolean&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType9 | dict | Patient.active.type().namespace = &#x27;FHIR&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testType9 | model | Patient.active.type().namespace = &#x27;FHIR&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testType/testTypeA | dict | Parameters.parameter[3].value.is(FHIR.decimal) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-types.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testType/testTypeA1 | dict | Parameters.parameter[0].value.is(FHIR.string) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-types.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testType/testTypeA2 | dict | Parameters.parameter[1].value.is(FHIR.integer) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-types.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testType/testTypeA3 | dict | Parameters.parameter[2].value.is(FHIR.uuid) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-types.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R4B | R4B/testType/testTypeA4 | dict | Parameters.parameter[2].value.is(FHIR.uri) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-types.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testType/testType1 | dict | 1.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType1 | model | 1.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType10 | dict | Patient.active.type().name = &#x27;boolean&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType10 | model | Patient.active.type().name = &#x27;boolean&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType12 | dict | Patient.active.is(Boolean).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testType/testType12 | model | Patient.active.is(Boolean).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testType/testType14 | dict | Patient.active.is(System.Boolean).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testType/testType15 | dict | Patient.type().namespace = &#x27;FHIR&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType15 | model | Patient.type().namespace = &#x27;FHIR&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType16 | dict | Patient.type().name = &#x27;Patient&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType16 | model | Patient.type().name = &#x27;Patient&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType1a | dict | 1.type().name = &#x27;Integer&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType1a | model | 1.type().name = &#x27;Integer&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType2 | dict | &#x27;1&#x27;.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType2 | model | &#x27;1&#x27;.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType20 | dict | Patient.ofType(Patient).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType20 | model | Patient.ofType(Patient).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType21 | dict | Patient.ofType(FHIR.Patient).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType21 | model | Patient.ofType(FHIR.Patient).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType22 | dict | Patient.is(System.Patient).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/core.py:713: NameError |
| R5 | R5/testType/testType22 | model | Patient.is(System.Patient).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/core.py:713: NameError |
| R5 | R5/testType/testType23 | dict | Patient.ofType(FHIR.`Patient`).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType23 | model | Patient.ofType(FHIR.`Patient`).type().name | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;Patient&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType2a | dict | &#x27;1&#x27;.type().name = &#x27;String&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType2a | model | &#x27;1&#x27;.type().name = &#x27;String&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType3 | dict | true.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType3 | model | true.type().namespace = &#x27;System&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType4 | dict | true.type().name = &#x27;Boolean&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType4 | model | true.type().name = &#x27;Boolean&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType9 | dict | Patient.active.type().namespace = &#x27;FHIR&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testType9 | model | Patient.active.type().namespace = &#x27;FHIR&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testType/testTypeA | dict | Parameters.parameter[3].value.is(FHIR.decimal) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-types.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testType/testTypeA1 | dict | Parameters.parameter[0].value.is(FHIR.string) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-types.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testType/testTypeA2 | dict | Parameters.parameter[1].value.is(FHIR.integer) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-types.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testType/testTypeA3 | dict | Parameters.parameter[2].value.is(FHIR.uuid) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-types.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |
| R5 | R5/testType/testTypeA4 | dict | Parameters.parameter[2].value.is(FHIR.uri) | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | parameters-example-types.xml | null | tests/conformance/suites/fhirpath.py:223: AssertionError |


---

# Investigate FHIRPath conformance failures: testTypes

## Summary

Investigate recorded FHIRPath failures in upstream group **testTypes**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testTypes/testBooleanLiteralIsNotDecimal | dict | true.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testBooleanLiteralIsNotDecimal | model | true.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testBooleanLiteralIsNotInteger | dict | true.is(Integer).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testBooleanLiteralIsNotInteger | model | true.is(Integer).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testIntegerLiteralConvertsToBooleanFalse | dict | 2.convertsToBoolean() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testIntegerLiteralConvertsToBooleanFalse | model | 2.convertsToBoolean() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testIntegerLiteralIsNotDecimal | dict | 1.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testIntegerLiteralIsNotDecimal | model | 1.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testNegativeIntegerLiteralConvertsToBooleanFalse | dict | (-1).convertsToBoolean() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testNegativeIntegerLiteralConvertsToBooleanFalse | model | (-1).convertsToBoolean() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testQuantityLiteralWkToString | dict | 1 &#x27;wk&#x27;.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1 &#x27;wk&#x27;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testQuantityLiteralWkToString | model | 1 &#x27;wk&#x27;.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1 &#x27;wk&#x27;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testStringDecimalLiteralConvertsToQuantityFalse | dict | &#x27;1.a&#x27;.convertsToQuantity().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testStringDecimalLiteralConvertsToQuantityFalse | model | &#x27;1.a&#x27;.convertsToQuantity().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testStringDecimalLiteralIsNotDecimal | dict | &#x27;1.0&#x27;.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testStringDecimalLiteralIsNotDecimal | model | &#x27;1.0&#x27;.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testStringIntegerLiteralIsNotDecimal | dict | &#x27;1&#x27;.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testStringIntegerLiteralIsNotDecimal | model | &#x27;1&#x27;.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testStringIntegerLiteralToQuantity | dict | &#x27;1&#x27;.toQuantity() | [{&quot;type&quot;: &quot;Quantity&quot;, &quot;value&quot;: &quot;1 &#x27;1&#x27;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testStringIntegerLiteralToQuantity | model | &#x27;1&#x27;.toQuantity() | [{&quot;type&quot;: &quot;Quantity&quot;, &quot;value&quot;: &quot;1 &#x27;1&#x27;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testStringLiteralConvertsToDecimalFalse | dict | &#x27;1.a&#x27;.convertsToDecimal().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/conversion.py:573: ValueError |
| R4 | R4/testTypes/testStringLiteralConvertsToDecimalFalse | model | &#x27;1.a&#x27;.convertsToDecimal().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/conversion.py:573: ValueError |
| R4 | R4/testTypes/testStringLiteralIsNotInteger | dict | &#x27;1&#x27;.is(Integer).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testStringLiteralIsNotInteger | model | &#x27;1&#x27;.is(Integer).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testStringQuantityMonthLiteralToQuantity | dict | &#x27;1 \&#x27;mo\&#x27;&#x27;.toQuantity() = 1 month | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4 | R4/testTypes/testStringQuantityMonthLiteralToQuantity | model | &#x27;1 \&#x27;mo\&#x27;&#x27;.toQuantity() = 1 month | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4 | R4/testTypes/testStringQuantityWeekConvertsToQuantityFalse | dict | &#x27;1 wk&#x27;.convertsToQuantity().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testStringQuantityWeekConvertsToQuantityFalse | model | &#x27;1 wk&#x27;.convertsToQuantity().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testTypes/testStringQuantityWeekLiteralToQuantity | dict | &#x27;1 \&#x27;wk\&#x27;&#x27;.toQuantity() = 1 week | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4 | R4/testTypes/testStringQuantityWeekLiteralToQuantity | model | &#x27;1 \&#x27;wk\&#x27;&#x27;.toQuantity() = 1 week | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4 | R4/testTypes/testStringQuantityYearLiteralToQuantity | dict | &#x27;1 \&#x27;a\&#x27;&#x27;.toQuantity() = 1 year | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4 | R4/testTypes/testStringQuantityYearLiteralToQuantity | model | &#x27;1 \&#x27;a\&#x27;&#x27;.toQuantity() = 1 year | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4B | R4B/testTypes/testBooleanLiteralIsNotDecimal | dict | true.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testBooleanLiteralIsNotDecimal | model | true.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testBooleanLiteralIsNotInteger | dict | true.is(Integer).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testBooleanLiteralIsNotInteger | model | true.is(Integer).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testIntegerLiteralConvertsToBooleanFalse | dict | 2.convertsToBoolean() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testIntegerLiteralConvertsToBooleanFalse | model | 2.convertsToBoolean() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testIntegerLiteralIsNotDecimal | dict | 1.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testIntegerLiteralIsNotDecimal | model | 1.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testNegativeIntegerLiteralConvertsToBooleanFalse | dict | (-1).convertsToBoolean() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testNegativeIntegerLiteralConvertsToBooleanFalse | model | (-1).convertsToBoolean() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testQuantityLiteralWkToString | dict | 1 &#x27;wk&#x27;.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1 &#x27;wk&#x27;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testQuantityLiteralWkToString | model | 1 &#x27;wk&#x27;.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1 &#x27;wk&#x27;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testStringDecimalLiteralConvertsToQuantityFalse | dict | &#x27;1.a&#x27;.convertsToQuantity().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testStringDecimalLiteralConvertsToQuantityFalse | model | &#x27;1.a&#x27;.convertsToQuantity().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testStringDecimalLiteralIsNotDecimal | dict | &#x27;1.0&#x27;.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testStringDecimalLiteralIsNotDecimal | model | &#x27;1.0&#x27;.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testStringIntegerLiteralIsNotDecimal | dict | &#x27;1&#x27;.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testStringIntegerLiteralIsNotDecimal | model | &#x27;1&#x27;.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testStringIntegerLiteralToQuantity | dict | &#x27;1&#x27;.toQuantity() | [{&quot;type&quot;: &quot;Quantity&quot;, &quot;value&quot;: &quot;1 &#x27;1&#x27;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testStringIntegerLiteralToQuantity | model | &#x27;1&#x27;.toQuantity() | [{&quot;type&quot;: &quot;Quantity&quot;, &quot;value&quot;: &quot;1 &#x27;1&#x27;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testStringLiteralConvertsToDecimalFalse | dict | &#x27;1.a&#x27;.convertsToDecimal().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/conversion.py:573: ValueError |
| R4B | R4B/testTypes/testStringLiteralConvertsToDecimalFalse | model | &#x27;1.a&#x27;.convertsToDecimal().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/conversion.py:573: ValueError |
| R4B | R4B/testTypes/testStringLiteralIsNotInteger | dict | &#x27;1&#x27;.is(Integer).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testStringLiteralIsNotInteger | model | &#x27;1&#x27;.is(Integer).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testStringQuantityMonthLiteralToQuantity | dict | &#x27;1 \&#x27;mo\&#x27;&#x27;.toQuantity() = 1 month | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4B | R4B/testTypes/testStringQuantityMonthLiteralToQuantity | model | &#x27;1 \&#x27;mo\&#x27;&#x27;.toQuantity() = 1 month | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4B | R4B/testTypes/testStringQuantityWeekConvertsToQuantityFalse | dict | &#x27;1 wk&#x27;.convertsToQuantity().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testStringQuantityWeekConvertsToQuantityFalse | model | &#x27;1 wk&#x27;.convertsToQuantity().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testTypes/testStringQuantityWeekLiteralToQuantity | dict | &#x27;1 \&#x27;wk\&#x27;&#x27;.toQuantity() = 1 week | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4B | R4B/testTypes/testStringQuantityWeekLiteralToQuantity | model | &#x27;1 \&#x27;wk\&#x27;&#x27;.toQuantity() = 1 week | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4B | R4B/testTypes/testStringQuantityYearLiteralToQuantity | dict | &#x27;1 \&#x27;a\&#x27;&#x27;.toQuantity() = 1 year | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R4B | R4B/testTypes/testStringQuantityYearLiteralToQuantity | model | &#x27;1 \&#x27;a\&#x27;&#x27;.toQuantity() = 1 year | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R5 | R5/testTypes/testBooleanLiteralIsNotDecimal | dict | true.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testBooleanLiteralIsNotDecimal | model | true.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testBooleanLiteralIsNotInteger | dict | true.is(Integer).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testBooleanLiteralIsNotInteger | model | true.is(Integer).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testIntegerLiteralConvertsToBooleanFalse | dict | 2.convertsToBoolean() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testIntegerLiteralConvertsToBooleanFalse | model | 2.convertsToBoolean() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testIntegerLiteralIsNotDecimal | dict | 1.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testIntegerLiteralIsNotDecimal | model | 1.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testLiteralDayToDateTime | dict | &#x27;2015-02-04&#x27;.toDateTime() = @2015-02-04 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testTypes/testLiteralDayToDateTime | model | &#x27;2015-02-04&#x27;.toDateTime() = @2015-02-04 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testTypes/testLiteralMillisecondToDateTime | dict | &#x27;2015-02-04T14:34:28.123&#x27;.toDateTime() = @2015-02-04T14:34:28.123 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R5 | R5/testTypes/testLiteralMillisecondToDateTime | model | &#x27;2015-02-04T14:34:28.123&#x27;.toDateTime() = @2015-02-04T14:34:28.123 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R5 | R5/testTypes/testLiteralMonthToDateTime | dict | &#x27;2015-02&#x27;.toDateTime() = @2015-02 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testTypes/testLiteralMonthToDateTime | model | &#x27;2015-02&#x27;.toDateTime() = @2015-02 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testTypes/testLiteralSecondToDateTime | dict | &#x27;2015-02-04T14:34:28&#x27;.toDateTime() = @2015-02-04T14:34:28 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R5 | R5/testTypes/testLiteralSecondToDateTime | model | &#x27;2015-02-04T14:34:28&#x27;.toDateTime() = @2015-02-04T14:34:28 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:570: TypeError |
| R5 | R5/testTypes/testLiteralTZToDateTime | dict | &#x27;2015-02-04T14:34:28+10:00&#x27;.toDateTime() = @2015-02-04T14:34:28+10:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTypes/testLiteralTZToDateTime | model | &#x27;2015-02-04T14:34:28+10:00&#x27;.toDateTime() = @2015-02-04T14:34:28+10:00 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTypes/testLiteralUTCToDateTime | dict | &#x27;2015-02-04T14:34:28Z&#x27;.toDateTime() = @2015-02-04T14:34:28Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTypes/testLiteralUTCToDateTime | model | &#x27;2015-02-04T14:34:28Z&#x27;.toDateTime() = @2015-02-04T14:34:28Z | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testTypes/testLiteralYearToDateTime | dict | &#x27;2015&#x27;.toDateTime() = @2015 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testTypes/testLiteralYearToDateTime | model | &#x27;2015&#x27;.toDateTime() = @2015 | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:318: TypeError |
| R5 | R5/testTypes/testNegativeIntegerLiteralConvertsToBooleanFalse | dict | (-1).convertsToBoolean() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testNegativeIntegerLiteralConvertsToBooleanFalse | model | (-1).convertsToBoolean() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;false&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testQuantityLiteralWkToString | dict | 1 &#x27;wk&#x27;.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1 &#x27;wk&#x27;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testQuantityLiteralWkToString | model | 1 &#x27;wk&#x27;.toString() | [{&quot;type&quot;: &quot;string&quot;, &quot;value&quot;: &quot;1 &#x27;wk&#x27;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testStringDecimalLiteralConvertsToQuantityFalse | dict | &#x27;1.a&#x27;.convertsToQuantity().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testStringDecimalLiteralConvertsToQuantityFalse | model | &#x27;1.a&#x27;.convertsToQuantity().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testStringDecimalLiteralIsNotDecimal | dict | &#x27;1.0&#x27;.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testStringDecimalLiteralIsNotDecimal | model | &#x27;1.0&#x27;.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testStringIntegerLiteralIsNotDecimal | dict | &#x27;1&#x27;.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testStringIntegerLiteralIsNotDecimal | model | &#x27;1&#x27;.is(Decimal).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testStringIntegerLiteralToQuantity | dict | &#x27;1&#x27;.toQuantity() | [{&quot;type&quot;: &quot;Quantity&quot;, &quot;value&quot;: &quot;1 &#x27;1&#x27;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testStringIntegerLiteralToQuantity | model | &#x27;1&#x27;.toQuantity() | [{&quot;type&quot;: &quot;Quantity&quot;, &quot;value&quot;: &quot;1 &#x27;1&#x27;&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testStringLiteralConvertsToDecimalFalse | dict | &#x27;1.a&#x27;.convertsToDecimal().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/conversion.py:573: ValueError |
| R5 | R5/testTypes/testStringLiteralConvertsToDecimalFalse | model | &#x27;1.a&#x27;.convertsToDecimal().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/conversion.py:573: ValueError |
| R5 | R5/testTypes/testStringLiteralIsNotInteger | dict | &#x27;1&#x27;.is(Integer).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testStringLiteralIsNotInteger | model | &#x27;1&#x27;.is(Integer).not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testStringQuantityMonthLiteralToQuantity | dict | &#x27;1 \&#x27;mo\&#x27;&#x27;.toQuantity() = 1 month | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R5 | R5/testTypes/testStringQuantityMonthLiteralToQuantity | model | &#x27;1 \&#x27;mo\&#x27;&#x27;.toQuantity() = 1 month | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R5 | R5/testTypes/testStringQuantityWeekConvertsToQuantityFalse | dict | &#x27;1 wk&#x27;.convertsToQuantity().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testStringQuantityWeekConvertsToQuantityFalse | model | &#x27;1 wk&#x27;.convertsToQuantity().not() | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testTypes/testStringQuantityWeekLiteralToQuantity | dict | &#x27;1 \&#x27;wk\&#x27;&#x27;.toQuantity() = 1 week | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R5 | R5/testTypes/testStringQuantityWeekLiteralToQuantity | model | &#x27;1 \&#x27;wk\&#x27;&#x27;.toQuantity() = 1 week | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R5 | R5/testTypes/testStringQuantityYearLiteralToQuantity | dict | &#x27;1 \&#x27;a\&#x27;&#x27;.toQuantity() = 1 year | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |
| R5 | R5/testTypes/testStringQuantityYearLiteralToQuantity | model | &#x27;1 \&#x27;a\&#x27;&#x27;.toQuantity() = 1 year | [] | null | patient-example.xml | null | fhircraft/fhir/path/engine/literals.py:132: ValueError |


---

# Investigate FHIRPath conformance failures: testUnion

## Summary

Investigate recorded FHIRPath failures in upstream group **testUnion**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testUnion/testUnion11 | dict | name.select(use.union(given)).count() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;8&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4 | R4/testUnion/testUnion11 | model | name.select(use.union(given)).count() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;8&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testUnion/testUnion11 | dict | name.select(use.union(given)).count() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;8&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R4B | R4B/testUnion/testUnion11 | model | name.select(use.union(given)).count() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;8&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testUnion/testUnion11 | dict | name.select(use.union(given)).count() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;8&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |
| R5 | R5/testUnion/testUnion11 | model | name.select(use.union(given)).count() | [{&quot;type&quot;: &quot;integer&quot;, &quot;value&quot;: &quot;8&quot;}] | null | patient-example.xml | null | tests/conformance/suites/fhirpath.py:231: AssertionError |


---

# Investigate FHIRPath conformance failures: testVariables

## Summary

Investigate recorded FHIRPath failures in upstream group **testVariables**. This grouping is for triage and does not establish a common root cause; failures may be caused by the engine, runner, input loading, or expectations. Review existing issues before publishing.

## Run

- Fhircraft: 0.10.0; pytest: 9.2.0
- Corpora: {&quot;fhir-r4-json&quot;: &quot;4.0.1&quot;, &quot;fhir-r4-xml&quot;: &quot;4.0.1&quot;, &quot;fhir-r4b-json&quot;: &quot;4.3.0&quot;, &quot;fhir-r4b-xml&quot;: &quot;4.3.0&quot;, &quot;fhir-r5-json&quot;: &quot;5.0.0&quot;, &quot;fhir-r5-xml&quot;: &quot;5.0.0&quot;, &quot;fhir-test-cases&quot;: &quot;1.9.0&quot;}

## Reproduce

Fetch the pinned corpora, then run:

```sh
python -m tests.conformance.corpora.fetch
pytest -v tests/conformance/suites/test_fhirpath.py
```

Find the case IDs and input kinds below in pytest output. Upstream may reuse case names; compare expressions when identifying cases.

## Recorded failures

| Release | Case ID | Input kind | Expression | Expected outputs | Invalid | Input file | Mode | Failure summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R4 | R4/testVariables/testVariables1 | dict | %sct = &#x27;http://snomed.info/sct&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testVariables/testVariables1 | model | %sct = &#x27;http://snomed.info/sct&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testVariables/testVariables2 | dict | %loinc = &#x27;http://loinc.org&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testVariables/testVariables2 | model | %loinc = &#x27;http://loinc.org&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testVariables/testVariables4 | dict | %`vs-administrative-gender` = &#x27;http://hl7.org/fhir/ValueSet/administrative-gender&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4 | R4/testVariables/testVariables4 | model | %`vs-administrative-gender` = &#x27;http://hl7.org/fhir/ValueSet/administrative-gender&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testVariables/testVariables1 | dict | %sct = &#x27;http://snomed.info/sct&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testVariables/testVariables1 | model | %sct = &#x27;http://snomed.info/sct&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testVariables/testVariables2 | dict | %loinc = &#x27;http://loinc.org&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testVariables/testVariables2 | model | %loinc = &#x27;http://loinc.org&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testVariables/testVariables4 | dict | %`vs-administrative-gender` = &#x27;http://hl7.org/fhir/ValueSet/administrative-gender&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R4B | R4B/testVariables/testVariables4 | model | %`vs-administrative-gender` = &#x27;http://hl7.org/fhir/ValueSet/administrative-gender&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testVariables/testVariables1 | dict | %sct = &#x27;http://snomed.info/sct&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testVariables/testVariables1 | model | %sct = &#x27;http://snomed.info/sct&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testVariables/testVariables2 | dict | %loinc = &#x27;http://loinc.org&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testVariables/testVariables2 | model | %loinc = &#x27;http://loinc.org&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testVariables/testVariables4 | dict | %`vs-administrative-gender` = &#x27;http://hl7.org/fhir/ValueSet/administrative-gender&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
| R5 | R5/testVariables/testVariables4 | model | %`vs-administrative-gender` = &#x27;http://hl7.org/fhir/ValueSet/administrative-gender&#x27; | [{&quot;type&quot;: &quot;boolean&quot;, &quot;value&quot;: &quot;true&quot;}] | null | patient-example.xml | null | tests/conformance/suites/test_fhirpath.py:52: Failed |
