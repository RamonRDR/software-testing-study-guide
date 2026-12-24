# practice/m06/reading-tracebacks/solution/test_stock_lines.py
from stockroom.rules import Product
from stockroom.stock import Stock, UnknownProduct


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def read_skus(text):
    """Return the SKUs of a list separated by commas."""
    return [sku.strip() for sku in text.split(",")]


def stock_lines(stock, skus):
    """Return one line for each SKU, also for the unknown ones."""
    lines = []
    for sku in skus:
        try:
            lines.append(f"{sku}: {stock.get(sku).quantity} units")
        except UnknownProduct as error:
            lines.append(f"not found: {error}")
    return lines


def test_one_line_for_each_sku():
    skus = read_skus("CAB-001, MOU-001")
    assert stock_lines(make_stock(), skus) == ["CAB-001: 10 units", "MOU-001: 3 units"]


def test_an_unknown_sku_has_a_line_too():
    assert stock_lines(make_stock(), ["KEY-001"]) == ["not found: KEY-001 is not in the stock"]
