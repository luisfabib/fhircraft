import pytest

from tests.conformance.corpora.corpus import require_corpora


@pytest.fixture(scope="session", autouse=True)
def conformance_corpora():
    try:
        require_corpora()
    except ValueError as exc:
        pytest.fail(str(exc), pytrace=False)
