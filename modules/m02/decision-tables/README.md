# Decision Tables

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Cover the combinations of conditions that change a result

## Prerequisites

[Parametrized Tests](../parametrization/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Some results depend on several conditions together. Testing each condition alone is not enough, because the defect may be in a combination.

A decision table lists the combinations. The first columns are the conditions, the last one is the result, and each row is a case. With three yes or no conditions there are 2 × 2 × 2 = 8 rows.

Often a condition does not matter in some rows. A dash marks it, and rows with the same result can be joined. The table gets shorter and easier to discuss with whoever decides the rule. But a dash is also a promise: "this condition changes nothing here". If breaking that promise would be expensive, test the row with both values.

## Examples

The whole rule of `decide_order`. A backorder is an order that waits until more stock arrives:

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

As a table:

| Enough stock | Paid | Backorder allowed | Decision |
|---|---|---|---|
| yes | yes | - | `"ship"` |
| yes | no | - | `"hold"` |
| no | - | yes | `"backorder"` |
| no | - | no | `"reject"` |

Eight combinations became four rows. In the test, each dash needs a value, and here it is always `True`:

```python
# practice/m02/decision-tables/example/test_four_rules.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "decision"), [
    pytest.param(10, True, True, "ship", id="enough, paid"),
    pytest.param(10, False, True, "hold", id="enough, unpaid"),
    pytest.param(11, True, True, "backorder", id="short, backorder allowed"),
    pytest.param(11, True, False, "reject", id="short, no backorder"),
])
def test_decision(amount, paid, backorder_allowed, decision):
    assert decide_order(CABLE, amount, paid=paid,
                        backorder_allowed=backorder_allowed) == decision
```

The amounts 10 and 11 are the two neighbors of the stock boundary, so each row also tests the boundary.

## Expected results

```text
$ python -m pytest -q practice/m02/decision-tables/example
....                                                                     [100%]
4 passed in 0.02s
```

Every decision appears once. Now read the third row again. It says that payment does not matter without stock, but the test only tried a paid order. If someone wrote that a backorder also needs payment, these four tests would still pass.

## Common errors

Changing one condition at a time from a single order: results that need two changes never appear. Joining rows because the code does it that way: join them because the rule says so. Leaving out a combination that "cannot happen" without writing down why. Making a table with ten conditions: with that many rows, split the rule first.

## Safety

With more conditions, the number of rows doubles each time. If you cannot test them all, write down which ones you left out, so that nobody reads the table as complete.

## Guided activity

This suite starts from one order and changes one condition at a time:

```python
# practice/m02/decision-tables/start/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "decision"), [
    # Start from one order and change one condition at a time.
    pytest.param(10, True, True, "ship", id="starting order"),
    pytest.param(10, False, True, "hold", id="not paid"),
    pytest.param(10, True, False, "ship", id="no backorder"),
    pytest.param(11, True, True, "backorder", id="not enough stock"),
])
def test_decision(amount, paid, backorder_allowed, decision):
    assert decide_order(CABLE, amount, paid=paid,
                        backorder_allowed=backorder_allowed) == decision
```

Which decision does it never see? In `practice/m02/decision-tables/start/test_orders.py`, replace the cases with the eight combinations, without joining rows. Take each expected decision from the table above, not from the code. Then run:

```bash
python practice/check.py m02/decision-tables
```

Which of your rows catches the defect that asks for payment on a backorder? Compare with the [answer](../answers/README.md#decision-tables).

## Summary

When conditions act together, write the table before the tests. Join rows only where the rule says that a condition does not matter, and test that claim where a mistake would be expensive.

## Navigation

[Guide](../../../README.md) · [Previous: Parametrized Tests](../parametrization/README.md) · [Next: Invalid Input and Negative Cases](../negative-cases/README.md)
