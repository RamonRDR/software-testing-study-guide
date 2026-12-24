# practice/m01/testing-exceptions/solution/test_errors.py
import pytest

from stockroom.rules import InsufficientStock, Product, receive, remove


def test_receive_refuses_zero_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(ValueError, match="amount must be at least 1"):
        receive(cable, 0)


def test_remove_refuses_more_than_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(InsufficientStock, match="has 10 units, cannot remove 11"):
        remove(cable, 11)
