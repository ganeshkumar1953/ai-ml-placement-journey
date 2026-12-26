import pytest
from calculator import add

@pytest.mark.parametrize("a, b, expected", [
    (1, 1, 2),
    (-1, 1, 0),
    (0.5, 0.25, 0.75),
])
def test_add_many_cases(a, b, expected):
    assert add(a, b) == pytest.approx(expected)