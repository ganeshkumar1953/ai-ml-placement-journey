import pytest

from calculator import add, average, divide


# 1. Plain assert
def test_add_positive_numbers():
    assert add(2, 3) == 5


# 2. Fixture: pytest injects sample_marks from conftest.py
def test_average_uses_fixture(sample_marks):
    assert average(sample_marks) == 80


# 3. Expecting an exception
def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError, match="cannot divide"):
        divide(10, 0)


def test_average_of_empty_list_raises():
    with pytest.raises(ValueError):
        average([])


# 4. Parametrize: one test body, many cases
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 1, 2),
        (-1, 1, 0),
        (0.5, 0.25, 0.75),
    ],
)
def test_add_many_cases(a, b, expected):
    assert add(a, b) == pytest.approx(expected)


# 5. Custom marker, registered in pytest.ini
@pytest.mark.slow
def test_divide_precision():
    assert divide(1, 3) == pytest.approx(0.3333, abs=1e-3)
