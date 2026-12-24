# practice/m08/refactoring-with-tests/solution/test_order_text.py
from stockroom.rules import Product, needs_restock


def units_to_order(product):
    """Return the units that bring the product to twice its reorder point."""
    return product.reorder_point * 2 - product.quantity


def order_line(product):
    units = units_to_order(product)
    word = "unit" if units == 1 else "units"
    return f"{product.sku}: {units} {word}\n"


def order_text(products):
    """Return one line for each product that needs restock."""
    return "".join(order_line(p) for p in products if needs_restock(p))


PRODUCTS = [
    Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=1),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
]


def test_each_low_product_has_a_line():
    assert order_text(PRODUCTS) == "KEY-001: 1 unit\nMOU-001: 7 units\n"


def test_nothing_low_gives_an_empty_text():
    assert order_text(PRODUCTS[:1]) == ""
