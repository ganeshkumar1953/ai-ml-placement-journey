import pytest


@pytest.fixture
def sample_marks():
    """Shared test data. Each test that asks for it gets a fresh list."""
    return [70, 80, 90]
