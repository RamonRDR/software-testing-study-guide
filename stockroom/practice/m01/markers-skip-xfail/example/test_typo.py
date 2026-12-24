# practice/m01/markers-skip-xfail/example/test_typo.py
import pytest

from stockroom.rules import Product, receive


@pytest.mark.slwo
def test_receive_adds_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(cable, 5).quantity == 15
