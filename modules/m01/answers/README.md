# M01 Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Answers to the guided activities of M01. Try each activity first. When a question is open, the text says what a good answer needs.

## assert and Its Failure Report

```python
# practice/m01/assert-and-introspection/solution/test_remove.py
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    left = remove(cable, 3)
    assert left.quantity == 7
```

```text
$ python practice/check.py m01/assert-and-introspection --solution
Tests that pass on the correct code: 1
caught  remove-adds-units: remove adds units instead of taking them
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

The original line asked whether `left` counts as true. `remove` returns a `Product` with or without the defects, so the answer was always yes. The text after the comma is only shown when the `assert` fails.

Comparing the whole product, `assert left == Product("CAB-001", "USB cable", quantity=7, reorder_point=4)`, would also find a `remove` that changes the name or the reorder point. The cost is that the test depends on every field: a new field in `Product` may force you to change it. Both answers pass the checker. A good one says which rule the test is about.

## Arrange, Act, Assert

The preparation is the creation of the `Stock`, and the action is `remove_all`. The checks were in the wrong place, before the action, so they only confirmed the numbers that the test itself had just written. After the action, nothing was compared.

```python
# practice/m01/arrange-act-assert/solution/test_remove_all.py
from stockroom.rules import Product
from stockroom.stock import Stock


def test_remove_all_takes_from_each_product():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])

    stock.remove_all({"CAB-001": 4, "MOU-001": 2})

    assert stock.get("CAB-001").quantity == 6
    assert stock.get("MOU-001").quantity == 1
```

```text
$ python practice/check.py m01/arrange-act-assert --solution
Tests that pass on the correct code: 1
caught  remove-ignores-amount: remove always takes one unit
caught  m01-remove-all-stops-early: remove_all changes only the first product
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

10 minus 4 is 6, and 3 minus 2 is 1. The test needs to check both products: the first one is right even when `remove_all` forgets the rest. The two `assert` lines belong together, because they check the result of one action.

## Names That Explain Behavior

pytest finds only one test. The two functions are called `test_remove`, so the second replaced the first, and the check with 10 units never ran. That is why `remove-rejects-last-unit` is missed.

```python
# practice/m01/test-names/solution/test_remove.py
from stockroom.rules import Product, remove


def test_remove_can_empty_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0


def test_remove_takes_the_amount_from_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
```

```text
$ python practice/check.py m01/test-names --solution
Tests that pass on the correct code: 2
caught  remove-rejects-last-unit: remove refuses to empty the stock
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Other names are also right if they say the situation and the result. `test_remove_10` and `test_remove_3` would satisfy the checker, but they would not tell you which rule broke.

## Selecting Which Tests to Run

1. The node ID chooses exactly one test:

```text
$ python -m pytest -q tests/test_rules.py::test_remove_can_empty_the_stock
.                                                                        [100%]
1 passed in 0.01s
```

2. A path and an expression can be used together:

```text
$ python -m pytest -q --collect-only -k "remove and not all" tests/test_stock.py
tests/test_stock.py::test_receive_and_remove_change_one_product
tests/test_stock.py::test_unknown_product[remove]
tests/test_stock.py::test_failed_remove_changes_nothing

3/11 tests collected (8 deselected) in 0.01s
```

3. A command accepts more than one path:

```text
$ python -m pytest -q --collect-only -k restock tests/test_rules.py tests/test_stock.py
tests/test_rules.py::test_restock_at_or_below_the_reorder_point[3-True]
tests/test_rules.py::test_restock_at_or_below_the_reorder_point[4-True]
tests/test_rules.py::test_restock_at_or_below_the_reorder_point[5-False]
tests/test_stock.py::test_to_restock_lists_only_low_products

4/39 tests collected (35 deselected) in 0.01s
```

`-k stock` also searches the name of the file. `test_unknown_product` is in `test_stock.py`, so it is chosen, together with every other test in that file. If you want only names of functions, look at the list first and choose a more precise piece.

## Testing Exceptions

```python
# practice/m01/testing-exceptions/solution/test_errors.py
import pytest

from stockroom.rules import InsufficientStock, Product, receive, remove


def test_receive_refuses_zero_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(ValueError, match="amount must be at least 1"):
        receive(cable, 0)


def test_remove_refuses_more_than_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(InsufficientStock, match="has 10 units, cannot remove 11"):
        remove(cable, 11)
