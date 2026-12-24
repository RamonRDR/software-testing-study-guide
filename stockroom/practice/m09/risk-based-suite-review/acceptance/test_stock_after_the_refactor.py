# practice/m09/risk-based-suite-review/acceptance/test_stock_after_the_refactor.py
"""Fixed tests: they show that the new stock.py follows the same rules."""
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock, UnknownProduct

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def test_products_come_in_sku_order():
    assert Stock([MOUSE, CABLE]).products() == [CABLE, MOUSE]


def test_units_come_in_and_go_out():
    stock = Stock([CABLE, MOUSE])
    stock.receive("CAB-001", 5)
    stock.remove("MOU-001", 1)
    assert [p.quantity for p in stock.products()] == [15, 2]
    assert stock.to_restock() == ["MOU-001"]


@pytest.mark.parametrize(("amounts", "error"), [
    ({"CAB-001": 2, "MOU-001": 4}, InsufficientStock),
    ({"CAB-001": 2, "KEY-001": 1}, UnknownProduct),
])
def test_a_refused_order_changes_nothing(amounts, error):
    stock = Stock([CABLE, MOUSE])
    with pytest.raises(error):
        stock.remove_all(amounts)
    assert stock.products() == [CABLE, MOUSE]


def test_a_repeated_sku_is_refused():
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        Stock([CABLE, CABLE])
