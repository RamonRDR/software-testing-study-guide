# What Coverage Does Not Prove

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Show a defect that survives a suite with full coverage

## Prerequisites

[Line and Branch Coverage](../line-and-branch-coverage/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Coverage records what ran. It does not record whether a test would notice a wrong result. So a suite can run every line and every branch, show 100%, and still let a defect through.

There are four common reasons:

- The test does not check the result, or checks only a part of it.
- The chosen values give the same result with and without the defect.
- A decision fits in one line, such as `"ship" if paid else "hold"`. The tool sees one line that ran, and not the two answers.
- The code lacks a rule. A line that nobody wrote cannot appear as missing.

Low coverage is a reliable warning: that code was not tested. High coverage is not proof of the opposite.

## Examples

This suite tests `days_left`, which divides the stock by the units that leave each day:

```python
# practice/m07/what-coverage-misses/example/test_forecast.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_days_left():
    assert days_left(CABLE, 5) == 2


def test_daily_use_must_be_positive():
    with pytest.raises(ValueError, match="greater than 0"):
        days_left(CABLE, 0)


def test_daily_use_must_be_a_number():
    with pytest.raises(TypeError, match="must be a number"):
        days_left(CABLE, "5")
```

```bash
python -m pytest -q --cov=stockroom.forecast --cov-branch --cov-report= practice/m07/what-coverage-misses/example
python -m coverage report --show-missing
```

## Expected results

```text
$ python -m pytest -q --cov=stockroom.forecast --cov-branch --cov-report= practice/m07/what-coverage-misses/example
...                                                                      [100%]
3 passed in 0.05s
```

```text
$ python -m coverage report --show-missing
Name                    Stmts   Miss Branch BrPart  Cover   Missing
-------------------------------------------------------------------
stockroom/forecast.py       6      0      4      0   100%
-------------------------------------------------------------------
TOTAL                       6      0      4      0   100%
```

Nothing is missing, and the suite still accepts a defect. If `/` became `//`, which drops the fraction, the three tests would pass, because 10 divided by 5 is whole:

```pycon
>>> 10 / 5, 10 // 5
(2.0, 2)
>>> 10 / 4, 10 // 4
(2.5, 2)
```

With a daily use of 4, the test would expect 2.5 and find the defect. The table would be the same as before. The value changed, and coverage does not look at values.

## Common errors

Setting a percentage as the goal: people then write tests that run code and check nothing. Taking 100% as the end of the work: it is the moment to look at the values and at each `assert`. Ignoring coverage because it does not prove much: what it shows as missing is still missing. Copying the result of the code into the `assert`: the test then agrees with the defect too.

## Safety

A high number can give false confidence exactly where a mistake is expensive, such as money or permissions. In a report, say which rules were checked, and do not present the percentage as a guarantee.

## Guided activity

`decide_order` has four answers. This suite tests two of them:

```python
# practice/m07/what-coverage-misses/start/test_orders.py
from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_paid_order_ships():
    assert decide_order(CABLE, 3, paid=True, backorder_allowed=False) == "ship"


def test_order_above_the_stock_waits():
    assert decide_order(CABLE, 11, paid=True, backorder_allowed=True) == "backorder"
```

Before you run it, write down the coverage that you expect. Then measure, and run the checker:

```bash
python -m pytest -q --cov=stockroom.orders --cov-branch --cov-report= practice/m07/what-coverage-misses/start
python -m coverage report --show-missing
python practice/check.py m07/what-coverage-misses
```

Compare the table with the number of defects found. This is the part of `decide_order` that decides:

```python
# from stockroom/orders.py
    if amount <= product.quantity:
        return "ship" if paid else "hold"
    return "backorder" if backorder_allowed else "reject"
```

Explain why the table does not show the missing answers. Then write the tests that find the three defects, and measure again. Compare with the [answer](../answers/README.md#what-coverage-does-not-prove).

## Summary

Coverage shows what was not run. Only a good value and a complete `assert` show that a wrong result would be noticed. The next lesson measures exactly that.

## Navigation

[Guide](../../../README.md) · [Previous: Line and Branch Coverage](../line-and-branch-coverage/README.md) · [Next: Checking a Suite with Planted Defects](../planted-defects/README.md)
