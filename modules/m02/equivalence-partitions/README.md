# Equivalence Partitions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Group inputs that must behave alike and pick one case from each group

## Prerequisites

[From a Rule to Test Cases](../from-rule-to-cases/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

You cannot test every amount. You do not need to: many inputs follow the same path and get the same kind of answer. A set of inputs that must behave alike is called an equivalence partition, or simply a group.

If one input of a group works, the others probably work too. So choose one case from each group, instead of several from the same one. Ten tests in one group cost ten times more and find almost the same defects.

Find the groups in the rule, in three places:

- the valid inputs;
- the invalid inputs, one group for each reason to refuse them;
- the results: two valid inputs that give different kinds of answer belong to different groups.

## Examples

With 10 units in stock, the amounts that someone may pass to `remove` form four groups:

| Group | Some inputs | Expected result | Chosen case |
|---|---|---|---|
| From 1 to the stock | 1, 2, 4, 9, 10 | The units are taken | 4 |
| More than the stock | 11, 25, 5000 | `InsufficientStock` | 25 |
| Less than 1 | 0, -3, -100 | `ValueError` | -3 |
| Not a whole number | 2.5, `"4"`, `None` | `TypeError` | 2.5 |

One test for each group:

```python
# practice/m02/equivalence-partitions/example/test_remove_groups.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_an_amount_in_stock_is_taken():
    assert remove(CABLE, 4).quantity == 6


def test_an_amount_above_the_stock_is_refused():
    with pytest.raises(InsufficientStock, match="CAB-001 has 10 units, cannot remove 25"):
        remove(CABLE, 25)


def test_an_amount_below_one_is_refused():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        remove(CABLE, -3)


def test_an_amount_that_is_not_a_whole_number_is_refused():
    with pytest.raises(TypeError, match="amount must be a whole number"):
        remove(CABLE, 2.5)
```

## Expected results

```text
$ python -m pytest -q practice/m02/equivalence-partitions/example
....                                                                     [100%]
4 passed in 0.02s
```

Now imagine a suite that removes 1, 2, 4 and 9 units. It also has four passing tests, but all in the first group. If someone deleted the comparison with the stock, that suite would still pass. Here, the second test would fail.

## Common errors

Choosing the inputs that come to mind first: they are almost always valid, and from the same group. Putting all the invalid inputs in one group: each reason to refuse is a separate check in the code. Treating the groups as certain: they are your reading of the rule. If two inputs of a group give different kinds of answer, split it.

## Safety

One case for each group is a choice that accepts some risk. Where a mistake costs a lot, test more than one input of the group.

## Guided activity

`days_left` says how many days the stock lasts:

```python
# from stockroom/forecast.py
def days_left(product, daily_use):
    """Return how many days the stock lasts when daily_use units leave each day."""
    if isinstance(daily_use, bool) or not isinstance(daily_use, (int, float)):
        raise TypeError("daily_use must be a number")
    if not daily_use > 0:
        raise ValueError("daily_use must be greater than 0")
    return product.quantity / daily_use
```

The start folder has three tests for it, with 10 units in stock:

```python
# practice/m02/equivalence-partitions/start/test_days_left.py
from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_one_unit_a_day():
    assert days_left(CABLE, 1) == 10


def test_two_units_a_day():
    assert days_left(CABLE, 2) == 5


def test_five_units_a_day():
    assert days_left(CABLE, 5) == 2
```

Write down the groups of `daily_use` and look at the results too. In which group are the three tests? In `practice/m02/equivalence-partitions/start/test_days_left.py`, keep one of them and add one test for each group that is missing. Then run:

```bash
python practice/check.py m02/equivalence-partitions
```

Compare with the [answer](../answers/README.md#equivalence-partitions).

## Summary

Inputs that must behave alike form a group, and one case represents it. Look for groups in the valid inputs, in each reason to refuse and in the kinds of result.

## Navigation

[Guide](../../../README.md) · [Previous: From a Rule to Test Cases](../from-rule-to-cases/README.md) · [Next: Boundary Values](../boundary-values/README.md)
