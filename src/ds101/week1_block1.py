"""Week 1 · Block 1: Types & Variables.

Mini utilities and a small BMI calculator example.
"""

from __future__ import annotations


def to_float(value: str | float | int) -> float:
    """Return value as float (accepts str/float/int)."""
    return float(value)


def full_intro(name: str, age: int, city: str) -> str:
    """Return a formatted introduction sentence."""
    return f"My name is {name}, I am {age} years old, and I live in {city}."


def final_result(x: int | float) -> float:
    """Add 5, then multiply by 2. (Used to practice reassignment and arithmetic.)"""
    x = x + 5
    x = x * 2
    return x


def bmi(weight_kg: float, height_m: float) -> float:
    """Compute Body Mass Index (BMI = weight / height^2)."""
    return weight_kg / (height_m**2)


if __name__ == "__main__":
    # Demo run
    price = "19.99"
    price_total = to_float(price) + 5.0
    print(f"Converted price + 5.0 = {price_total:.2f}")

    s = full_intro("Alex", 28, "Madrid")
    print(s)

    r = final_result(10)
    print(f"The final result is {r}")

    imc = bmi(70.0, 1.75)
    print(f"Your BMI is: {imc:.2f}")
