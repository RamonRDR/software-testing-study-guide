# practice/m08/refactoring-with-tests/example/test_2_wrong_step.py
from stockroom.rules import Product, needs_restock


def mark(product):
    """Return the text that warns about the stock."""
    if needs_restock(product):
        return "* "
    if product.quantity == 0:
        return "OUT "
    return ""


def label(p, w=20, f=0):
    s = p.name.strip().upper()
    if len(s) > w:
        s = s[:w - 1] + "."
    if f == 1:
        s = s + " x" + str(p.quantity)
    else:
        s = mark(p) + s
    return p.sku[4:] + " " + s


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_a_normal_product_has_no_mark():
    assert label(cable(5)) == "001 USB CABLE"


def test_a_low_product_has_a_star():
    assert label(cable(4)) == "001 * USB CABLE"


def test_an_empty_product_is_out():
    assert label(cable(0)) == "001 OUT USB CABLE"
