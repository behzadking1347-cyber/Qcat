import pytest

from qcat.calculator import CalculationError, calculate, format_result


def test_calculate_math_expression():
    assert calculate("2 + 3 * 4") == 14
    assert calculate("sqrt(81) + pi * 0") == 9
    assert format_result(calculate("10 / 2")) == "5"


def test_calculator_rejects_code():
    with pytest.raises(CalculationError):
        calculate("__import__('os').system('echo unsafe')")
    with pytest.raises(CalculationError):
        calculate("1 / 0")
