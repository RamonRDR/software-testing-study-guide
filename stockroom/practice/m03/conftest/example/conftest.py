# practice/m03/conftest/example/conftest.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    """Ten cables, above the reorder point."""
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
