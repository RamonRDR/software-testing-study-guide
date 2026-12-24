# Order-Dependent Tests

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Expose a hidden dependency by changing the order and running a test alone

## Prerequisites

[Flaky Tests](../flaky-tests/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

M03 showed two tests that shared a stock, and the cause was visible at the top of the file. In a larger suite, you see only a red test, and the one that changed something passed. This lesson shows how to find it.

First, make the dependence appear. A suite that is always run in the same order can hide it for years, until someone adds, removes or selects a test. Run it from the last test to the first, by writing the node IDs in that order.

Then run the test that failed alone. The result tells you what to look for:

- **It passes alone.** Another test left something behind. Look for the one that dirties.
- **It fails alone.** It needs something that another test prepared. Look for the one that helps.

To find the other test, run the red one after half of the tests that came before it. Keep the half that changes the result it has alone, and divide again until one is left.

## Examples

These three tests check the message that `daily_alert` sends. The fixture `send_alert`, at the top of the file, replaces the mail function and returns the recipient and the subject:

```python
# from practice/m07/order-dependence/example/test_buyer.py
def test_default_buyer(send_alert):
    assert send_alert()[0] == "buyer@example.com"


def test_other_buyer(send_alert):
    os.environ["STOCKROOM_BUYER"] = "ana@example.com"
    assert send_alert()[0] == "ana@example.com"


def test_subject(send_alert):
    assert send_alert()[1] == "Products to restock: 1"
```

Run them in the order of the file, and then in reverse:

```bash
python -m pytest -q practice/m07/order-dependence/example
python -m pytest -q --tb=short practice/m07/order-dependence/example/test_buyer.py::test_subject practice/m07/order-dependence/example/test_buyer.py::test_other_buyer practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
```

## Expected results

```text
$ python -m pytest -q practice/m07/order-dependence/example
...                                                                      [100%]
3 passed in 0.01s
```

```text
$ python -m pytest -q --tb=short practice/m07/order-dependence/example/test_buyer.py::test_subject practice/m07/order-dependence/example/test_buyer.py::test_other_buyer practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
..F                                                                      [100%]
=================================== FAILURES ===================================
______________________________ test_default_buyer ______________________________
practice/m07/order-dependence/example/test_buyer.py:33: in test_default_buyer
    assert send_alert()[0] == "buyer@example.com"
E   AssertionError: assert 'ana@example.com' == 'buyer@example.com'
E     
E     - buyer@example.com
E     ? ^^^^^
E     + ana@example.com
E     ? ^^^
=========================== short test summary info ============================
FAILED practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
1 failed, 2 passed in 0.03s
```

`test_default_buyer` received an address that it does not mention. Run it alone, and then after one of the other two:

```bash
python -m pytest -q practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
python -m pytest -q --tb=no practice/m07/order-dependence/example/test_buyer.py::test_other_buyer practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
```

```text
$ python -m pytest -q practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
.                                                                        [100%]
1 passed in 0.02s
```

```text
$ python -m pytest -q --tb=no practice/m07/order-dependence/example/test_buyer.py::test_other_buyer practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
.F                                                                       [100%]
=========================== short test summary info ============================
FAILED practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
1 failed, 1 passed in 0.02s
```

It passes alone and fails after `test_other_buyer`, so that is the test that dirties. It writes in `os.environ`, which belongs to the whole process, and never restores it. The repair goes there, and not in the red test. `monkeypatch`, from M04, undoes the change at the end:

```python
def test_other_buyer(send_alert, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    assert send_alert()[0] == "ana@example.com"
```

## Common errors

Correcting the red test: it is often the victim. Making the default test delete the variable: it works for this one, and the next test receives the same problem. Putting the tests in the order that passes, or giving names such as `test_1` and `test_2`: the dependence stays. Trusting the reverse order alone: it is one order among many, and a dependence can pass in both.

## Safety

State left in the process is a small problem. State left in a shared database or folder can delete the data of other people. If the test that dirties touches something real, stop and isolate it before you try more orders.

## Guided activity

This suite passes in its own order:

```python
# practice/m07/order-dependence/start/test_products.py
from stockroom.orders import decide_order
from stockroom.rules import Product, needs_restock

DEFAULTS = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}


def make_product(**changes):
    """Return a product with the default values, except for the changes."""
    DEFAULTS.update(changes)
    return Product(**DEFAULTS)


def test_empty_product_needs_restock():
    assert needs_restock(make_product(quantity=0)) is True


def test_order_without_stock_waits():
    product = make_product()
    assert decide_order(product, 1, paid=False, backorder_allowed=True) == "backorder"


def test_order_for_all_units_ships():
    product = make_product(quantity=10)
    assert decide_order(product, 10, paid=True, backorder_allowed=False) == "ship"


def test_default_product_does_not_need_restock():
    assert needs_restock(make_product()) is False
```

Run it, and then the checker, which also uses the reverse order:

```bash
python -m pytest -q practice/m07/order-dependence/start
python practice/check.py m07/order-dependence
```

1. Run the red test alone. Does it need help, or did another test dirty something?
2. Which test helps it, and through what?
3. Find two tests that pass in both orders of the file, but where the second fails when you run only those two, one right after the other.
4. Repair the cause, and make each test say what it needs. Finish when the checker accepts the suite.

Compare with the [answer](../answers/README.md#order-dependent-tests).

## Summary

Change the order to see the dependence, run the red test alone to know its kind, and halve the others to find who shares with it. Repair the one that shares, and not the order.

## Navigation

[Guide](../../../README.md) · [Previous: Flaky Tests](../flaky-tests/README.md) · [Next: Slow Suites](../slow-suites/README.md)
