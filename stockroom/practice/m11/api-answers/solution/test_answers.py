# practice/m11/api-answers/solution/test_answers.py
import pytest
from fastapi.testclient import TestClient

from stockroom.api import create_app
from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def client():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    return TestClient(create_app(stock))


def test_removal_answers_with_the_new_quantity(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 3})
    assert response.status_code == 200
    assert response.json() == {
        "sku": "CAB-001", "name": "USB cable", "quantity": 7, "reorder_point": 4}


def test_unknown_product_is_not_found(client):
    response = client.get("/products/KEY-001")
    assert response.status_code == 404
    assert response.json() == {"detail": "KEY-001 is not in the stock"}


def test_amount_as_text_is_refused_and_changes_nothing(client):
    response = client.post("/products/CAB-001/removals", json={"amount": "3"})
    assert response.status_code == 422
    assert client.get("/products/CAB-001").json()["quantity"] == 10
