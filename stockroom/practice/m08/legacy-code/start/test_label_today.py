# practice/m08/legacy-code/start/test_label_today.py
from stockroom.labels import label
from stockroom.rules import Product


def product(name="USB cable", quantity=10):
    return Product("CAB-001", name, quantity=quantity, reorder_point=4)


def test_shelf_label():
    assert label(product()) == "001 USB CABLE"
