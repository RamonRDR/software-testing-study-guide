# Testing a Small API

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Test the status, body and errors of a small FastAPI application in process

## Prerequisites

[Testing a Command Line](../command-line-tests/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A web API receives a request and returns a response. The response has two parts that a client depends on: the status, a number that says how it went, and the body, here in JSON.

FastAPI is a Python library for writing such APIs. The API of Stockroom is small: `create_app(stock)` returns an application that reads and changes the stock it receives. `TestClient`, which comes with FastAPI, sends requests to the application inside the same process. No server is started, and nothing goes through the network.

The rules already have their own tests. At this level, the risk is in the translation: does each error of the rules become the right answer? Stockroom promises three:

- 404: the product does not exist.
- 409: the request is well formed, but the stock does not allow it.
- 422: the data sent is not valid, such as an amount of 0. FastAPI answers this before our code runs.

A program that calls the API decides what to do by the status, so "some error" is not enough.

## Examples

Each test receives a client with its own stock. To remove units, the client sends a POST request with the amount in JSON:

```python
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
```

```bash
python -m pytest -q practice/m05/api-tests/example
```

## Expected results

```text
$ python -m pytest -q practice/m05/api-tests/example
..                                                                       [100%]
2 passed in 0.27s
```

The first test checks the answer and then asks for the product again. An API that calculated 7 without keeping it would pass only the first part.

## Common errors

Checking only the status: the body can have the wrong product or the wrong message. Accepting any status that is not 200: a client cannot tell "try a smaller amount" from "this product does not exist". Repeating through the API every case of the rules: one case for each kind of answer is enough. Being surprised by a Python exception in the test instead of a status: `TestClient` passes on an error that the application did not handle. For a real client it would be a 500, and it is a defect to correct.

## Safety

Never point these tests at a published address. With `TestClient`, the requests stay in the process and the data is invented.

## Guided activity

The start folder has the same client as the example and one test:

```python
# from practice/m05/api-tests/start/test_refusals.py
def test_removal_above_the_stock_is_refused(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 11})
    assert response.status_code != 200
```

Run the checker:

```bash
python practice/check.py m05/api-tests
```

Make this test find the first two defects: the wrong status, and an answer that does not say how many units there are. Then add a test for a request with an amount of 0. Compare with the [answer](../answers/README.md#testing-a-small-api).

One more question: with the third defect planted, your new test does not fail because of a wrong status. How does it fail, and why? This command shows the report:

```bash
python practice/check.py m05/api-tests --show api-accepts-zero
```

## Summary

Test an API in the same process with a client, and check the exact status and the body. Write one case for each kind of answer, and leave the many cases to the tests of the rules.

## Navigation

[Guide](../../../README.md) · [Previous: Testing a Command Line](../command-line-tests/README.md) · [Next: Contracts Between Layers](../contract-between-layers/README.md)
