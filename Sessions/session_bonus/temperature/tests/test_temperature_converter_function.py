import pytest
from src.temperature_converter_function import convert


@pytest.mark.parametrize(
    "scale, temp, expected_celsius, expected_fahrenheit, expected_kelvin",
    [
        ("C", "0", 0.0, 32.0, 273.15),
        ("F", "32", 0.0, 32.0, 273.15),
        ("K", "273.15", 0.0, 32.0, 273.15),
        ("C", "-40", -40.0, -40.0, 233.15),
    ],
)
def test_temperature_converter(scale, temp, expected_celsius, expected_fahrenheit, expected_kelvin):
    celsius, fahrenheit, kelvin = convert(scale, temp)
    assert celsius == pytest.approx(expected_celsius, abs=0.01)
    assert fahrenheit == pytest.approx(expected_fahrenheit, abs=0.01)
    assert kelvin == pytest.approx(expected_kelvin, abs=0.01)


def test_invalid_scale_does_not_fail():
    assert convert("Z", "273.15") == (None, None, None)


@pytest.mark.parametrize("scale, temp", [("C", "-273.16"), ("F", "-460"), ("K", "-0.01")])
def test_below_physical_minimum_rejected(scale, temp):
    assert convert(scale, temp) == (None, None, None)


@pytest.mark.parametrize("scale, temp", [("C", "-273.15"), ("F", "-459.67"), ("K", "0")])
def test_physical_minimum_accepted(scale, temp):
    celsius, fahrenheit, kelvin = convert(scale, temp)
    assert kelvin == pytest.approx(0.0, abs=0.01)
