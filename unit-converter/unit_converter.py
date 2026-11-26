"""
Unit Converter — a beginner Python project.

Converts values between units in three categories:
    Length      : meters, kilometers, centimeters, miles, feet, inches
    Weight      : kilograms, grams, pounds, ounces
    Temperature : Celsius, Fahrenheit, Kelvin

Run it with:  python unit_converter.py
"""

# ---------------------------------------------------------------------------
# Conversion tables
# ---------------------------------------------------------------------------
# Every length unit is stored as "how many meters is one of this unit".
# To convert, we first change the value into meters, then change meters
# into the target unit. This trick means we only need one number per unit.
LENGTH_TO_METERS = {
    "m": 1.0,
    "km": 1000.0,
    "cm": 0.01,
    "mm": 0.001,
    "mile": 1609.34,
    "ft": 0.3048,
    "in": 0.0254,
}

# Same idea for weight: every unit stored as "how many kilograms is one".
WEIGHT_TO_KILOGRAMS = {
    "kg": 1.0,
    "g": 0.001,
    "mg": 0.000001,
    "lb": 0.453592,
    "oz": 0.0283495,
}

# Friendly names so the menu can show "meters" instead of just "m".
UNIT_NAMES = {
    "m": "meters", "km": "kilometers", "cm": "centimeters", "mm": "millimeters",
    "mile": "miles", "ft": "feet", "in": "inches",
    "kg": "kilograms", "g": "grams", "mg": "milligrams",
    "lb": "pounds", "oz": "ounces",
    "c": "Celsius", "f": "Fahrenheit", "k": "Kelvin",
}


# ---------------------------------------------------------------------------
# Conversion functions
# ---------------------------------------------------------------------------
def convert_length(value, from_unit, to_unit):
    """Convert a length value using the meters table."""
    meters = value * LENGTH_TO_METERS[from_unit]   # step 1: to meters
    return meters / LENGTH_TO_METERS[to_unit]      # step 2: meters to target


def convert_weight(value, from_unit, to_unit):
    """Convert a weight value using the kilograms table."""
    kilograms = value * WEIGHT_TO_KILOGRAMS[from_unit]
    return kilograms / WEIGHT_TO_KILOGRAMS[to_unit]


def convert_temperature(value, from_unit, to_unit):
    """Convert a temperature value.

    Temperature is different: you cannot just multiply, because the scales
    start at different zero points. So we convert everything to Celsius
    first, then from Celsius to the target scale.
    """
    if from_unit == "c":
        celsius = value
    elif from_unit == "f":
        celsius = (value - 32) * 5 / 9
    else:  # from_unit == "k"
        celsius = value - 273.15

    if to_unit == "c":
        return celsius
    elif to_unit == "f":
        return celsius * 9 / 5 + 32
    else:  # to_unit == "k"
        return celsius + 273.15


# ---------------------------------------------------------------------------
# Input helpers
# ---------------------------------------------------------------------------
def ask_number(prompt):
    """Ask the user for a number and keep asking until it is valid.

    float() raises ValueError when the text is not a number, so we catch
    that error, print a friendly message, and ask again.
    """
    while True:
        text = input(prompt)
        try:
            return float(text)
        except ValueError:
            print("That is not a number. Please try again.")


def ask_unit(prompt, valid_units):
    """Ask the user for a unit code and keep asking until it is valid.

    The answer is lowercased and stripped of spaces so " KM " still works.
    """
    while True:
        unit = input(prompt).strip().lower()
        if unit in valid_units:
            return unit
        print("Unknown unit. Choose one of:", ", ".join(valid_units))


def show_menu():
    """Print the main menu and return the user's choice."""
    print("\n===== Unit Converter =====")
    print("1. Length")
    print("2. Weight")
    print("3. Temperature")
    print("4. Quit")
    return input("Choose an option (1-4): ").strip()


# ---------------------------------------------------------------------------
# Main program loop
# ---------------------------------------------------------------------------
def main():
    print("Welcome to the Unit Converter!")
    print("Convert lengths, weights and temperatures between common units.")

    while True:
        choice = show_menu()

        if choice == "4":
            print("Goodbye! Thanks for using the Unit Converter.")
            break

        if choice == "1":
            units = LENGTH_TO_METERS
            convert = convert_length
            category = "length"
        elif choice == "2":
            units = WEIGHT_TO_KILOGRAMS
            convert = convert_weight
            category = "weight"
        elif choice == "3":
            units = ["c", "f", "k"]
            convert = convert_temperature
            category = "temperature"
        else:
            print("Please choose 1, 2, 3 or 4.")
            continue

        print("\nAvailable units:", ", ".join(
            f"{code} ({UNIT_NAMES[code]})" for code in units
        ))
        value = ask_number(f"Enter the {category} value: ")
        from_unit = ask_unit("Convert from (unit code): ", units)
        to_unit = ask_unit("Convert to   (unit code): ", units)

        result = convert(value, from_unit, to_unit)
        print(f"\n{value} {UNIT_NAMES[from_unit]} = "
              f"{result:.4f} {UNIT_NAMES[to_unit]}")


if __name__ == "__main__":
    main()
