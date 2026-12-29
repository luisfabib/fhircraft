"""Run the pinned HL7 FHIRPath test cases against Fhircraft."""

import pytest

from fhircraft.exceptions import FHIRPathException
from .fhirpath import (
    assert_case_outputs,
    evaluate_case,
    is_optional_mode,
    load_case_input,
    load_fhirpath_cases,
    requires_static_analysis,
)

_CASES = load_fhirpath_cases()
_PARAMETERS = []
for _case in _CASES:
    _marks = ()
    if is_optional_mode(_case) and _case.invalid is not None:
        # The functions these cases need are unknown to Fhircraft, which raises for
        # them: the expected error cannot be told apart from that one.
        _marks = pytest.mark.skip(
            reason="FHIRPath suite case expects an error from optional host features"
        )
    elif is_optional_mode(_case):
        _marks = pytest.mark.xfail(
            reason="FHIRPath suite case requires optional host features",
            strict=True,
        )
    elif requires_static_analysis(_case):
        _marks = pytest.mark.xfail(
            reason="Fhircraft does not type check FHIRPath expressions before evaluation",
            strict=True,
        )
    for _input_kind in ("model", "dict"):
        _PARAMETERS.append(
            pytest.param(
                _case,
                _input_kind,
                id=f"{_case.case_id}[{_input_kind}]",
                marks=_marks,
            )
        )


@pytest.mark.parametrize(("case", "input_kind"), _PARAMETERS)
def test_fhirpath_specification(request, case, input_kind):
    if request.node.get_closest_marker("xfail") is None:
        _check_case(case, input_kind)
        return
    # An expected failure is reported without its traceback, which pytest would
    # format at length for every such case (deep in the models and the engine)
    # and never show.
    try:
        _check_case(case, input_kind)
    except (Exception, pytest.fail.Exception) as error:
        message = getattr(error, "msg", None) or f"{type(error).__name__}: {error}"
        pytest.fail(message, pytrace=False)


def _check_case(case, input_kind):
    resource = load_case_input(case)
    if case.invalid is not None:
        try:
            actual = evaluate_case(case, input_kind, resource)
        except FHIRPathException:
            return
        pytest.fail(
            f"{case.case_id}\n"
            f"Expression: {case.expression}\n"
            f"Expected: FHIRPathException for invalid={case.invalid!r}\n"
            f"Actual: evaluation returned {actual!r} without an exception."
        )

    try:
        actual = evaluate_case(case, input_kind, resource)
    except FHIRPathException as error:
        pytest.fail(
            f"{case.case_id}\n"
            f"Expression: {case.expression}\n"
            f"Expected: {case.outputs!r} without an exception\n"
            f"Actual: {type(error).__name__}: {error}"
        )
    assert_case_outputs(case, actual)
