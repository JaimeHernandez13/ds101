from __future__ import annotations

from ds101.week1_block1 import bmi, final_result, full_intro, to_float


def test_to_float():
    assert to_float("3.5") == 3.5
    assert to_float(7) == 7.0
    assert to_float(2.25) == 2.25


def test_full_intro():
    out = full_intro("Alex", 28, "Madrid")
    assert "My name is Alex" in out
    assert "28 years old" in out
    assert out.endswith("Madrid.")


def test_final_result():
    assert final_result(10) == 30  # (10 + 5) * 2
    assert final_result(0) == 10
    assert final_result(-5) == 0


def test_bmi():
    # Classic example: 70 kg, 1.75 m -> ~22.86
    assert round(bmi(70, 1.75), 2) == 22.86
