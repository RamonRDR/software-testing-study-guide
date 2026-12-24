# Markers, skip and xfail

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Register markers and use skip and xfail without hiding real failures

## Prerequisites

[Comparing Numbers and Collections](../comparing-values/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A marker is a label on a test, written on the line above it as `@pytest.mark.name`.

A marker of your own groups tests. Stockroom registers one, `slow`, in the `markers` list of `pyproject.toml`. With `-m slow` you run only those tests, and with `-m "not slow"` you leave them out. To create another, add a line to that list. Because of `--strict-markers`, a name that is not on the list stops the run.

Two markers of pytest change what happens to the test:

- `skip` does not run it. Use it when the test cannot run here, for example because the feature does not exist yet. `skipif` does the same only when a condition is true, such as another operating system.
- `xfail` runs it and expects it to fail. Use it for a known problem that nobody has fixed yet. Stockroom sets `xfail_strict = true`: if the test starts to pass, the run fails, so that you remember to remove the marker.

Both need a `reason`. Neither is a way to make a failure go away: a failure that you have not understood is information, and a marker would hide it.

## Examples

The first file has one test with each marker. Stockroom keeps the spaces around a name, and the last test records that this should change:

```python
# practice/m01/markers-skip-xfail/example/test_marked.py
import pytest

from stockroom.rules import Product, receive


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.slow
def test_many_small_deliveries():
    cable = make_cable()
    for _ in range(10_000):
        cable = receive(cable, 1)
    assert cable.quantity == 10_010


@pytest.mark.skip(reason="the supplier list does not exist yet")
def test_supplier_of_a_product():
    assert make_cable().supplier == "Example Cables"


@pytest.mark.xfail(raises=AssertionError, reason="spaces around a name are not removed yet")
def test_name_loses_the_spaces_around_it():
    cable = Product("CAB-001", " USB cable ", quantity=10, reorder_point=4)
    assert cable.name == "USB cable"
```

With `raises=AssertionError`, only a failed `assert` is expected. Any other error, such as a typing mistake in the test, is still a failure.

In the second file, the marker was forgotten after the problem was fixed:

```python
# practice/m01/markers-skip-xfail/example/test_fixed.py
import pytest

from stockroom.rules import Product, remove


@pytest.mark.xfail(reason="remove refuses to empty the stock")
def test_remove_can_empty_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0
```

There is also `test_typo.py`, with a test marked as `slwo` instead of `slow`:

```bash
python -m pytest -q practice/m01/markers-skip-xfail/example/test_marked.py
python -m pytest -q -m "not slow" practice/m01/markers-skip-xfail/example/test_marked.py
python -m pytest -q practice/m01/markers-skip-xfail/example/test_fixed.py
python -m pytest -q practice/m01/markers-skip-xfail/example/test_typo.py
```

## Expected results

One test passed, one was skipped (`s`) and one failed as expected (`x`). The run is successful:

```text
$ python -m pytest -q practice/m01/markers-skip-xfail/example/test_marked.py
.sx                                                                      [100%]
1 passed, 1 skipped, 1 xfailed in 0.05s
```

Without the slow tests, one is left out:

```text
$ python -m pytest -q -m "not slow" practice/m01/markers-skip-xfail/example/test_marked.py
sx                                                                       [100%]
1 skipped, 1 deselected, 1 xfailed in 0.03s
```

The forgotten `xfail` is now a failure. XPASS means "passed, but was expected to fail":

```text
$ python -m pytest -q practice/m01/markers-skip-xfail/example/test_fixed.py
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________ test_remove_can_empty_the_stock ________________________
[XPASS(strict)] remove refuses to empty the stock
=========================== short test summary info ============================
FAILED practice/m01/markers-skip-xfail/example/test_fixed.py::test_remove_can_empty_the_stock
1 failed in 0.01s
```

The typing mistake is found before any test runs. Without `--strict-markers` there would be only a warning, and `-m "not slow"` would still run that test:

```text
$ python -m pytest -q practice/m01/markers-skip-xfail/example/test_typo.py
==================================== ERRORS ====================================
____ ERROR collecting practice/m01/markers-skip-xfail/example/test_typo.py _____
'slwo' not found in `markers` configuration option
=========================== short test summary info ============================
ERROR practice/m01/markers-skip-xfail/example/test_typo.py - Failed: 'slwo' n...
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.08s
```

## Common errors

Using `skip` because a test fails and there is no time today. Using `xfail` without `raises`: any error counts as the expected failure. Writing a reason such as "broken", which does not say what has to happen for the marker to be removed. Never running the tests that `-m "not slow"` leaves out.

## Safety

A skipped test protects nothing, and the run stays green. Look for `skipped` and `xfailed` in the last line, and review those tests from time to time.

## Guided activity

Someone silenced two failures in this file:

```python
# practice/m01/markers-skip-xfail/start/test_hidden.py
import pytest

from stockroom.rules import Product, needs_restock, remove


@pytest.mark.skip(reason="fails, look at it later")
def test_product_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is False


@pytest.mark.xfail(reason="remove refuses to empty the stock")
def test_remove_can_empty_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantty == 0
```

```bash
python -m pytest -q practice/m01/markers-skip-xfail/start
python practice/check.py m01/markers-skip-xfail
```

```text
$ python practice/check.py m01/markers-skip-xfail
Not checked: skipped or expected-to-fail tests are not accepted here
```

The checker does not accept suites with silenced tests. In `practice/m01/markers-skip-xfail/start`, remove one marker at a time, run the test and read the failure. Is the problem in Stockroom or in the test? Is the reason of the `xfail` true? Fix what is wrong until the checker accepts the suite. Compare with the [answer](../answers/README.md#markers-skip-and-xfail).

## Summary

Register your markers, and give each `skip` and `xfail` a reason. They describe a known situation. They are not a place to put failures that you have not read.

## Navigation

[Guide](../../../README.md) · [Previous: Comparing Numbers and Collections](../comparing-values/README.md) · [Next: Reading Reports and Exit Codes](../reading-reports/README.md)
