# practice/m01/testing-exceptions/example/test_wrong_reason.py
import pytest

from stockroom.rules import Product, remove


def test_remove_refuses_zero_units():
    with pytest.raises(ValueError):
        cable = Product("CAB-1", "USB cable", quantity=10, reorder_point=4)
        remove(cable, 0)
        assert cable.quantity == 999
