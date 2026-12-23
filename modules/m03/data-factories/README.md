# Data Factories

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Build test data that shows only the values that matter to the test

## Prerequisites

[Temporary Files with tmp_path](../tmp-path/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A fixture is good when several tests need the same data. When each test needs a small variation, a fixed value gets in the way: the test has to adjust it, and the number that explains the result disappears.

A data factory is an ordinary function that creates valid test data. It has a default for every field, and the test passes only the fields that matter to its rule. Whoever reads the test sees those values and ignores the rest.

The rule that keeps this honest: if the result depends on a value, write that value in the test, even when it is equal to the default.

## Examples

Without a factory, the test has to fill in fields that do not matter to it:

```python
def test_one_unit_above_the_reorder_point_does_not_need_restock():
    cable = Product("CAB-001", "USB cable", quantity=5, reorder_point=4)
    assert needs_restock(cable) is False
```

With `make_product`, only the numbers that decide the result remain. `**changes` collects the named arguments in a dictionary, and they replace the defaults:

```python
# practice/m03/data-factories/example/test_factory.py
from stockroom.rules import Product, needs_restock, receive


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


def test_receive_adds_units():
    assert receive(make_product(quantity=2), 5).quantity == 7


def test_one_unit_above_the_reorder_point_does_not_need_restock():
    assert needs_restock(make_product(quantity=5, reorder_point=4)) is False
```

```bash
python -m pytest -q practice/m03/data-factories/example
```

## Expected results

```text
$ python -m pytest -q practice/m03/data-factories/example
..                                                                       [100%]
2 passed in 0.01s
```

In the second test, 5 and 4 are visible and side by side, so you can check the answer without opening the factory. In the first, the reorder point does not appear, because it does not change the result.

## Common errors

Depending on a default without showing it: someone changes 10 to 20 in the factory, and distant tests fail or stop checking the boundary. Choosing defaults that are not valid: every test would then have to correct them. Using random values: a failure may not happen again. Putting rules inside the factory, such as calculating the expected quantity: it would then need its own tests. A wrong field name does not go unnoticed: `Product` raises `TypeError`.

## Safety

Factories make it easy to invent data, so there is no reason to copy real records. Use names and codes that are clearly fictional.

## Guided activity

This factory accepts no changes, so the tests use the only product that exists:

```python
# practice/m03/data-factories/start/test_products.py
from stockroom.forecast import days_left
from stockroom.rules import Product, needs_restock, remove


def make_product():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_product_at_its_reorder_point_needs_restock():
    assert needs_restock(remove(make_product(), 7)) is True


def test_days_left_can_end_in_half_a_day():
    assert days_left(make_product(), 2) == 5
```

Both names promise a case that the test does not check. Run the checker, and then calculate by hand which quantity each test really uses:

```bash
python practice/check.py m03/data-factories
```

Let `make_product` accept changes, as in the example. In each test, pass the values that make its name true, and correct the expected result if necessary. `days_left` divides the quantity by the daily use. Compare with the [answer](../answers/README.md#data-factories).

## Summary

A factory fills in what does not matter, so that the test shows what does. If a value decides the result, it must be in the test.

## Navigation

[Guide](../../../README.md) · [Previous: Temporary Files with tmp_path](../tmp-path/README.md) · [Next: Parametrized Fixtures](../parametrized-fixtures/README.md)
