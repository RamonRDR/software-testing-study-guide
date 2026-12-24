# practice/m05/api-tests/solution/test_refusals.py
import pytest
from fastapi.testclient import TestClient

from stockroom.api import create_app
from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def client():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    return TestClient(create_app(stock))


def test_removal_above_the_stock_is_refused(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 11})
    assert response.status_code == 409
    assert response.json() == {"detail": "CAB-001 has 10 units, cannot remove 11"}


def test_zero_units_is_an_invalid_request(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 0})
    assert response.status_code == 422
