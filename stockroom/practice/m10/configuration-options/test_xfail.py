# practice/m10/configuration-options/test_xfail.py
import pytest

from stockroom.rules import Product, remove


@pytest.mark.xfail(reason="remove refuses the last unit")
def test_remove_can_empty_the_stock():
    # Wrong on purpose: the reason is no longer true, so the test passes.
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0
