import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock, UnknownProduct


@pytest.fixture
def stock():
    return Stock([
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
    ])


def quantities(stock):
    return {product.sku: product.quantity for product in stock.products()}


def test_products_are_in_sku_order(stock):
    assert [product.sku for product in stock.products()] == ["CAB-001", "MOU-001"]


def test_add_rejects_a_repeated_sku(stock):
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))
    assert stock.get("CAB-001").name == "USB cable"


def test_receive_and_remove_change_one_product(stock):
    stock.receive("CAB-001", 5)
    stock.remove("CAB-001", 2)
    assert quantities(stock) == {"CAB-001": 13, "MOU-001": 3}


@pytest.mark.parametrize("operation", ["receive", "remove"])
def test_unknown_product(stock, operation):
    with pytest.raises(UnknownProduct, match="KEY-001 is not in the stock"):
        getattr(stock, operation)("KEY-001", 1)


def test_failed_remove_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove("MOU-001", 4)
    assert quantities(stock) == {"CAB-001": 10, "MOU-001": 3}


def test_remove_all_takes_from_each_product(stock):
    stock.remove_all({"CAB-001": 1, "MOU-001": 3})
    assert quantities(stock) == {"CAB-001": 9, "MOU-001": 0}


@pytest.mark.parametrize(("amounts", "error"), [
    ({"CAB-001": 1, "MOU-001": 4}, InsufficientStock),
    ({"CAB-001": 1, "KEY-001": 1}, UnknownProduct),
    ({"CAB-001": 1, "MOU-001": 0}, ValueError),
])
def test_failed_remove_all_changes_nothing(stock, amounts, error):
    with pytest.raises(error):
        stock.remove_all(amounts)
    assert quantities(stock) == {"CAB-001": 10, "MOU-001": 3}


def test_to_restock_lists_only_low_products(stock):
    assert stock.to_restock() == ["MOU-001"]
