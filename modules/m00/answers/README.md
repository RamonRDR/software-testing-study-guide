# M00 Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Answers to the guided activities of M00. Try each activity first. When a question is open, the text says what a good answer needs.

## Why Test Software

1. **Yes.** The limit is a decision, and an order exactly at the limit is the case that people get wrong. The test finds `>` written as `>=`, or the opposite.
2. **No.** It runs once, and you check the result by looking at twelve photos. A copy of the files protects you more than a test.
3. **Yes.** A defect that already happened can return. The test repeats the case that gave the wrong total.
4. **No.** Python already tests `len`. Test your own rules.

A good answer names the defect. "Yes, because it is important" is not enough. Changing the answer to case 2 is fine if the script will be reused.

## Virtual Environment and Pinned Dependencies

pip refuses, and nothing is installed. The message begins like this and then suggests a line with a hash:

```text
ERROR: Hashes are required in --require-hashes mode, but they are missing from some requirements.
```

That hash belongs to the file that was just downloaded. If you copy it without checking, you approve whatever arrived, which is what the hash should prevent. Compare it with a source that you trust, such as the project page on PyPI or the lock of this repository, where the same hash appears for pytest 9.2.0.

## The Stockroom Project

1. Yes. `remove` only refuses when `amount > product.quantity`, and 10 is not greater than 10.
2. No. `SKU_PATTERN` asks for capital letters, so `Product` raises `ValueError`.
3. Yes. `needs_restock` uses `<=`, so being at the reorder point counts.
4. `ValueError`. `receive` requires at least 1.
5. `TypeError`. In Python, `True` counts as the number 1, and `_require_whole_number` refuses it on purpose.

```pycon
>>> from stockroom.rules import Product, needs_restock, receive, remove
>>> cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
>>> remove(cable, 10).quantity
0
>>> Product("cab-001", "USB cable", quantity=10, reorder_point=4)
Traceback (most recent call last):
  ...
ValueError: sku must look like ABC-123
>>> needs_restock(remove(cable, 6))
True
>>> receive(cable, 0)
Traceback (most recent call last):
  ...
ValueError: amount must be at least 1
>>> receive(cable, True)
Traceback (most recent call last):
  ...
TypeError: amount must be a whole number
```

A good answer points to the line of the code, not only to yes or no.

## Your First Test

```python
# practice/m00/first-test/solution/test_remove.py
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
```

```text
$ python practice/check.py m00/first-test --solution
Tests that pass on the correct code: 1
caught  remove-adds-units: remove adds units instead of taking them
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Removing 1 unit would hide the second defect: taking `amount` and taking always 1 give the same result when the amount is 1. Any amount from 2 to 10 works, and so does another function name that starts with `test_`.

## Watching a Test Fail

```python
# practice/m00/watching-a-test-fail/solution/test_restock.py
from stockroom.rules import Product, needs_restock


def test_stock_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True


def test_stock_above_the_reorder_point_does_not_need_restock():
    cable = Product("CAB-001", "USB cable", quantity=5, reorder_point=4)
    assert needs_restock(cable) is False
```

```text
$ python practice/check.py m00/watching-a-test-fail --solution
Tests that pass on the correct code: 2
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  restock-always: every product needs restock
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

The original test used 1 unit, far from the limit, where the correct rule and both defects give the same answer. At exactly 4 units, `<` and `<=` differ. At 5, only a rule that always asks for restock answers yes. Neither of the two tests catches both defects alone.

## Test Files and Project Layout

Two names were wrong: the file `stock_checks.py` and the function `receive_adds_units`. Rename the file to a name such as `test_stock.py`, and the function to `test_receive_adds_units`:

```python
# practice/m00/test-layout/solution/test_stock.py
from stockroom.rules import Product, receive, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def test_remove_takes_units():
    assert remove(make_cable(), 3).quantity == 7
```

```text
$ python practice/check.py m00/test-layout --solution
Tests that pass on the correct code: 2
caught  receive-ignores-amount: receive always adds one unit
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

If the checker says that a defect was missed, look at the number of tests: with 1 instead of 2, one name is still wrong.

## The Daily Test Loop

The test that fails is `test_remove_can_empty_the_stock`. The broken rule: it must be possible to remove all the units. In the whole suite, four tests of other files also fail with this change, because they use the same rule. The checker shows the same failure without changing your files:

```text
$ python practice/check.py tests/test_rules.py --show remove-rejects-last-unit
..F.........................                                             [100%]
=================================== FAILURES ===================================
_______________________ test_remove_can_empty_the_stock ________________________
suite/test_rules.py:22: in test_remove_can_empty_the_stock
    assert remove(make_product(quantity=10), 10).quantity == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
stockroom/rules.py:53: in remove
    raise InsufficientStock(
E   stockroom.rules.InsufficientStock: CAB-001 has 10 units, cannot remove 10
=========================== short test summary info ============================
FAILED suite/test_rules.py::test_remove_can_empty_the_stock - stockroom.rules...
1 failed, 27 passed in 0.05s
```

With `-x`, pytest stops right there and does not run the rest. After you undo the change, `--lf` runs only that test, and it passes. The complete suite then passes, and `git diff stockroom/rules.py` shows nothing. The answers you wrote in the `start` folders are other changes, and you can keep them.

A good answer names the rule in words. "Line 22 failed" says where, not what was broken.

[Back to the guide](../../../README.md)
