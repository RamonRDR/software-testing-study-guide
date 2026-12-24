# practice/m11/api-answers/start/test_answers.py
import pytest
from fastapi.testclient import TestClient

from stockroom.api import create_app
from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def client():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    return TestClient(create_app(stock))


def test_removal_is_accepted(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 3})
    assert response.status_code == 200
