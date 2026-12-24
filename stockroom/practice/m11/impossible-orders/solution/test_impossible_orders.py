# practice/m11/impossible-orders/solution/test_impossible_orders.py
import pytest

from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product


@pytest.fixture
def cable():
    return Product("CAB-001", "USB cable", quantity=2, reorder_point=4)


def test_target_equal_to_the_reorder_point_is_refused(cable):
    with pytest.raises(ValueError, match="target must be above the reorder point"):
        boxes_to_order(cable, target=4, box=10)


def test_target_one_above_the_reorder_point_is_accepted(cable):
    assert boxes_to_order(cable, target=5, box=10) == 1


def test_box_without_units_is_refused(cable):
    with pytest.raises(ValueError, match="box must be at least 1"):
        boxes_to_order(cable, target=20, box=0)


def test_box_with_one_unit_is_accepted(cable):
    assert boxes_to_order(cable, target=20, box=1) == 18


def test_target_as_text_is_refused(cable):
    with pytest.raises(TypeError, match="target must be a whole number"):
        boxes_to_order(cable, target="20", box=10)
