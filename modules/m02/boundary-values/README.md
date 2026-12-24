# Boundary Values

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Test the values on and beside each boundary of a rule

## Prerequisites

[Equivalence Partitions](../equivalence-partitions/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A boundary is the point where one group ends and the next begins. That is where people write `<` instead of `<=`, or forget to add 1. Such a defect changes the answer for a single value, and a case from the middle of the group never sees it.

For each boundary, test two neighbors: the last value on one side and the first value on the other. With whole numbers, they are one unit apart.

A rule may have boundaries that its main sentence does not mention, such as the smallest amount accepted. Look for words like "at least", "up to", "more than" and "until", and for each comparison in the code.

## Examples

The rule of `remove`: at least one unit, and never more than the stock. With 10 units there are two boundaries, one between 0 and 1 and one between 10 and 11. Now suppose that someone writes `amount >= product.quantity` in the check that refuses, where the correct code has `amount > product.quantity`:

| Amount | Correct code | With the defect |
|---|---|---|
| 0 | `ValueError` | `ValueError` |
| 1 | 9 units left | 9 units left |
| 4 | 6 units left | 6 units left |
| 10 | 0 units left | `InsufficientStock` |
| 11 | `InsufficientStock` | `InsufficientStock` |
| 25 | `InsufficientStock` | `InsufficientStock` |

Only the row of 10 changes. The cases of the last lesson, 4 and 25, represent their groups well and do not see this defect. The four neighbors:

```python
# practice/m02/boundary-values/example/test_remove_boundaries.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_zero_units_are_refused():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        remove(CABLE, 0)


def test_one_unit_is_taken():
    assert remove(CABLE, 1).quantity == 9


def test_the_whole_stock_is_taken():
    assert remove(CABLE, 10).quantity == 0


def test_one_unit_above_the_stock_is_refused():
    with pytest.raises(InsufficientStock, match="CAB-001 has 10 units, cannot remove 11"):
        remove(CABLE, 11)
```

## Expected results

```text
$ python -m pytest -q practice/m02/boundary-values/example
....                                                                     [100%]
4 passed in 0.01s
```

Each test watches one side of one boundary. If a single one fails, you know which comparison to read and in which direction it moved.

## Common errors

Testing only the value on the boundary: the neighbor on the other side finds the opposite mistake. Testing one unit away on both sides and forgetting the boundary itself. Finding the upper boundary and forgetting the lower one. Copying the limit from the code: if the code has the wrong number, the test will have it too.

## Safety

Some boundaries have a cost, such as the size of a file or the space on a disk. Test the rule with a small limit instead of filling the disk.

## Guided activity

`decide_order`, in `stockroom/orders.py`, says what to do with an order. It takes two more conditions, `paid` and `backorder_allowed`, which are the subject of a later lesson. Here they stay fixed in the helper `decide`, and the rule becomes: an order ships when there is enough stock and is rejected when there is not. As in the other rules, the amount is at least one unit.

```python
# practice/m02/boundary-values/start/test_order_amount.py
from stockroom.orders import decide_order
from stockroom.rules import Product

MOUSE = Product("MOU-001", "Mouse", quantity=6, reorder_point=2)


def decide(amount):
    return decide_order(MOUSE, amount, paid=True, backorder_allowed=False)


def test_a_small_order_ships():
    assert decide(3) == "ship"


def test_a_large_order_is_rejected():
    assert decide(20) == "reject"
```

Both tests pass and find none of the four planted defects. Write down the two boundaries, replace the tests in `practice/m02/boundary-values/start/test_order_amount.py` with the four neighbors, and run:

```bash
python practice/check.py m02/boundary-values
```

Look at the list of defects: which of your tests catches each one? Compare with the [answer](../answers/README.md#boundary-values).

## Summary

Defects gather where one group ends and another begins. For each boundary, test the last value on one side and the first on the other.

## Navigation

[Guide](../../../README.md) · [Previous: Equivalence Partitions](../equivalence-partitions/README.md) · [Next: Parametrized Tests](../parametrization/README.md)
