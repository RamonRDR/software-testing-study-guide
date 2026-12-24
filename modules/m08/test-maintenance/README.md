# Maintaining and Removing Tests

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Decide when to update, merge or delete a test and explain the decision

## Prerequisites

[The Suite in CI](../suite-in-ci/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Tests are code, and each one costs something: time to run, time to read, and work whenever the program changes. A suite needs care, and sometimes the best care is to remove a test.

When a test bothers you, first find out why it exists. Then choose:

- **Update** it when the rule changed on purpose. The test is right to fail, because it records the old rule. Confirm the new rule, change the expectation and keep the test.
- **Merge** it when another test checks the same rule with the same kind of input. Keep the clearer one, or join the cases if each one adds something.
- **Delete** it when the rule no longer exists, or when the test cannot find any defect that another does not find.
- **Neither** when you do not know why it fails. An unexplained failure is information. Investigate first.

Before and after you merge or delete, plant defects. If the same ones are caught, you have evidence that no protection was lost. It is evidence only for the defects that you planted, so read the rule as well.

Write the reason in the commit message. "Remove tests" says nothing. "Remove the test of six units: the one of five checks the same rule" can be reviewed.

## Examples

Three tests of `receive`, written on different days:

```python
# practice/m08/test-maintenance/example/test_before.py
from stockroom.rules import Product, receive


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_receive():
    assert receive(cable(10), 5).quantity == 15


def test_receive_other_amount():
    assert receive(cable(10), 6).quantity == 16


def test_receive_returns_a_product():
    assert isinstance(receive(cable(10), 5), Product)
```

| Test | Which defect does only this one find? | Decision |
|---|---|---|
| `test_receive` | None that the second does not find | Keep one of the two, with a better name |
| `test_receive_other_amount` | None. 5 and 6 units are the same kind of input | Merge with the first |
| `test_receive_returns_a_product` | None. Without a product, `.quantity` in the first test would fail | Delete |

One test remains, with the name of the rule:

```python
# from practice/m08/test-maintenance/example/test_after.py
def test_received_units_are_added():
    assert receive(cable(10), 5).quantity == 15
```

## Expected results

```text
$ python -m pytest -q practice/m08/test-maintenance/example/test_before.py
...                                                                      [100%]
3 passed in 0.01s
```

```text
$ python -m pytest -q practice/m08/test-maintenance/example/test_after.py
.                                                                        [100%]
1 passed in 0.01s
```

The number of tests went down from 3 to 1. The protection did not. With the planted defect `receive-ignores-amount`, in which `receive` always adds one unit, the first two tests of the old file fail together, the third one passes, and the test of the new file fails too.

Two tests that look alike are not always repeated. For `needs_restock`, 3 and 4 units with a reorder point of 4 are different cases, because only one of them is at the limit.

## Common errors

Deleting a test because it fails. Updating the expected value to the obtained one without asking whether the rule really changed: this turns a defect into a rule. Keeping everything "just in case", until nobody reads the suite. Deleting many tests in one commit, together with a change in the program.

## Safety

Remove tests in a commit of their own. If a doubt appears later, the history shows what the test checked and why it left, and one command brings it back.

## Guided activity

In the past, Stockroom kept the last units on the shelf: an order for the whole stock was refused. The rule changed on purpose, and `decide_order` says today:

```python
# from stockroom/orders.py
def decide_order(product, amount, *, paid, backorder_allowed):
    """Return "ship", "hold", "backorder" or "reject".

    With enough stock, a paid order ships and an unpaid one is held.
    Without enough stock, the order waits as a backorder when that is allowed
    and is rejected when it is not. Payment does not matter in that case.
    """
    _require_whole_number("amount", amount, minimum=1)
    if amount <= product.quantity:
        return "ship" if paid else "hold"
    return "backorder" if backorder_allowed else "reject"
```

Nobody took care of the suite:

```python
# practice/m08/test-maintenance/start/test_decisions.py
from stockroom.orders import decide_order
from stockroom.rules import Product


def decide(amount, paid=True, backorder_allowed=False):
    """Decide an order for a cable with 10 units in stock."""
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    return decide_order(cable, amount, paid=paid, backorder_allowed=backorder_allowed)


def test_paid_order():
    assert decide(3) == "ship"


def test_paid_order_with_four_units():
    assert decide(4) == "ship"


def test_the_last_unit_stays_on_the_shelf():
    assert decide(10) == "reject"


def test_the_decision_is_text():
    assert isinstance(decide(3), str)


def test_an_unpaid_order_is_held():
    assert decide(3, paid=False) == "hold"


def test_an_order_above_the_stock_can_wait():
    assert decide(11, backorder_allowed=True) == "backorder"


def test_an_order_above_the_stock_is_rejected():
    assert decide(11) == "reject"
```

```bash
python practice/check.py m08/test-maintenance
```

1. The checker stops, because one test fails on the correct code. Update it, merge it or delete it? What would be lost with each choice?
2. Decide what to do with the other tests: keep, update, merge or delete. Write one sentence of reason for each one that you change.
3. Run the checker until all the defects are caught. Then delete the test that you corrected in step 1 and run it again. What does the checker say? Put the test back.

Compare with the [answer](../answers/README.md#maintaining-and-removing-tests).

## Summary

Update when the rule changed, merge when two tests say the same, delete when no defect would escape. Show the evidence and write down the reason.

## Navigation

[Guide](../../../README.md) · [Previous: The Suite in CI](../suite-in-ci/README.md)
