# practice/m03/conftest/example/low/conftest.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    """Two cables, below the reorder point."""
    return Stock([Product("CAB-001", "USB cable", quantity=2, reorder_point=4)])
