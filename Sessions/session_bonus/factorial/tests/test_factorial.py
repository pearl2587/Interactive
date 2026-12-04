import pytest
from src.factorial import factorial


def test_factorial_basic():
    assert factorial(5) == 120
    assert factorial(3) == 6


def test_factorial_zero_and_one():
    assert factorial(0) == 1
    assert factorial(1) == 1


def test_factorial_negative_error():
    with pytest.raises(ValueError):
        factorial(-1)


@pytest.mark.parametrize("n, expected", [(2, 2), (4, 24), (7, 5040), (10, 3628800)])
def test_factorial_more_values(n, expected):
    assert factorial(n) == expected
