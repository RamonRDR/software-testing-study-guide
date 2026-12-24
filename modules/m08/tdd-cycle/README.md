# The TDD Cycle

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Build a rule in small red, green and refactor steps

## Prerequisites

[Judging the Health of a Suite](../../../modules/m07/suite-health/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Test-driven development, or TDD, means writing the test before the code that it checks. The work advances in short cycles of three steps:

1. **Red.** Write one small test for something that the code does not do yet. Run it and see it fail for the reason you expect.
2. **Green.** Write the simplest code that makes all the tests pass.
3. **Refactor.** Improve the code without changing what it does. The tests stay green.

Then choose the next case and begin again. A list of cases, written before the first test, helps you to choose. Begin with the easiest one.

The red step is useful even when you already know the answer. It shows that the test can find the missing rule. If a new test passes at once, stop: either the rule already exists, or the test does not check what you think.

## Examples

The rule: the supplier gives a discount of 5 percent from 10 units, and of 10 percent from 50 units. A smaller order has no discount.

**First cycle.** The easiest case comes first, and the function does not exist yet:

```python
# practice/m08/tdd-cycle/example/test_1_red.py
def test_nine_units_have_no_discount():
    assert discount(9) == 0
```

`return 0` is enough to make this test pass. It looks silly, but no test asks for more.

**Second cycle.** The next case asks for more. This is the file in the red step:

```python
# practice/m08/tdd-cycle/example/test_3_red.py
def discount(units):
    return 0


def test_nine_units_have_no_discount():
    assert discount(9) == 0


def test_ten_units_have_5_percent():
    assert discount(10) == 5
```

And this is the function that makes it green:

```python
# from practice/m08/tdd-cycle/example/test_4_green.py
def discount(units):
    if units >= 10:
        return 5
    return 0
```

**Third cycle.** The test of 50 units fails in the same way, and a second `if` makes it pass:

```python
# from practice/m08/tdd-cycle/example/test_6_green.py
def discount(units):
    if units >= 50:
        return 10
    if units >= 10:
        return 5
    return 0
```

Now there are two equal decisions, and a new discount would need a third. In the refactor step, the numbers move to a list:

```python
# from practice/m08/tdd-cycle/example/test_7_refactor.py
# The first units of each discount and its percent, from the largest down.
DISCOUNTS = [(50, 10), (10, 5)]


def discount(units):
    """Return the percent that the supplier takes off an order."""
    for minimum, percent in DISCOUNTS:
        if units >= minimum:
            return percent
    return 0
```

## Expected results

In the first cycle, the red step fails because of the missing function:

```text
$ python -m pytest -q --tb=short practice/m08/tdd-cycle/example/test_1_red.py
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________ test_nine_units_have_no_discount _______________________
practice/m08/tdd-cycle/example/test_1_red.py:3: in test_nine_units_have_no_discount
    assert discount(9) == 0
           ^^^^^^^^
E   NameError: name 'discount' is not defined
=========================== short test summary info ============================
FAILED practice/m08/tdd-cycle/example/test_1_red.py::test_nine_units_have_no_discount
1 failed in 0.02s
```

In the second, the failure is about the rule. The test of 9 units still passes, and the new one obtains 0 where the rule asks for 5:

```text
$ python -m pytest -q --tb=short practice/m08/tdd-cycle/example/test_3_red.py
.F                                                                       [100%]
=================================== FAILURES ===================================
________________________ test_ten_units_have_5_percent _________________________
practice/m08/tdd-cycle/example/test_3_red.py:11: in test_ten_units_have_5_percent
    assert discount(10) == 5
E   assert 0 == 5
E    +  where 0 = discount(10)
=========================== short test summary info ============================
FAILED practice/m08/tdd-cycle/example/test_3_red.py::test_ten_units_have_5_percent
1 failed, 1 passed in 0.02s
```

At the end of the third cycle, before and after the refactor step:

```text
$ python -m pytest -q practice/m08/tdd-cycle/example/test_6_green.py
...                                                                      [100%]
3 passed in 0.01s
```

```text
$ python -m pytest -q practice/m08/tdd-cycle/example/test_7_refactor.py
...                                                                      [100%]
3 passed in 0.01s
```

The same three tests passed on both versions. If you had written `>` instead of `>=` in the list, the tests of 10 and 50 units would fail.

## Common errors

Writing all the tests first: you lose the small step, and many failures arrive together. Skipping the red step because "it will obviously fail". Writing in the green step code for cases that have no test yet. Forgetting the third step, so that the code grows one `if` at a time.

## Safety

A red step may call code that deletes files or sends messages, and it may be wrong. Use `tmp_path` and doubles from the first cycle, and not only at the end.

## Guided activity

Build `boxes_to_order` for a supplier who only sells whole boxes. A product above its reorder point needs no order, and `needs_restock`, from `stockroom.rules`, already answers that question. The first cycle is ready:

```python
# practice/m08/tdd-cycle/start/test_boxes.py
from stockroom.rules import Product


def boxes_to_order(product, target, box):
    """Return the whole boxes that bring the product to at least target units."""
    return 0


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_above_the_reorder_point_needs_no_order():
    assert boxes_to_order(cable(5), target=20, box=10) == 0
```

Do one cycle for each line of this list, in this order:

1. With 0 units, a target of 20 and boxes of 10, order 2 boxes.
2. The units in stock count: with 4 units, a target of 20 and boxes of 4, order 4 boxes.
3. A part of a box needs a whole box: with 4 units, a target of 20 and boxes of 10, order 2 boxes.

Write one test, run it, and note the value that you obtained in the red step. Then change the function:

```bash
python -m pytest -q --tb=short practice/m08/tdd-cycle/start
```

After the last cycle, refactor. Stockroom has its own version of this rule. Delete your function, put this line at the top and check your tests against the planted defects:

```python
from stockroom.purchasing import boxes_to_order
```

```bash
python practice/check.py m08/tdd-cycle
```

Compare with the [answer](../answers/README.md#the-tdd-cycle).

## Summary

Red, green, refactor: one small case at a time. The red step proves that the test can fail, and the green tests let you improve the code without fear.

## Navigation

[Guide](../../../README.md) · [Next: Refactoring with Tests](../refactoring-with-tests/README.md)
