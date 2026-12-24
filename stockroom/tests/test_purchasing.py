import pytest

from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


@pytest.mark.parametrize(("quantity", "boxes"), [
    pytest.param(5, 0, id="above the reorder point"),
    pytest.param(4, 2, id="part of a box"),
    pytest.param(0, 2, id="exact boxes"),
    pytest.param(1, 2, id="one unit less"),
])
def test_boxes_to_order(quantity, boxes):
    assert boxes_to_order(cable(quantity), target=20, box=10) == boxes


def test_order_reaches_the_target_without_a_spare_box():
    for quantity in range(5):
        for box in range(1, 25):
            units = boxes_to_order(cable(quantity), target=20, box=box) * box
            assert quantity + units >= 20
            assert quantity + units - box < 20


def test_box_must_have_units():
    assert boxes_to_order(cable(4), target=5, box=1) == 1
    with pytest.raises(ValueError, match="box must be at least 1"):
        boxes_to_order(cable(4), target=5, box=0)


def test_target_must_be_above_the_reorder_point():
    with pytest.raises(ValueError, match="target must be above the reorder point"):
        boxes_to_order(cable(4), target=4, box=10)


@pytest.mark.parametrize("value", [20.1, "20", True])
@pytest.mark.parametrize("field", ["target", "box"])
def test_target_and_box_must_be_whole_numbers(field, value):
    with pytest.raises(TypeError, match=f"{field} must be a whole number"):
        boxes_to_order(cable(4), **{"target": 20, "box": 10, field: value})
