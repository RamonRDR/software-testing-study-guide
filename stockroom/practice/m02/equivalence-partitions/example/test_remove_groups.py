# practice/m02/equivalence-partitions/example/test_remove_groups.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_an_amount_in_stock_is_taken():
    assert remove(CABLE, 4).quantity == 6


def test_an_amount_above_the_stock_is_refused():
    with pytest.raises(InsufficientStock, match="CAB-001 has 10 units, cannot remove 25"):
        remove(CABLE, 25)


def test_an_amount_below_one_is_refused():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        remove(CABLE, -3)


def test_an_amount_that_is_not_a_whole_number_is_refused():
    with pytest.raises(TypeError, match="amount must be a whole number"):
        remove(CABLE, 2.5)
