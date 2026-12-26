# tests/test_calculator.py
from calculator import average

def test_average_uses_fixture(sample_marks):
    assert average(sample_marks) == 80