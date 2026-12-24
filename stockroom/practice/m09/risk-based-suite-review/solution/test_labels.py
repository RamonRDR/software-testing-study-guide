# practice/m09/risk-based-suite-review/solution/test_labels.py
from stockroom.labels import label
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_shelf_label():
    assert label(CABLE) == "001 USB CABLE"


def test_box_label_has_the_units():
    assert label(CABLE, f=1) == "001 USB CABLE x10"
