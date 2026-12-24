# practice/m09/stock-rules-suite/solution/test_receive.py
import pytest

from stockroom.rules import Product, receive

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_the_amount_and_keeps_the_other_fields():
    expected = Product("CAB-001", "USB cable", quantity=35, reorder_point=4)
    assert receive(CABLE, 25) == expected


def test_receive_accepts_one_unit():
    assert receive(CABLE, 1).quantity == 11


def test_receive_refuses_zero_units():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        receive(CABLE, 0)
