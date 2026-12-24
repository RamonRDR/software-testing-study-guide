# practice/m02/boundary-values/example/test_remove_boundaries.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_zero_units_are_refused():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        remove(CABLE, 0)


def test_one_unit_is_taken():
    assert remove(CABLE, 1).quantity == 9


def test_the_whole_stock_is_taken():
    assert remove(CABLE, 10).quantity == 0


def test_one_unit_above_the_stock_is_refused():
    with pytest.raises(InsufficientStock, match="CAB-001 has 10 units, cannot remove 11"):
        remove(CABLE, 11)
