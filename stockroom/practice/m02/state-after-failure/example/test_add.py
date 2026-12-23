# practice/m02/state-after-failure/example/test_add.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


def test_a_refused_product_does_not_replace_the_first_one():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    stock = Stock([cable])

    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))

    assert stock.products() == [cable]
