# Refactoring with Tests

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Change the structure of code while its tests stay unchanged and green

## Prerequisites

[The TDD Cycle](../tdd-cycle/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Refactoring is changing how the code is written without changing what it does. A name becomes clearer, a long function becomes two. Whoever calls the code sees no difference.

The tests are what lets you say "no difference". For that, they must stay as they are. If you change the code and the test together, you no longer know which one moved.

Work like this:

1. Run the tests before you start. If they are red, or if they do not cover the part that you will change, solve that first.
2. Make one small change.
3. Run the same tests. Green: keep the change. Red: undo it, and try a smaller step.
4. Repeat.

A new rule is not a refactoring. Put it in another commit, with its own test.

## Examples

`label` writes the text of the shelf and box labels. It works, but its names say little and it does several things:

```python
# from stockroom/labels.py
def label(p, w=20, f=0):
    s = p.name.strip().upper()
    if len(s) > w:
        s = s[:w - 1] + "."
    if f == 1:
        s = s + " x" + str(p.quantity)
    else:
        if p.quantity == 0:
            s = "OUT " + s
        elif p.quantity <= p.reorder_point:
            s = "* " + s
    return p.sku[4:] + " " + s
```

We will move the part that marks low and empty products to a function of its own. The change touches only the shelf labels, so these three tests are the protection we need:

```python
# practice/m08/refactoring-with-tests/example/test_1_before.py
from stockroom.labels import label
from stockroom.rules import Product


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_a_normal_product_has_no_mark():
    assert label(cable(5)) == "001 USB CABLE"


def test_a_low_product_has_a_star():
    assert label(cable(4)) == "001 * USB CABLE"


def test_an_empty_product_is_out():
    assert label(cable(0)) == "001 OUT USB CABLE"
```

First attempt, in a copy. `mark` uses `needs_restock`, which says the same as the old comparison:

```python
# from practice/m08/refactoring-with-tests/example/test_2_wrong_step.py
def mark(product):
    """Return the text that warns about the stock."""
    if needs_restock(product):
        return "* "
    if product.quantity == 0:
        return "OUT "
    return ""


def label(p, w=20, f=0):
    s = p.name.strip().upper()
    if len(s) > w:
        s = s[:w - 1] + "."
    if f == 1:
        s = s + " x" + str(p.quantity)
    else:
        s = mark(p) + s
    return p.sku[4:] + " " + s
```

The names `p`, `w` and `f` did not change. They are poor names, but somebody may call `label(product, f=1)`. A parameter with a default value is part of what the callers see.

## Expected results

Before the change:

```text
$ python -m pytest -q practice/m08/refactoring-with-tests/example/test_1_before.py
...                                                                      [100%]
3 passed in 0.02s
```

After the first attempt, with the same three tests:

```text
$ python -m pytest -q --tb=short practice/m08/refactoring-with-tests/example/test_2_wrong_step.py
..F                                                                      [100%]
=================================== FAILURES ===================================
_________________________ test_an_empty_product_is_out _________________________
practice/m08/refactoring-with-tests/example/test_2_wrong_step.py:38: in test_an_empty_product_is_out
    assert label(cable(0)) == "001 OUT USB CABLE"
E   AssertionError: assert '001 * USB CABLE' == '001 OUT USB CABLE'
E     
E     - 001 OUT USB CABLE
E     ?     ^^^
E     + 001 * USB CABLE
E     ?     ^
=========================== short test summary info ============================
FAILED practice/m08/refactoring-with-tests/example/test_2_wrong_step.py::test_an_empty_product_is_out
1 failed, 2 passed in 0.02s
```

A product with 0 units is also at or below its reorder point. The old code asked about 0 first, and the order of the two questions was part of the behavior. The report says exactly which case changed. Go back and put the questions in the old order:

```python
# from practice/m08/refactoring-with-tests/example/test_3_right_step.py
def mark(product):
    """Return the text that warns about the stock."""
    if product.quantity == 0:
        return "OUT "
    if needs_restock(product):
        return "* "
    return ""
```

```text
$ python -m pytest -q practice/m08/refactoring-with-tests/example/test_3_right_step.py
...                                                                      [100%]
3 passed in 0.01s
```

## Common errors

Changing the expected text so that the red test passes: then it is no longer a refactoring. Making ten changes before running the tests. Correcting an odd case on the way: note it, finish, and decide about it separately. Refactoring with tests that look at the inside of the function, such as which helper was called: they fail with every change of structure, even when the result is right.

## Safety

Commit the green version before you begin. Then you can undo a red step without losing other work.

## Guided activity

This function writes the text of an order for the supplier. It has the same calculation twice, and its names say little:

```python
# practice/m08/refactoring-with-tests/start/test_order_text.py
from stockroom.rules import Product


def order_text(ps):
    t = ""
    for p in ps:
        if p.quantity <= p.reorder_point:
            if p.reorder_point * 2 - p.quantity == 1:
                t = t + p.sku + ": 1 unit\n"
            else:
                t = t + p.sku + ": " + str(p.reorder_point * 2 - p.quantity) + " units\n"
    return t


PRODUCTS = [
    Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=1),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
]


def test_each_low_product_has_a_line():
    assert order_text(PRODUCTS) == "KEY-001: 1 unit\nMOU-001: 7 units\n"


def test_nothing_low_gives_an_empty_text():
    assert order_text(PRODUCTS[:1]) == ""
```

```bash
python -m pytest -q practice/m08/refactoring-with-tests/start
```

1. Refactor it in at least three small steps. Suggestions: use `needs_restock`, give the calculation a name, move the line of one product to a function. Run the tests after each step, and do not change them.
2. Which of these changes are refactorings, and which ones change the behavior? (a) `t` becomes `text`. (b) The lines come in alphabetical order. (c) The loop becomes a `join`. (d) An empty list of products raises `ValueError`.
3. A product with 0 units and a reorder point of 0 gives the line `CAB-001: 0 units`. No test shows it. What do you do about it during the refactoring?

Compare with the [answer](../answers/README.md#refactoring-with-tests).

## Summary

Small step, same tests, green. If a test fails, the behavior changed: undo the step and look at what the old code did.

## Navigation

[Guide](../../../README.md) · [Previous: The TDD Cycle](../tdd-cycle/README.md) · [Next: Testing Legacy Code](../legacy-code/README.md)
