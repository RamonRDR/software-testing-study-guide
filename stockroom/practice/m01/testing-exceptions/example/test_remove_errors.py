# practice/m01/testing-exceptions/example/test_remove_errors.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove


def test_remove_refuses_more_than_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(InsufficientStock, match="has 10 units, cannot remove 11"):
        remove(cable, 11)


def test_remove_refuses_the_last_unit():
    # Wrong on purpose: the rule allows taking all 10 units.
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(InsufficientStock):
        remove(cable, 10)
