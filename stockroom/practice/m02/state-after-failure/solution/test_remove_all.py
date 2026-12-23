# practice/m02/state-after-failure/solution/test_remove_all.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock, UnknownProduct


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.mark.parametrize(("amounts", "error"), [
    pytest.param({"CAB-001": 1, "MOU-001": 4}, InsufficientStock, id="second is short"),
    pytest.param({"CAB-001": 1, "KEY-001": 1}, UnknownProduct, id="second is unknown"),
])
def test_a_refused_remove_all_changes_no_product(amounts, error):
    stock = make_stock()
    before = stock.products()

    with pytest.raises(error):
        stock.remove_all(amounts)

    assert stock.products() == before
