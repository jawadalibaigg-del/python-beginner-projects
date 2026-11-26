# Unit Converter

A simple menu-driven unit converter written in pure Python (standard library only).

## Features

- **Length** — meters, kilometers, centimeters, millimeters, miles, feet, inches
- **Weight** — kilograms, grams, milligrams, pounds, ounces
- **Temperature** — Celsius, Fahrenheit, Kelvin
- Input validation: non-numeric values and unknown units are rejected with a friendly message and the program asks again instead of crashing
- Clean, repeatable menu loop — convert as many values as you like until you choose Quit

## How to run

```bash
python unit_converter.py
```

Then choose a category (1–3), type a value, and type the unit codes to convert from and to. Example session:

```
===== Unit Converter =====
1. Length
2. Weight
3. Temperature
4. Quit
Choose an option (1-4): 1

Available units: m (meters), km (kilometers), cm (centimeters), ...
Enter the length value: 5
Convert from (unit code): km
Convert to   (unit code): mile

5.0 kilometers = 3.1069 miles
```

## How it works

- **Length and weight** use a "base unit" table: every unit is stored as how many meters (or kilograms) one of it equals. Converting is two steps — first to the base unit, then to the target unit.
- **Temperature** is converted through Celsius first, because the scales start at different zero points, so a simple multiplication would give the wrong answer.

## What was learned

- Dictionaries for lookup tables (`LENGTH_TO_METERS`, `WEIGHT_TO_KILOGRAMS`)
- Functions that each do one job (`convert_length`, `ask_number`, `main`)
- `while True` loops with `break` / `continue` for menus and retries
- `try` / `except ValueError` to handle bad input safely
- The `if __name__ == "__main__":` guard so the program only runs when the file is executed directly
