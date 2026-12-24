# practice/m05/api-tests/example/test_products.py
import pytest
from fastapi.testclient import TestClient

from stockroom.api import create_app
from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def client():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    return TestClient(create_app(stock))


def test_removed_units_leave_the_stock(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 3})
    assert response.status_code == 200
    assert response.json() == {
        "sku": "CAB-001", "name": "USB cable", "quantity": 7, "reorder_point": 4}
    assert client.get("/products/CAB-001").json()["quantity"] == 7


def test_unknown_product(client):
    response = client.get("/products/KEY-001")
    assert response.status_code == 404
    assert response.json() == {"detail": "KEY-001 is not in the stock"}
