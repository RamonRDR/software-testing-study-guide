# practice/m01/markers-skip-xfail/start/test_hidden.py
import pytest

from stockroom.rules import Product, needs_restock, remove


@pytest.mark.skip(reason="fails, look at it later")
def test_product_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is False


@pytest.mark.xfail(reason="remove refuses to empty the stock")
def test_remove_can_empty_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantty == 0
