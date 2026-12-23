# practice/m02/negative-cases/start/test_product.py
import pytest

from stockroom.rules import Product


def test_invalid_product_is_refused():
    with pytest.raises(ValueError):
        Product("cab-001", "   ", quantity=-1, reorder_point=-1)
