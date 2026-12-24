# practice/m11/impossible-orders/start/test_impossible_orders.py
import pytest

from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product


@pytest.fixture
def cable():
    return Product("CAB-001", "USB cable", quantity=2, reorder_point=4)


def test_target_far_below_the_reorder_point(cable):
    with pytest.raises(ValueError):
        boxes_to_order(cable, target=1, box=10)
