# Your First Fixture

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Move repeated preparation to a fixture and request it by name

## Prerequisites

[Invariants and Property Thinking](../../../modules/m02/invariants-and-properties/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Many tests begin with the same preparation. When it is copied from test to test, the copies slowly become different, and nobody notices which difference was intended.

A fixture is a function that prepares something for a test. You mark it with `@pytest.fixture`, and a test asks for it by writing its name as a parameter. Before running the test, pytest calls the fixture and passes the returned value to that parameter.

By default, each test receives a new value. This matters here, because a `Stock` keeps several products and changes in place: `stock.receive` modifies the object itself, unlike the function `receive` of the rules.

```pycon
>>> from stockroom.rules import Product
>>> from stockroom.stock import Stock
>>> stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
>>> stock.receive("CAB-001", 5)
>>> stock.get("CAB-001").quantity
15
```

If two tests used the same stock, the first would change what the second sees.

## Examples

Both tests ask for `stock`. Neither one calls the fixture: the name of the parameter is enough.

```python
# practice/m03/first-fixture/example/test_stock_fixture.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_adds_units(stock):
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7
```

```bash
python -m pytest -q practice/m03/first-fixture/example
```

## Expected results

```text
$ python -m pytest -q practice/m03/first-fixture/example
..                                                                       [100%]
2 passed in 0.01s
```

The first test leaves its stock with 15 units. Even so, the second one starts from 10 and ends with 7, because pytest called the fixture again for it.

## Common errors

"fixture 'stok' not found": the parameter does not have the same name as any fixture. pytest reports an ERROR, not a failure, because the test did not start. "Fixture "stock" called directly": you wrote `stock()` inside the test; write `stock` as a parameter instead. Moving to a fixture a value that explains the result: if the reader needs it to understand the `assert`, leave it in the test.

## Safety

A fixture runs real code before each test that asks for it. Here it only creates objects in memory. Never prepare a test with data of real people or customers.

## Guided activity

The three tests of `practice/m03/first-fixture/start` copy the same preparation. The last test uses `decide_order`, which says what happens to an order: a paid order ships when there is enough stock.

```python
# practice/m03/first-fixture/start/test_stock.py
from stockroom.orders import decide_order
from stockroom.rules import Product
from stockroom.stock import Stock


def test_receive_adds_units():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_takes_units():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7


def test_order_for_all_ten_units_ships():
    stock = Stock([Product("CAB-001", "USB cable", quantity=12, reorder_point=4)])
    cable = stock.get("CAB-001")
    assert decide_order(cable, 10, paid=True, backorder_allowed=False) == "ship"
```

Run the checker and see which defect is missed:

```bash
python practice/check.py m03/first-fixture
```

Move the preparation to one fixture called `stock`, with 10 units, and make the three tests ask for it. Run the checker again. Which copy was different, and why did it hide a defect? Compare with the [answer](../answers/README.md#your-first-fixture).

## Summary

A fixture gives one place and one name to a preparation. A test asks for it with a parameter and, by default, receives a new value.

## Navigation

[Guide](../../../README.md) · [Next: Setup and Cleanup with yield](../setup-and-cleanup/README.md)
