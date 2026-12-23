# Parametrized Tests

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Run one test over several cases with readable IDs

## Prerequisites

[Boundary Values](../boundary-values/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

The last lessons gave you lists of cases. When the cases differ only in their values, copying the test for each one is slow and easy to get wrong. A loop inside one test is shorter, but it stops at the first failure and says nothing about the other cases.

A parametrized test is one function that pytest runs once for each case. Each run is a separate test: it passes or fails alone and has its own ID, a name in square brackets after the name of the function.

The marker `@pytest.mark.parametrize` receives the names of the parameters and the list of cases. `pytest.param` holds the values of one case and, in `id`, its name.

## Examples

The same three cases, first in a loop:

```python
# practice/m02/parametrization/example/test_loop.py
from stockroom.rules import Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_remove_leaves_the_rest():
    # Two expectations are wrong on purpose: 3 leaves 7, and 10 leaves 0.
    for amount, left in [(1, 9), (3, 8), (10, 1)]:
        assert remove(CABLE, amount).quantity == left
```

And now parametrized:

```python
# practice/m02/parametrization/example/test_cases.py
import pytest

from stockroom.rules import Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


# The same two expectations are wrong on purpose.
@pytest.mark.parametrize(("amount", "left"), [
    pytest.param(1, 9, id="one unit"),
    pytest.param(3, 8, id="part of the stock"),
    pytest.param(10, 1, id="whole stock"),
])
def test_remove_leaves_the_rest(amount, left):
    assert remove(CABLE, amount).quantity == left
```

The two names in the marker, `amount` and `left`, are also the parameters of the function. Run each file. The option `--tb=no` hides the details of the failures, to compare only the summaries.

## Expected results

```text
$ python -m pytest -q --tb=no practice/m02/parametrization/example/test_loop.py
F                                                                        [100%]
=========================== short test summary info ============================
FAILED practice/m02/parametrization/example/test_loop.py::test_remove_leaves_the_rest
1 failed in 0.01s
```

```text
$ python -m pytest -q --tb=no practice/m02/parametrization/example/test_cases.py
.FF                                                                      [100%]
=========================== short test summary info ============================
FAILED practice/m02/parametrization/example/test_cases.py::test_remove_leaves_the_rest[part of the stock]
FAILED practice/m02/parametrization/example/test_cases.py::test_remove_leaves_the_rest[whole stock]
2 failed, 1 passed in 0.01s
```

The code is correct in both, and two expectations are wrong. The loop reports one failure: it stopped at 3 and never tried 10. The parametrized test shows both, says which cases they are and that the first one passed.

Without `id`, pytest builds the ID from simple values, and `[part of the stock]` would be `[3-8]`. A good ID says why the case exists, just like the name of a test.

## Common errors

Putting different rules in one parametrized test, with an `if` that chooses the check: write two tests. IDs such as `case1`: when it fails, you have to go back to the list. Adding cases because it is now cheap: each one still needs a reason, such as a group or a boundary. Passing an empty list of cases: pytest skips the test instead of failing.

## Safety

IDs appear in reports, and reports are shared. Do not put real names or other personal data in them.

## Guided activity

Someone wrote three tests for `days_left` by copying and pasting:

```python
# practice/m02/parametrization/start/test_days_left.py
from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_whole_days():
    assert days_left(CABLE, 5) == 2


def test_fraction_of_a_day():
    assert days_left(CABLE, 4) == 2.5


def test_fraction_of_a_day():
    assert days_left(CABLE, 0.5) == 20
```

Count the functions, then look at the result:

```text
$ python -m pytest -q practice/m02/parametrization/start
..                                                                       [100%]
2 passed in 0.01s
```

Which test is missing, and why did nobody notice? In `practice/m02/parametrization/start/test_days_left.py`, turn the three into one parametrized test, with an ID that explains each case. Confirm that pytest finds the three cases, and then run the checker:

```bash
python -m pytest --collect-only -q practice/m02/parametrization/start
python practice/check.py m02/parametrization
```

Compare with the [answer](../answers/README.md#parametrized-tests).

## Summary

One function, a list of cases, one ID for each. Parametrize cases that share the same check, and let the ID say why the case is there.

## Navigation

[Guide](../../../README.md) · [Previous: Boundary Values](../boundary-values/README.md) · [Next: Decision Tables](../decision-tables/README.md)
