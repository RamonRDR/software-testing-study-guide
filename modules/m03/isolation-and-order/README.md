# Isolation and Test Order

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Find and remove state shared between tests

## Prerequisites

[Parametrized Fixtures](../parametrized-fixtures/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

An isolated test gives the same result alone, with the others, and in any order. When tests share something that changes, one of them can depend on what another did before. The suite passes until someone runs a single test, removes one or changes the order.

The shared thing is often easy to miss:

- an object or a dictionary created at the top of the file;
- a fixture with a wide scope whose value changes;
- an attribute of a class;
- a file in a fixed place.

pytest runs the tests of a file from top to bottom and has no option of its own to reverse them. But when you write node IDs on the command line, it runs them in the order you wrote.

## Examples

This file has a single stock, created when the file is imported:

```python
# practice/m03/isolation-and-order/example/test_order.py
from stockroom.rules import Product
from stockroom.stock import Stock

STOCK = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_adds_units():
    STOCK.receive("CAB-001", 5)
    cable = STOCK.get("CAB-001")
    assert cable.quantity == 15


def test_remove_takes_units():
    STOCK.remove("CAB-001", 3)
    cable = STOCK.get("CAB-001")
    assert cable.quantity == 12
```

Run it normally, and then with the two tests in the opposite order:

```bash
python -m pytest -q practice/m03/isolation-and-order/example/test_order.py
python -m pytest -q --tb=short practice/m03/isolation-and-order/example/test_order.py::test_remove_takes_units practice/m03/isolation-and-order/example/test_order.py::test_receive_adds_units
```

## Expected results

In the order of the file, everything looks fine:

```text
$ python -m pytest -q practice/m03/isolation-and-order/example/test_order.py
..                                                                       [100%]
2 passed in 0.01s
```

In the opposite order, both fail:

```text
$ python -m pytest -q --tb=short practice/m03/isolation-and-order/example/test_order.py::test_remove_takes_units practice/m03/isolation-and-order/example/test_order.py::test_receive_adds_units
FF                                                                       [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m03/isolation-and-order/example/test_order.py:17: in test_remove_takes_units
    assert cable.quantity == 12
E   AssertionError: assert 7 == 12
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
___________________________ test_receive_adds_units ____________________________
practice/m03/isolation-and-order/example/test_order.py:11: in test_receive_adds_units
    assert cable.quantity == 15
E   AssertionError: assert 12 == 15
E    +  where 12 = Product(sku='CAB-001', name='USB cable', quantity=12, reorder_point=4).quantity
=========================== short test summary info ============================
FAILED practice/m03/isolation-and-order/example/test_order.py::test_remove_takes_units
FAILED practice/m03/isolation-and-order/example/test_order.py::test_receive_adds_units
2 failed in 0.02s
```

The number 12 was the clue. The test says that it removes 3 units, but nothing in it explains 12: it is 10, plus the 5 of the other test, minus 3. The repair is to give each test its own stock, with a fixture of `function` scope, and to expect 7.

## Common errors

Fixing the order so that the suite passes: the dependence remains, only hidden. Undoing the change at the end of the test: that does not run if the test fails. Copying the number from the failure into the `assert`: first find out who changed the data. Looking only at the test that failed: often the one that changed the shared state passed.

## Safety

When tests share something real, such as a file or a database, the order can also decide what is deleted. Isolate that first.

## Guided activity

This file passes in its own order, but it shares two things between the tests:

```python
# practice/m03/isolation-and-order/start/test_orders.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

ORDER = {"CAB-001": 2, "MOU-001": 1}


@pytest.fixture(scope="module")
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove_all_takes_the_units(stock):
    stock.remove_all(ORDER)
    assert stock.get("CAB-001").quantity == 8


def test_refused_order_changes_nothing(stock):
    ORDER["MOU-001"] = 4
    with pytest.raises(InsufficientStock):
        stock.remove_all(ORDER)
    assert stock.get("CAB-001").quantity == 8
```

For this exercise the checker also runs the suite from the last test to the first. Run the three commands:

```bash
python -m pytest -q practice/m03/isolation-and-order/start
python -m pytest -q --tb=short practice/m03/isolation-and-order/start/test_orders.py::test_refused_order_changes_nothing practice/m03/isolation-and-order/start/test_orders.py::test_remove_all_takes_the_units
python practice/check.py m03/isolation-and-order
```

Find both shared things and give each test its own data. One expected number has to change as well. Finish when the checker accepts the suite. Why is it not enough to correct the scope of the fixture? Compare with the [answer](../answers/README.md#isolation-and-test-order).

## Summary

If a test only passes after another, they share state. Run it alone and in another order, find what changes, and give each test its own data. The next module shows what to do when the code depends on something that a test cannot create.

## Navigation

[Guide](../../../README.md) · [Previous: Parametrized Fixtures](../parametrized-fixtures/README.md)
