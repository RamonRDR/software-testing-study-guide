# Comparing Numbers and Collections

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose an exact, approximate or unordered comparison that fits the rule

## Prerequisites

[Testing Exceptions](../testing-exceptions/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

`==` is the right comparison for most tests. Two cases need a decision first.

**Numbers with a fraction.** The computer keeps most of them as an approximation, so a correct calculation may differ in the last digits:

```pycon
>>> 0.1 + 0.2 == 0.3
False
>>> 0.1 + 0.2
0.30000000000000004
```

`pytest.approx` compares with a tolerance, the largest difference that you accept. Without other values, it is one millionth of the expected number. Whole numbers, such as a quantity, do not need it.

**Collections.** Ask whether the order is part of the rule. If it is, compare lists. If it is not, compare in a form without order, such as a dictionary, so that the test does not fail for something that nobody promised.

A comparison that is too loose is worse than one that is too strict. The strict one fails, and you look at it. The loose one passes and hides the defect.

## Examples

`days_left` divides the quantity by the daily use. `products()` promises SKU order. In the last test, only the quantity of each product matters:

```python
# practice/m01/comparing-values/example/test_compare.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product
from stockroom.stock import Stock

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def test_days_left_keeps_the_fraction():
    assert days_left(CABLE, 3) == pytest.approx(3.33, abs=0.01)


def test_products_come_in_sku_order():
    stock = Stock([MOUSE, CABLE])
    assert stock.products() == [CABLE, MOUSE]


def test_receive_changes_only_one_product():
    stock = Stock([MOUSE, CABLE])
    stock.receive("CAB-001", 5)
    quantities = {product.sku: product.quantity for product in stock.products()}
    assert quantities == {"MOU-001": 3, "CAB-001": 15}
```

```bash
python -m pytest -q practice/m01/comparing-values/example
```

## Expected results

```text
$ python -m pytest -q practice/m01/comparing-values/example
...                                                                      [100%]
3 passed in 0.02s
```

The tolerance has to fit the rule. With 10 units and 3 per day, the stock lasts 3.33 days, rounded to two places:

```pycon
>>> import pytest
>>> from stockroom.forecast import days_left
>>> from stockroom.rules import Product
>>> cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
>>> days_left(cable, 3)
3.3333333333333335
>>> days_left(cable, 3) == pytest.approx(3.33)
False
>>> days_left(cable, 3) == pytest.approx(3.33, abs=0.01)
True
>>> 3 == pytest.approx(3.33, abs=0.01)
False
>>> 3 == pytest.approx(3.33, abs=1)
True
```

The first `False` is because 3.33 is not close enough for the default tolerance. The number 3 is what a function that throws away the fraction would return. With `abs=0.01` it is refused. With `abs=1` it is accepted, and the defect goes unnoticed.

In the last test, the dictionary was written with the mouse first, and it does not matter: two dictionaries are equal when they have the same keys and values.

## Common errors

Increasing the tolerance until the test passes. Using `set(...)` to avoid thinking about order: a set also drops repeated items, so a list with the same SKU twice would pass. Use `sorted(...)` when only the order does not matter. Comparing a list with the order that you happened to see, when the rule promises none.

## Safety

For money, do not use numbers with a fraction and `approx`. Use whole cents or `Decimal`, and compare exactly: a tolerance would accept a wrong total.

## Guided activity

These tests pass, but both comparisons are too loose:

```python
# practice/m01/comparing-values/start/test_reports.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product
from stockroom.stock import Stock


def test_days_left_keeps_the_fraction():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert days_left(cable, 4) == pytest.approx(2.5, abs=1)


def test_restock_list_is_in_sku_order():
    stock = Stock([
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    ])
    assert set(stock.to_restock()) == {"KEY-001", "MOU-001"}
```

`days_left` must keep the fraction, and `to_restock` promises the SKUs in order. For each test, write a wrong result that it would accept. Then fix both in `practice/m01/comparing-values/start` and run the checker:

```bash
python practice/check.py m01/comparing-values
```

Does the first test need `pytest.approx`? Compare with the [answer](../answers/README.md#comparing-numbers-and-collections).

## Summary

Exact by default, approximate for fractions with the smallest tolerance that makes sense, without order only when the rule promises none.

## Navigation

[Guide](../../../README.md) · [Previous: Testing Exceptions](../testing-exceptions/README.md) · [Next: Markers, skip and xfail](../markers-skip-xfail/README.md)
