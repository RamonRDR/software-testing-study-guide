# practice/m11/label-table/start/test_label_table.py
from stockroom.labels import label
from stockroom.rules import Product


def make_label(quantity, box):
    """Return the label of a cable with reorder point 4."""
    cable = Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)
    return label(cable, f=1 if box else 0)


def test_shelf_label_with_enough_stock():
    assert make_label(5, box=False) == "001 USB CABLE"
