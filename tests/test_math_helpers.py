"""Unit tests for math_helpers module."""

import pytest

from src.utils.math_helpers import (
    clamp,
    factorial,
    fibonacci,
    gcd,
    is_prime,
    lcm,
)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_small_number(self):
        assert factorial(5) == 120

    def test_larger_number(self):
        assert factorial(10) == 3628800

    def test_negative(self):
        with pytest.raises(ValueError):
            factorial(-1)

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            factorial(3.5)


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == []

    def test_one(self):
        assert fibonacci(1) == [0]

    def test_two(self):
        assert fibonacci(2) == [0, 1]

    def test_five(self):
        assert fibonacci(5) == [0, 1, 1, 2, 3]

    def test_ten(self):
        assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

    def test_negative(self):
        with pytest.raises(ValueError):
            fibonacci(-1)

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            fibonacci(3.5)


class TestIsPrime:
    def test_two_is_prime(self):
        assert is_prime(2) is True

    def test_three_is_prime(self):
        assert is_prime(3) is True

    def test_four_not_prime(self):
        assert is_prime(4) is False

    def test_large_prime(self):
        assert is_prime(97) is True

    def test_large_non_prime(self):
        assert is_prime(100) is False

    def test_one_not_prime(self):
        assert is_prime(1) is False

    def test_zero_not_prime(self):
        assert is_prime(0) is False

    def test_negative_not_prime(self):
        assert is_prime(-5) is False

    def test_even_not_prime(self):
        assert is_prime(6) is False

    def test_odd_composite(self):
        assert is_prime(9) is False

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            is_prime(2.5)


class TestGCD:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_same_number(self):
        assert gcd(5, 5) == 5

    def test_one_zero(self):
        assert gcd(5, 0) == 5

    def test_both_zero(self):
        assert gcd(0, 0) == 0

    def test_negative_numbers(self):
        assert gcd(-12, 8) == 4

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            gcd(1.5, 3)


class TestLCM:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_coprime(self):
        assert lcm(7, 13) == 91

    def test_same_number(self):
        assert lcm(5, 5) == 5

    def test_one_zero(self):
        assert lcm(5, 0) == 0

    def test_negative_numbers(self):
        assert lcm(-4, 6) == 12

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            lcm(1.5, 3)


class TestClamp:
    def test_value_in_range(self):
        assert clamp(5, 0, 10) == 5

    def test_value_below_min(self):
        assert clamp(-5, 0, 10) == 0

    def test_value_above_max(self):
        assert clamp(15, 0, 10) == 10

    def test_value_at_min(self):
        assert clamp(0, 0, 10) == 0

    def test_value_at_max(self):
        assert clamp(10, 0, 10) == 10

    def test_min_equals_max(self):
        assert clamp(5, 3, 3) == 3

    def test_invalid_range(self):
        with pytest.raises(ValueError):
            clamp(5, 10, 0)
