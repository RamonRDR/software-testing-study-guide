# The Daily Test Loop

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use a short loop of running, reading and fixing while changing code

## Prerequisites

[Test Files and Project Layout](../test-layout/README.md), with the environment active, the terminal in the `stockroom` folder and no changes of yours in `stockroom/rules.py`.

## Concepts

Tests help most when they run often. The daily loop is short:

1. Make one small change.
2. Run the tests closest to it.
3. Read the first failure and decide which side is wrong.
4. Fix it and run the failed tests again.
5. When they pass, run the whole suite and only then commit.

The size of the step matters more than the speed. If ten lines changed and a test failed, the cause is in ten lines. If two hundred changed, you have to search.

Three options keep the loop fast: `-x` stops at the first failure, `--lf` runs only the tests that failed last time, and `--tb=short` shortens each failure.

## Examples

In this file one expectation is wrong on purpose, so that you can see the loop:

```python
# practice/m00/daily-test-loop/example/test_loop.py
from stockroom.rules import Product, needs_restock, receive, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def test_remove_takes_units():
    # Wrong on purpose: the lesson uses this failure.
    assert remove(make_cable(), 3).quantity == 8


def test_full_stock_does_not_need_restock():
    assert needs_restock(make_cable()) is False
```

Run the file, then only what failed, and finish with the whole suite:

```bash
python -m pytest -q --tb=short practice/m00/daily-test-loop/example
python -m pytest -q --tb=short --lf practice/m00/daily-test-loop/example
python -m pytest -q
```

## Expected results

The first command runs three tests and one fails:

```text
$ python -m pytest -q --tb=short practice/m00/daily-test-loop/example
.F.                                                                      [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m00/daily-test-loop/example/test_loop.py:15: in test_remove_takes_units
    assert remove(make_cable(), 3).quantity == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)
E    +      where Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4) = make_cable()
=========================== short test summary info ============================
FAILED practice/m00/daily-test-loop/example/test_loop.py::test_remove_takes_units
1 failed, 2 passed in 0.02s
```

The second repeats the same failure and ends with "1 failed": the two tests that passed were left out. The third runs the suite of the project, which does not include this folder, and all its tests pass.

## Common errors

Finishing with `--lf`: the fix may have broken another test, so the last run is always the whole suite. Fixing several failures at once: start with the first, because the others often have the same cause. Making a large change and running the tests only at the end of the day.

## Safety

`--lf` keeps its notes in the `.pytest_cache` folder, which Git ignores and which you can delete. Commit before an experiment: going back is then one command.

## Guided activity

Go through the loop with a real change. In `stockroom/rules.py`, inside `remove`, change `if amount > product.quantity:` to `if amount >= product.quantity:`. Before running, write down which test you think will fail. Then run:

```bash
python -m pytest -q -x --tb=short tests/test_rules.py
```

Read the failure and say in one sentence which rule was broken. Then undo the change, save the file and run:

```bash
python -m pytest -q --lf
python -m pytest -q
git diff stockroom/rules.py
```

At the end, `git diff stockroom/rules.py` must show nothing. Compare with the [answer](../answers/README.md#the-daily-test-loop).

## Summary

Small change, nearest tests, first failure, fix, whole suite, commit. The next module goes deeper into how to write and read each test.

## Navigation

[Guide](../../../README.md) · [Previous: Test Files and Project Layout](../test-layout/README.md)
