# practice/m02/from-rule-to-cases/example/test_add.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


def make_cable(name="USB cable"):
    return Product("CAB-001", name, quantity=10, reorder_point=4)


def test_an_added_product_is_in_the_stock():
    stock = Stock()
    stock.add(make_cable())
    assert stock.get("CAB-001") == make_cable()


def test_a_repeated_sku_is_refused():
    stock = Stock([make_cable()])
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(make_cable(name="Another cable"))
