# practice/m09/stock-rules-suite/solution/test_remove.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_remove_takes_the_amount_and_keeps_the_other_fields():
    expected = Product("CAB-001", "USB cable", quantity=6, reorder_point=4)
    assert remove(CABLE, 4) == expected


def test_remove_accepts_one_unit():
    assert remove(CABLE, 1).quantity == 9


def test_remove_accepts_the_whole_stock():
    assert remove(CABLE, 10).quantity == 0


def test_remove_refuses_one_unit_above_the_stock():
    message = "CAB-001 has 10 units, cannot remove 11"
    with pytest.raises(InsufficientStock, match=message):
        remove(CABLE, 11)


def test_remove_refuses_zero_units():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        remove(CABLE, 0)
