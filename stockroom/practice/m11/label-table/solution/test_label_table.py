# practice/m11/label-table/solution/test_label_table.py
import pytest

from stockroom.labels import label
from stockroom.rules import Product


def make_label(quantity, box):
    """Return the label of a cable with reorder point 4."""
    cable = Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)
    return label(cable, f=1 if box else 0)


@pytest.mark.parametrize(("quantity", "box", "text"), [
    pytest.param(0, False, "001 OUT USB CABLE", id="shelf, empty"),
    pytest.param(4, False, "001 * USB CABLE", id="shelf, at the reorder point"),
    pytest.param(5, False, "001 USB CABLE", id="shelf, enough"),
    pytest.param(0, True, "001 USB CABLE x0", id="box, empty"),
    pytest.param(4, True, "001 USB CABLE x4", id="box, at the reorder point"),
    pytest.param(5, True, "001 USB CABLE x5", id="box, enough"),
])
def test_label(quantity, box, text):
    assert make_label(quantity, box) == text
