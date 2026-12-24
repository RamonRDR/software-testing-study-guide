# Contracts Between Layers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Run one set of tests against a fake and the real implementation

## Prerequisites

[Testing a Small API](../api-tests/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

In M04, a fake took the place of the real dependency. That only works while the fake behaves like the real one. If they become different, the tests that use the fake pass, and the program fails.

A contract is what the code that uses a part may expect from it: which methods exist, what they return and which errors they raise. A contract test checks only that. You write it once and run it against every implementation, the fake and the real one. If it passes for both, the fake can be trusted in the other tests, for everything that the contract checks.

The tool is one that you already know from M03: a fixture with parameters, where each parameter is an implementation. The tests do not know which one they received.

## Examples

The alerts of Stockroom need a history: `record` keeps that a product had an alert on a day, and `was_sent` tells whether it had one. `SqliteHistory` is the real one. The fake here has a mistake on purpose:

```python
# practice/m05/contract-between-layers/example/test_history_contract.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.database import SqliteHistory

FRIDAY = date(2027, 1, 15)
SATURDAY = date(2027, 1, 16)


class FakeHistory:
    # Wrong on purpose: it forgets the day.
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return sku in self.sent

    def record(self, sku, day):
        self.sent.add(sku)


@pytest.fixture(params=["fake", "sqlite"])
def history(request):
    if request.param == "fake":
        yield FakeHistory()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteHistory(connection)


def test_recorded_alert_was_sent(history):
    history.record("CAB-001", FRIDAY)
    sent = history.was_sent("CAB-001", FRIDAY)
    assert sent is True


def test_alert_counts_only_for_its_day(history):
    history.record("CAB-001", FRIDAY)
    sent = history.was_sent("CAB-001", SATURDAY)
    assert sent is False
```

```bash
python -m pytest -q --tb=short practice/m05/contract-between-layers/example
```

## Expected results

```text
$ python -m pytest -q --tb=short practice/m05/contract-between-layers/example
..F.                                                                     [100%]
=================================== FAILURES ===================================
___________________ test_alert_counts_only_for_its_day[fake] ___________________
practice/m05/contract-between-layers/example/test_history_contract.py:44: in test_alert_counts_only_for_its_day
    assert sent is False
E   assert True is False
=========================== short test summary info ============================
FAILED practice/m05/contract-between-layers/example/test_history_contract.py::test_alert_counts_only_for_its_day[fake]
1 failed, 3 passed in 0.03s
```

The same test passes with `[sqlite]` and fails with `[fake]`. The name of the failure says which side is wrong: the fake answers that the alert of Friday was also sent on Saturday. With this fake, the alerts send nothing on Saturday, but the real program does. A test that expected no message on Saturday would pass here and be wrong.

The correction is in the fake: keep the pair `(sku, day)` instead of only the `sku`.

## Common errors

Changing the contract test so that the fake passes: first decide which behavior is right, and here the real one decides. Testing details of one side, such as the tables or the attribute `sent`: that is not part of the contract. Writing `if` in the test for each implementation: if they must behave differently, it is not one contract. Trusting a fake in what the contract does not check: add the case to the contract first.

## Safety

Run the real side against something that the test creates, such as SQLite in memory. When the real side is a service of another company, a contract test can cost money or change data, so use only the test environment that the company offers.

## Guided activity

`Stock` keeps the products in memory, and `SqliteStock` promises the same operations and errors. This makes `Stock` a good fake for tests that need a stock but not a database. In the start folder, the tests run only against `Stock`:

```python
# practice/m05/contract-between-layers/start/test_stock_contract.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


@pytest.fixture
def stock():
    return Stock()


def test_repeated_sku_is_refused(stock):
    stock.add(CABLE)
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(CABLE)


def test_products_are_in_sku_order(stock):
    stock.add(MOUSE)
    stock.add(CABLE)
    assert stock.products() == [CABLE, MOUSE]


def test_refused_order_changes_nothing(stock):
    stock.add(CABLE)
    stock.add(MOUSE)
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.products() == [CABLE, MOUSE]
```

Run the checker and see which defects are missed:

```bash
python practice/check.py m05/contract-between-layers
```

Change only the fixture and the imports, so that the three tests run against both implementations. Do not copy any test. Then answer: which of these belong to the contract of the two?

1. An unknown SKU raises `UnknownProduct`.
2. The products are still there after the connection closes.
3. The table refuses a negative quantity.

Compare with the [answer](../answers/README.md#contracts-between-layers).

## Summary

Run the same tests against the fake and the real implementation. A difference appears as a failure with the name of the side, before the fake can hide a defect.

## Navigation

[Guide](../../../README.md) · [Previous: Testing a Small API](../api-tests/README.md) · [Next: Fast and Reliable Integration Tests](../reliable-integration/README.md)
