# assert and Its Failure Report

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write plain assertions and read the values that pytest shows when they fail

## Prerequisites

[The Daily Test Loop](../../../modules/m00/daily-test-loop/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

An assertion is a statement that must be true. In pytest you write it with plain `assert`, followed by any Python expression.

pytest prepares the `assert` lines of your test files so that, when one fails, the report shows the values inside the expression. This is called introspection. It can only show what is in that line. If you compare first and keep `True` or `False` in a variable, the values are already lost when `assert` runs.

So write the comparison in the `assert` itself: the result on the left, the expected value on the right.

Be careful with an `assert` that compares nothing. `assert product` asks only whether the object counts as true, and any `Product` does, whatever its quantity is.

## Examples

Three tests for the same rule. The correct number is 7, and all three expect 8 on purpose:

```python
# practice/m01/assert-and-introspection/example/test_three_reports.py
from stockroom.rules import Product, remove

# The three expectations are wrong on purpose: the lesson compares the reports.


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_result_kept_in_a_variable():
    is_right = remove(make_cable(), 3).quantity == 8
    assert is_right


def test_comparison_in_the_assert():
    left = remove(make_cable(), 3)
    assert left.quantity == 8


def test_whole_product():
    left = remove(make_cable(), 3)
    assert left == Product("CAB-001", "USB cable", quantity=8, reorder_point=4)
```

```bash
python -m pytest -q practice/m01/assert-and-introspection/example
```

## Expected results

```text
$ python -m pytest -q practice/m01/assert-and-introspection/example
FFF                                                                      [100%]
=================================== FAILURES ===================================
________________________ test_result_kept_in_a_variable ________________________

    def test_result_kept_in_a_variable():
        is_right = remove(make_cable(), 3).quantity == 8
>       assert is_right
E       assert False

practice/m01/assert-and-introspection/example/test_three_reports.py:13: AssertionError
________________________ test_comparison_in_the_assert _________________________

    def test_comparison_in_the_assert():
        left = remove(make_cable(), 3)
>       assert left.quantity == 8
E       AssertionError: assert 7 == 8
E        +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity

practice/m01/assert-and-introspection/example/test_three_reports.py:18: AssertionError
______________________________ test_whole_product ______________________________

    def test_whole_product():
        left = remove(make_cable(), 3)
>       assert left == Product("CAB-001", "USB cable", quantity=8, reorder_point=4)
E       AssertionError: assert Product(sku='...order_point=4) == Product(sku='...order_point=4)
E         
E         Omitting 3 identical items, use -vv to show
E         Differing attributes:
E         ['quantity']
E         
E         Drill down into differing attribute quantity:
E           quantity: 7 != 8

practice/m01/assert-and-introspection/example/test_three_reports.py:23: AssertionError
=========================== short test summary info ============================
FAILED practice/m01/assert-and-introspection/example/test_three_reports.py::test_result_kept_in_a_variable
FAILED practice/m01/assert-and-introspection/example/test_three_reports.py::test_comparison_in_the_assert
FAILED practice/m01/assert-and-introspection/example/test_three_reports.py::test_whole_product
3 failed in 0.03s
```

Compare the lines that start with `E`:

- The first test says only `assert False`. Something is wrong, but you do not know what the quantity was.
- The second shows both sides, `7 == 8`, and the product that the 7 came from.
- The third compares the whole product. pytest leaves out the 3 fields that are equal and names the one that differs: `quantity: 7 != 8`.

Compare one field when the rule is about that field. Compare the whole object when the rule is about all of it.

## Common errors

Keeping the comparison in a variable, or in a helper that returns `True` or `False`: the report loses the values. Forgetting the comparison, as in `assert left`. Writing `assert (left.quantity == 7, "message")` with parentheses: that is a pair of values, which always counts as true, and pytest warns "assertion is always true". A message goes without parentheses, `assert left.quantity == 7, "message"`, and is rarely needed, because pytest already shows the values.

## Safety

The report prints the values that it compares, and in a shared project other people can read it. Use fictional data in tests, never passwords or data of real people.

## Guided activity

This test has an `assert` and even a message, and it passes:

```python
# practice/m01/assert-and-introspection/start/test_remove.py
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    left = remove(cable, 3)
    assert left, "removing 3 units must leave 7"
```

Run the checker:

```bash
python practice/check.py m01/assert-and-introspection
```

```text
$ python practice/check.py m01/assert-and-introspection
Tests that pass on the correct code: 1
MISSED  remove-adds-units: remove adds units instead of taking them
MISSED  remove-ignores-amount: remove always takes one unit
Planted defects caught: 0 of 2
```

The message does not check anything. Say why this test passes with both defects, and change the `assert` in `practice/m01/assert-and-introspection/start/test_remove.py` until both are caught. Then think: what else would you find by comparing the whole product, and what would it cost? Compare with the [answer](../answers/README.md#assert-and-its-failure-report).

## Summary

Put the comparison in the `assert` line, and pytest shows both sides when it fails. An `assert` without a comparison may be true for the wrong reason.

## Navigation

[Guide](../../../README.md) · [Next: Arrange, Act, Assert](../arrange-act-assert/README.md)
