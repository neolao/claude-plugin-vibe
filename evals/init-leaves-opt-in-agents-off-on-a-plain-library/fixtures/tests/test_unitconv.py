import pytest

from unitconv import inches_to_cm, miles_to_km, pounds_to_kg


def test_converts_inches_to_centimetres():
    assert inches_to_cm(10) == pytest.approx(25.4)


def test_converts_miles_to_kilometres():
    assert miles_to_km(1) == pytest.approx(1.609344)


def test_converts_pounds_to_kilograms():
    assert pounds_to_kg(2) == pytest.approx(0.90718474)


def test_rejects_a_negative_weight():
    with pytest.raises(ValueError):
        pounds_to_kg(-1)
