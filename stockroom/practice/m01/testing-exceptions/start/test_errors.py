# practice/m01/testing-exceptions/start/test_errors.py
import pytest

from stockroom.rules import Product, receive, remove


def test_receive_refuses_zero_units():
    with pytest.raises(ValueError):
        cable = Product("CAB-1", "USB cable", quantity=10, reorder_point=4)
        receive(cable, 0)


def test_remove_refuses_more_than_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(Exception):
        remove(cable, 11)
