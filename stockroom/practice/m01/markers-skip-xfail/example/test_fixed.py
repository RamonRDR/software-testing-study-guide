# practice/m01/markers-skip-xfail/example/test_fixed.py
import pytest

from stockroom.rules import Product, remove


@pytest.mark.xfail(reason="remove refuses to empty the stock")
def test_remove_can_empty_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0
