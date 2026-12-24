# Fixture Scope

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose a scope by weighing speed against isolation

## Prerequisites

[Setup and Cleanup with yield](../setup-and-cleanup/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

The scope of a fixture says how long its value lives. With the default, `function`, each test gets a new one. With `scope="module"`, all the tests of a file share one value, and with `scope="session"`, all the tests of the run do. Code after `yield` then runs only once, when the last of those tests ends.

A wider scope saves time when the preparation is slow. In exchange, you lose isolation: one test can now affect the result of another. Ask two questions, in this order:

1. Can a test change the value? If so, keep `function`.
2. If not, is the preparation slow enough to matter? If it is not, keep `function` as well.

A `Product` cannot be changed, so tests can share it. A `Stock` changes in place, so they cannot.

## Examples

Here a whole file shares one stock:

```python
# practice/m03/fixture-scope/example/test_shared_stock.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture(scope="module")
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_adds_units(stock):
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    cable = stock.get("CAB-001")
    assert cable.quantity == 7
```

In the second file, only the products are shared, and each test builds its own stock from them. A fixture asks for another in the same way as a test, with a parameter:

```python
# from practice/m03/fixture-scope/example/test_shared_products.py
@pytest.fixture(scope="module")
def products():
    return (Product("CAB-001", "USB cable", quantity=10, reorder_point=4),)


@pytest.fixture
def stock(products):
    return Stock(products)
```

The option `--setup-show` displays when each fixture is prepared (SETUP) and cleaned up (TEARDOWN). The letter is the scope: `M` for module, `F` for function.

```bash
python -m pytest -q --tb=short --setup-show practice/m03/fixture-scope/example/test_shared_stock.py
python -m pytest -q --setup-show practice/m03/fixture-scope/example/test_shared_products.py
```

## Expected results

With the shared stock, there is one SETUP for two tests. The second test expected 10 minus 3, but the first had already added 5, so it found 12:

```text
$ python -m pytest -q --tb=short --setup-show practice/m03/fixture-scope/example/test_shared_stock.py
    SETUP    M stock
        practice/m03/fixture-scope/example/test_shared_stock.py::test_receive_adds_units (fixtures used: stock) .
        practice/m03/fixture-scope/example/test_shared_stock.py::test_remove_takes_units (fixtures used: stock) F
    TEARDOWN M stock
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m03/fixture-scope/example/test_shared_stock.py:21: in test_remove_takes_units
    assert cable.quantity == 7
E   AssertionError: assert 12 == 7
E    +  where 12 = Product(sku='CAB-001', name='USB cable', quantity=12, reorder_point=4).quantity
=========================== short test summary info ============================
FAILED practice/m03/fixture-scope/example/test_shared_stock.py::test_remove_takes_units
1 failed, 1 passed in 0.02s
```

In the second file, `products` is prepared once and `stock` twice:

```text
$ python -m pytest -q --setup-show practice/m03/fixture-scope/example/test_shared_products.py
    SETUP    M products
        SETUP    F stock (fixtures used: products)
        practice/m03/fixture-scope/example/test_shared_products.py::test_receive_adds_units (fixtures used: products, stock) .
        TEARDOWN F stock
        SETUP    F stock (fixtures used: products)
        practice/m03/fixture-scope/example/test_shared_products.py::test_remove_takes_units (fixtures used: products, stock) .
        TEARDOWN F stock
    TEARDOWN M products
2 passed in 0.01s
```

## Common errors

Widening the scope to save time without measuring: creating a small object costs almost nothing. "ScopeMismatch": a fixture with a wide scope asked for one with a narrower scope, which would end too early. Correcting the expected number to make the shared version pass: 12 would be right only while the other test runs first.

## Safety

With a wide scope, the resource stays open until the last test that shares it. Be even more careful when it is something outside the test, such as a file.

## Guided activity

This file passes, and still the shared stock hides a defect:

```python
# practice/m03/fixture-scope/start/test_restock.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture(scope="module")
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=4, reorder_point=4)])


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 2)
    assert stock.get("CAB-001").quantity == 2


def test_product_at_its_reorder_point_needs_restock(stock):
    assert stock.to_restock() == ["CAB-001"]
```

Run the checker. Which rule is missed, and how many units does the second test really see? Correct the scope and run the checker again:

```bash
python practice/check.py m03/fixture-scope
```

Then choose a scope for each fixture, and say why:

1. A tuple with three products.
2. A price table that takes four seconds to build and that the tests only read.
3. A `Stock` that takes four seconds to build and that some tests change.

Compare with the [answer](../answers/README.md#fixture-scope).

## Summary

Start with `function`. Widen the scope only for something slow that no test changes. A shared object that changes can make a test fail, or make it pass while hiding a defect.

## Navigation

[Guide](../../../README.md) · [Previous: Setup and Cleanup with yield](../setup-and-cleanup/README.md) · [Next: Sharing Fixtures with conftest.py](../conftest/README.md)
