import math

VALID_UNITS = {"C", "F", "K"}


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a temperature from Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert a temperature from Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def celsius_to_kelvin(celsius: float) -> float:
    """Convert a temperature from Celsius to Kelvin."""
    return celsius + 273.15


def fahrenheit_to_kelvin(fahrenheit: float) -> float:
    """Convert a temperature from Fahrenheit to Kelvin."""
    return (fahrenheit - 32) * 5 / 9 + 273.15


def kelvin_to_celsius(kelvin: float) -> float:
    """Convert a temperature from Kelvin to Celsius."""
    return kelvin - 273.15


def kelvin_to_fahrenheit(kelvin: float) -> float:
    """Convert a temperature from Kelvin to Fahrenheit."""
    return (kelvin - 273.15) * 9 / 5 + 32


while True:
    from_unit = input("Enter the unit you wanna convert from. Type (C), (F) or (K): ").strip().upper()
    if from_unit not in VALID_UNITS:
        print("You wrote invalid source input. Please enter C, F, or K.")
        continue

    raw_temperature = input("Enter the value you wanna convert: ").strip()
    try:
        temperature = float(raw_temperature)
    except ValueError:
        print("You wrote invalid value. Please enter a number.")
        continue

    if not math.isfinite(temperature):
        print("Temperature must be a finite number. Please enter a valid number.")
        continue

    to_unit = input("Enter the unit you wanna convert to. Type (C), (F) or (K): ").strip().upper()
    if to_unit not in VALID_UNITS:
        print("You wrote invalid target input. Please enter C, F, or K.")
        continue

    # Check against physical minimum (absolute zero)
    if (
        (from_unit == "C" and temperature < -273.15)
        or (from_unit == "F" and temperature < -459.67)
        or (from_unit == "K" and temperature < 0)
    ):
        print("Temperature cannot be below absolute zero. Try again.")
        continue

    break  # All inputs are valid

if from_unit == to_unit:
    converted_temperature = temperature
elif from_unit == "C" and to_unit == "F":
    converted_temperature = celsius_to_fahrenheit(temperature)
elif from_unit == "C" and to_unit == "K":
    converted_temperature = celsius_to_kelvin(temperature)
elif from_unit == "F" and to_unit == "C":
    converted_temperature = fahrenheit_to_celsius(temperature)
elif from_unit == "F" and to_unit == "K":
    converted_temperature = fahrenheit_to_kelvin(temperature)
elif from_unit == "K" and to_unit == "F":
    converted_temperature = kelvin_to_fahrenheit(temperature)
elif from_unit == "K" and to_unit == "C":
    converted_temperature = kelvin_to_celsius(temperature)

print(f"Result: {round(converted_temperature, 2)} {to_unit}")