```

```text
$ python practice/check.py m01/testing-exceptions --solution
Tests that pass on the correct code: 2
caught  m01-receive-accepts-zero: receive accepts zero units
caught  m01-remove-loses-its-error: remove no longer raises InsufficientStock
caught  m01-error-shows-wrong-stock: the InsufficientStock message shows the wrong stock
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

In the first test, `CAB-1` is not a valid SKU. `Product` raised `ValueError` inside the block, and `receive` was never called. With a valid product outside the block and `match`, only the refusal of the amount makes the test pass.

In the second, `Exception` accepted everything. With the defect `m01-remove-loses-its-error`, `remove` tries to create a product with -1 units, and `Product` raises `ValueError`. It is an exception, but not the one that the rule promises. The `match` finds the last defect, where the message shows the wrong stock.

A shorter `match` is fine if it includes the 10, which is the number that this defect changes.

## Comparing Numbers and Collections

The first test would accept 2, or even 3.4, because `abs=1` allows a difference of one day. The second would accept `["MOU-001", "KEY-001"]`, in the wrong order, and also a list with a repeated SKU.

```python
# practice/m01/comparing-values/solution/test_reports.py
from stockroom.forecast import days_left
from stockroom.rules import Product
from stockroom.stock import Stock


def test_days_left_keeps_the_fraction():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert days_left(cable, 4) == 2.5


def test_restock_list_is_in_sku_order():
    stock = Stock([
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    ])
    assert stock.to_restock() == ["KEY-001", "MOU-001"]
```

```text
$ python practice/check.py m01/comparing-values --solution
Tests that pass on the correct code: 2
caught  days-left-rounds: days_left drops the fraction of a day
caught  m01-products-keep-entry-order: products come in the order in which they were added
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Here `pytest.approx` is not needed: 10 divided by 4 is exactly 2.5, and the computer can keep this number without approximation. `pytest.approx(2.5)`, with the default tolerance, is also a good answer, and it is safer if someone changes the numbers later.

In the second test, the products are added with the mouse first on purpose. If they were already in SKU order, a function that does not sort would give the same result.

## Markers, skip and xfail

Without the `skip`, the first test fails with `assert True is False`. The rule says that a product at its reorder point needs restock, so the code is right and the expectation is wrong.

Without the `xfail`, the second fails with an `AttributeError`: the test says `quantty` instead of `quantity`. The reason of the marker was false. `remove` does empty the stock, and the `xfail` accepted a typing mistake as if it were the known problem. With `raises=AssertionError`, it would have been noticed.

```python
# practice/m01/markers-skip-xfail/solution/test_hidden.py
from stockroom.rules import Product, needs_restock, remove


def test_product_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True


def test_remove_can_empty_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0
```

```text
$ python practice/check.py m01/markers-skip-xfail --solution
Tests that pass on the correct code: 2
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  remove-rejects-last-unit: remove refuses to empty the stock
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Neither problem was in Stockroom, and while the tests were silenced, both rules had no protection. Deleting the tests would also remove the markers, but the checker would then find no tests.

## Reading Reports and Exit Codes

1. **0.** All the tests of the rules pass.
2. **0.** The only test was skipped.
3. **5.** The expression has a typing mistake, `supplyer`, so all the tests were left out.
4. **4.** The file is called `test_outcomes.py`, and the path does not exist.

```text
$ python -m pytest -q -ra practice/m01/reading-reports/example/test_all_skipped.py
s                                                                        [100%]
=========================== short test summary info ============================
SKIPPED [1] practice/m01/reading-reports/example/test_all_skipped.py:7: fails, look at it later
1 skipped in 0.01s
```

```text
$ python -m pytest -q -k supplyer practice/m01/reading-reports/example/test_outcomes.py
5 deselected in 0.01s
```

```text
$ python -m pytest -q practice/m01/reading-reports/example/test_outcome.py
no tests ran in 0.00s
ERROR: file or directory not found: practice/m01/reading-reports/example/test_outcome.py
```

The second command gives 0 without checking any rule. The report shows it: the letter is `s`, and the last line says "1 skipped" and has no "passed". The test even expects 8, which is wrong, and nobody notices while it is skipped.

A good answer looks at the number of tests that passed, not only at the absence of failures.

[Back to the guide](../../../README.md)
