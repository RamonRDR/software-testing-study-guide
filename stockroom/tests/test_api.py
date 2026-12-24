import pytest
from fastapi.testclient import TestClient

from stockroom.api import create_app
from stockroom.rules import Product
from stockroom.stock import Stock

CABLE = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}


@pytest.fixture
def client():
    return TestClient(create_app(Stock([Product(**CABLE)])))


def test_read_products(client):
    assert client.get("/products").json() == [CABLE]
    assert client.get("/products/CAB-001").json() == CABLE


def test_remove_units(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 10})
    assert (response.status_code, response.json()) == (200, {**CABLE, "quantity": 0})
    assert client.get("/products/CAB-001").json()["quantity"] == 0


def test_unknown_product(client):
    for response in (client.get("/products/KEY-001"),
                     client.post("/products/KEY-001/removals", json={"amount": 1})):
        assert response.status_code == 404
        assert response.json() == {"detail": "KEY-001 is not in the stock"}


def test_not_enough_stock(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 11})
    assert response.status_code == 409
    assert response.json() == {"detail": "CAB-001 has 10 units, cannot remove 11"}
    assert client.get("/products/CAB-001").json() == CABLE


@pytest.mark.parametrize("body", [{}, {"amount": 0}, {"amount": "2"}, {"amount": 1.5}])
def test_invalid_body(client, body):
    assert client.post("/products/CAB-001/removals", json=body).status_code == 422
