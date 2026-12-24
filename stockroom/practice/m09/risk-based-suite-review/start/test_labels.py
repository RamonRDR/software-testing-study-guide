# practice/m09/risk-based-suite-review/start/test_labels.py
import pytest

from stockroom.labels import label
from stockroom.rules import Product


@pytest.mark.parametrize(("name", "text"), [
    ("USB cable", "001 USB CABLE"),
    ("Mouse", "001 MOUSE"),
    ("Keyboard", "001 KEYBOARD"),
    ("USB hub", "001 USB HUB"),
])
def test_shelf_label(name, text):
    assert label(Product("CAB-001", name, quantity=10, reorder_point=4)) == text


def test_box_label():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert label(cable, f=1) == "001 USB CABLE x10"
