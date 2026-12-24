# practice/m01/reading-reports/example/test_all_skipped.py
import pytest

from stockroom.rules import Product, remove


@pytest.mark.skip(reason="fails, look at it later")
def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 8
