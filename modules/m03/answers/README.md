# M03 Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Answers to the guided activities of M03. Try each activity first. When a question is open, the text says what a good answer needs.

## Your First Fixture

```python
# practice/m03/first-fixture/solution/test_stock.py
import pytest

from stockroom.orders import decide_order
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


def test_order_for_all_ten_units_ships(stock):
    cable = stock.get("CAB-001")
    assert decide_order(cable, 10, paid=True, backorder_allowed=False) == "ship"
```

```text
$ python practice/check.py m03/first-fixture --solution
Tests that pass on the correct code: 3
caught  receive-ignores-amount: receive always adds one unit
caught  remove-ignores-amount: remove always takes one unit
caught  decision-refuses-last-unit: an order for the whole stock does not ship
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

The copy of the third test had 12 units. The name says that the order takes all ten units, but with 12 there were 2 left over, so a rule that refuses the last unit gave the same answer. With a single preparation, the order is exactly the size of the stock. A good answer names the 12 and the boundary that it hid.

## Setup and Cleanup with yield

Replace `return` with `yield` and close the device afterwards:

```python
# from practice/m03/setup-and-cleanup/solution/test_scanner.py
@pytest.fixture
def scanner():
    device = Scanner()
    device.open()
    yield device
    device.close()
```

```text
$ python practice/check.py m03/setup-and-cleanup --solution
Tests that pass on the correct code: 2
caught  receive-ignores-amount: receive always adds one unit
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

With `== 16` there is 1 failure and 1 test that passes. The first test fails because of the wrong number, and the second still finds the scanner free. If you had written `scanner.close()` at the end of each test, the checker would also accept it, but this last experiment would end with a failure and an error.

## Fixture Scope

`restock-ignores-reorder-point` is missed. The first test removes 2 of the 4 units, so the second sees 2 and not the 4 that its name promises. With 2, both `<` and `<=` ask for restock. Without the shared scope, it sees 4 and finds the defect:

```python
# from practice/m03/fixture-scope/solution/test_restock.py
@pytest.fixture
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=4, reorder_point=4)])
```

```text
$ python practice/check.py m03/fixture-scope --solution
Tests that pass on the correct code: 2
caught  remove-ignores-amount: remove always takes one unit
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

For the three fixtures:

1. `function`. Sharing would be safe, because products do not change, but the preparation costs almost nothing.
2. `module` or `session`. It is slow, and no test changes it.
3. `function`, although it is slow, because some tests change it. A good answer may also share only the slow data that does not change and build a new `Stock` from it, as the example does with `products`.

## Sharing Fixtures with conftest.py

Create `conftest.py` next to the two test files and move the fixture to it:

```python
# practice/m03/conftest/solution/conftest.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
```

`test_add.py` keeps only what it uses, and `test_remove_all.py` does not change:

```python
# practice/m03/conftest/solution/test_add.py
import pytest

from stockroom.rules import Product


def test_add_rejects_a_repeated_sku(stock):
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))
```

```text
$ python practice/check.py m03/conftest --solution
Tests that pass on the correct code: 2
caught  add-replaces-product: adding a repeated SKU replaces the product
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

The error was "fixture 'stock' not found": a fixture inside `test_add.py` does not exist for another file.

Without `low/conftest.py`, `test_low.py` would receive the `stock` of the folder above, with 10 cables. It would fail, because `to_restock()` would return an empty list instead of `["CAB-001"]`.

## Temporary Files with tmp_path

```python
# practice/m03/tmp-path/solution/test_storage.py
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save

MOUSE = Product("MOU-001", "Ratón óptico", quantity=8, reorder_point=5)


def test_load_returns_what_was_saved(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([MOUSE]), path)
    assert load(path).products() == [MOUSE]


def test_accents_are_readable_in_the_file(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([MOUSE]), path)
    assert "Ratón óptico" in path.read_text(encoding="utf-8")
```

```text
$ python practice/check.py m03/tmp-path --solution
Tests that pass on the correct code: 2
caught  save-escapes-accents: save writes accented letters as codes
caught  save-loses-reorder-point: save always writes 0 as the reorder point
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Comparing `products()` with the complete list includes the reorder point, and any field added in the future. For the accents, `load` turns the codes back into letters: the stock returns correctly although the file is hard to read. Only a test that reads the text of the file sees the difference.

## Data Factories

```python
# practice/m03/data-factories/solution/test_products.py
from stockroom.forecast import days_left
from stockroom.rules import Product, needs_restock


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


def test_product_at_its_reorder_point_needs_restock():
    assert needs_restock(make_product(quantity=4, reorder_point=4)) is True


def test_days_left_can_end_in_half_a_day():
    assert days_left(make_product(quantity=7), 2) == 3.5
```

```text
$ python practice/check.py m03/data-factories --solution
Tests that pass on the correct code: 2
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  days-left-rounds: days_left drops the fraction of a day
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

The first test used 3 units, 10 minus 7, one below the reorder point, where `<` and `<=` agree. The second used 10 units and a daily use of 2, which gives exactly 5 days, so dropping the fraction changed nothing.

Other values work too, such as `quantity=5, reorder_point=5`, or 9 units with a daily use of 2, which gives 4.5. A good answer has the deciding values written in the test. `needs_restock(remove(make_product(), 6))` also finds the defect, but the reader has to open the factory to discover that 4 is the reorder point.

## Parametrized Fixtures

```python
# from practice/m03/parametrized-fixtures/solution/test_refusal.py
@pytest.fixture(params=["new", "after_refusal"])
def stock(request):
    stock = make_stock()
    if request.param == "after_refusal":
        with pytest.raises(InsufficientStock):
            stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    return stock
```

```text
$ python practice/check.py m03/parametrized-fixtures --solution
Tests that pass on the correct code: 4
caught  remove-ignores-amount: remove always takes one unit
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

The defect is found by `test_all_the_cables_can_leave[after_refusal]`. With it, the refused order had already taken 2 cables, so only 8 are left and it is not possible to remove 10. The same test with `[new]` passes, because the stock never refused anything. `test_only_the_mouse_needs_restock` passes in both contexts: 8 cables are still above the reorder point.

## Isolation and Test Order

The two shared things are the `stock` with `module` scope and the dictionary `ORDER`, which the second test changes:

```python
# practice/m03/isolation-and-order/solution/test_orders.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove_all_takes_the_units(stock):
    stock.remove_all({"CAB-001": 2, "MOU-001": 1})
    assert stock.get("CAB-001").quantity == 8


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10
```

```text
$ python practice/check.py m03/isolation-and-order --solution
Tests that pass on the correct code: 2
caught  remove-ignores-amount: remove always takes one unit
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

The refused order now starts from 10 cables, not from the 8 that the other test left, and that is the number that changes.

Correcting only the scope is not enough, because `ORDER` would still have 4 mice after the refused order. In reverse order, the other test would then ask for 4 of the 3 mice and be refused. A good answer names both, and does not depend on creating a copy or cleaning up at the end of a test.

[Back to the guide](../../../README.md)
