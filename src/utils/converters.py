"""Data conversion utilities."""


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    if not isinstance(celsius, (int, float)):
        raise TypeError("Input must be a number")
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius."""
    if not isinstance(fahrenheit, (int, float)):
        raise TypeError("Input must be a number")
    return (fahrenheit - 32) * 5 / 9


def km_to_miles(km: float) -> float:
    """Convert kilometers to miles."""
    if not isinstance(km, (int, float)):
        raise TypeError("Input must be a number")
    if km < 0:
        raise ValueError("Distance cannot be negative")
    return km * 0.621371


def miles_to_km(miles: float) -> float:
    """Convert miles to kilometers."""
    if not isinstance(miles, (int, float)):
        raise TypeError("Input must be a number")
    if miles < 0:
        raise ValueError("Distance cannot be negative")
    return miles * 1.60934


def kg_to_pounds(kg: float) -> float:
    """Convert kilograms to pounds."""
    if not isinstance(kg, (int, float)):
        raise TypeError("Input must be a number")
    if kg < 0:
        raise ValueError("Weight cannot be negative")
    return kg * 2.20462


def pounds_to_kg(pounds: float) -> float:
    """Convert pounds to kilograms."""
    if not isinstance(pounds, (int, float)):
        raise TypeError("Input must be a number")
    if pounds < 0:
        raise ValueError("Weight cannot be negative")
    return pounds * 0.453592


def decimal_to_binary(n: int) -> str:
    """Convert a non-negative integer to its binary string representation."""
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 0:
        raise ValueError("Input must be non-negative")
    if n == 0:
        return "0"
    return bin(n)[2:]


def binary_to_decimal(binary_str: str) -> int:
    """Convert a binary string to a decimal integer."""
    if not isinstance(binary_str, str):
        raise TypeError("Input must be a string")
    if not all(c in "01" for c in binary_str):
        raise ValueError("Input must contain only 0s and 1s")
    if not binary_str:
        raise ValueError("Input must not be empty")
    return int(binary_str, 2)


def hex_to_decimal(hex_str: str) -> int:
    """Convert a hexadecimal string to a decimal integer."""
    if not isinstance(hex_str, str):
        raise TypeError("Input must be a string")
    hex_str = hex_str.lstrip("0x").lstrip("0X")
    if not hex_str:
        return 0
    if not all(c in "0123456789abcdefABCDEF" for c in hex_str):
        raise ValueError("Input must be a valid hexadecimal string")
    return int(hex_str, 16)
