# practice/m09/risk-based-suite-review/solution/test_purchasing.py
import pytest

from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product


@pytest.mark.parametrize(("target", "boxes"), [
    pytest.param(22, 2, id="exactly two full boxes"),
    pytest.param(23, 3, id="one unit more"),
])
def test_boxes_reach_the_target(target, boxes):
    cable = Product("CAB-001", "USB cable", quantity=2, reorder_point=4)
    assert boxes_to_order(cable, target=target, box=10) == boxes
