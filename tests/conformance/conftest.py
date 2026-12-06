import pytest

from tests.conformance.corpora.corpus import require_corpora
from tests.conformance.ledger.store import LATEST_LEDGER, write_run


def pytest_addoption(parser):
    parser.addoption(
        "--conformance-ledger",
        default=str(LATEST_LEDGER),
        help="Path for the latest JSON conformance ledger (default: %(default)s)",
    )


@pytest.fixture(scope="session", autouse=True)
def conformance_corpora():
    try:
        require_corpora()
    except ValueError as exc:
        pytest.fail(str(exc), pytrace=False)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if item.originalname != "test_fhirpath_specification":
        return

    callspec = getattr(item, "callspec", None)
    params = getattr(callspec, "params", {})
    case = params.get("case")
    input_kind = params.get("input_kind")
    if case is None or input_kind not in {"model", "dict"}:
        return

    if report.when != "call" and not (report.failed or report.skipped):
        return

    results = getattr(item.session, "_conformance_ledger_results", None)
    if results is None:
        results = {}
        item.session._conformance_ledger_results = results

    existing = results.get(item.nodeid)
    if report.failed or existing is None:
        outcome_name = report.outcome
        was_xfail = getattr(report, "wasxfail", None)
        if was_xfail is not None:
            outcome_name = "xfailed" if report.skipped else "xpassed"
        result = {
            "release": case.release,
            "suite": case.group,
            "case": case.name,
            "case_id": case.case_id,
            "input_kind": input_kind,
            "outcome": outcome_name,
            "duration_seconds": report.duration if report.when == "call" else 0,
            "expression": case.expression,
            "input_file": case.input_file,
            "expected": [
                {"type": output.type, "value": output.value}
                for output in case.outputs
            ],
            "invalid": case.invalid,
            "mode": case.mode,
        }
        if report.failed:
            result["failure_summary"] = str(report.longrepr).splitlines()[-1][:500]
        results[item.nodeid] = result


def pytest_sessionfinish(session, exitstatus):
    results = getattr(session, "_conformance_ledger_results", {})
    if not results:
        return
    latest_path = session.config.getoption("--conformance-ledger")
    write_run(
        list(results.values()),
        latest_path=latest_path,
    )
    reporter = session.config.pluginmanager.get_plugin("terminalreporter")
    if reporter is not None:
        reporter.write_line(f"Conformance ledger written to {latest_path}")
