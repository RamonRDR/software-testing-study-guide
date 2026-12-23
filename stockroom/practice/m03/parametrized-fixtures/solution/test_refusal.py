# practice/m03/parametrized-fixtures/solution/test_refusal.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.fixture(params=["new", "after_refusal"])
def stock(request):
    stock = make_stock()
    if request.param == "after_refusal":
        with pytest.raises(InsufficientStock):
            stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    return stock


def test_only_the_mouse_needs_restock(stock):
    assert stock.to_restock() == ["MOU-001"]


def test_all_the_cables_can_leave(stock):
    stock.remove("CAB-001", 10)
    assert stock.get("CAB-001").quantity == 0
