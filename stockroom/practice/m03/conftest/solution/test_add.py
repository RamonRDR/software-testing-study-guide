# practice/m03/conftest/solution/test_add.py
import pytest

from stockroom.rules import Product


def test_add_rejects_a_repeated_sku(stock):
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))
