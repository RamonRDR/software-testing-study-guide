# Reading Reports and Exit Codes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Interpret the summary, the outcome letters and the exit code of a run

## Prerequisites

[Markers, skip and xfail](../markers-skip-xfail/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A run gives its result in three forms: a letter for each test, a summary for people, and a number for other programs.

The letters are:

- `.` passed, and `F` failed;
- `E` is an error outside the test itself, in its preparation or cleanup, which module M03 covers;
- `s` skipped, and `x` failed as expected;
- `X` passed when a failure was expected. In Stockroom this appears as `F`, because of `xfail_strict`.

The option `-ra` adds to the summary one line for each test that did not simply pass, with its reason.

The number is the exit code, which every program leaves when it ends. An automatic system, such as the one that runs the tests of a project after each change, does not read the report. It looks only at this number, where 0 means success:

- 0: the tests that ran passed;
- 1: at least one test failed or had an error;
- 2: the run was interrupted, for example by a broken test file or by Ctrl+C;
- 4: the command was wrong, such as an option or a path that does not exist;
- 5: no test was run, because none was found or chosen.

Others exist, but they are rare.

## Examples

This file has a different outcome in almost every test:

```python
# practice/m01/reading-reports/example/test_outcomes.py
import pytest

from stockroom.rules import Product, needs_restock, receive, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def test_remove_takes_units():
    # Wrong on purpose: the lesson uses this failure.
    assert remove(make_cable(), 3).quantity == 8


@pytest.mark.skip(reason="the supplier list does not exist yet")
def test_supplier_of_a_product():
    assert make_cable().supplier == "Example Cables"


@pytest.mark.xfail(raises=AssertionError, reason="spaces around a name are not removed yet")
def test_name_loses_the_spaces_around_it():
    cable = Product("CAB-001", " USB cable ", quantity=10, reorder_point=4)
    assert cable.name == "USB cable"


@pytest.mark.xfail(reason="a full stock asked for restock")
def test_full_stock_does_not_need_restock():
    assert needs_restock(make_cable()) is False
```

The terminal does not show the exit code by itself. Ask for it right after the command. In Bash:

```bash
python -m pytest -q -ra --tb=short practice/m01/reading-reports/example/test_outcomes.py
echo $?
```

In PowerShell:

```powershell
python -m pytest -q -ra --tb=short practice/m01/reading-reports/example/test_outcomes.py
$LASTEXITCODE
```

## Expected results

```text
$ python -m pytest -q -ra --tb=short practice/m01/reading-reports/example/test_outcomes.py
.FsxF                                                                    [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m01/reading-reports/example/test_outcomes.py:17: in test_remove_takes_units
    assert remove(make_cable(), 3).quantity == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)
E    +      where Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4) = make_cable()
____________________ test_full_stock_does_not_need_restock _____________________
[XPASS(strict)] a full stock asked for restock
=========================== short test summary info ============================
SKIPPED [1] practice/m01/reading-reports/example/test_outcomes.py:20: the supplier list does not exist yet
XFAIL practice/m01/reading-reports/example/test_outcomes.py::test_name_loses_the_spaces_around_it - spaces around a name are not removed yet
FAILED practice/m01/reading-reports/example/test_outcomes.py::test_remove_takes_units
FAILED practice/m01/reading-reports/example/test_outcomes.py::test_full_stock_does_not_need_restock
2 failed, 1 passed, 1 skipped, 1 xfailed in 0.03s
```

The exit code is 1. Read from the end: the last line has the counts. Then the summary says why the skipped and the expected failure are there, and which two tests failed. The second one is an XPASS: `reason` describes a problem that no longer exists.

The same folder has `test_broken.py`, which uses `Prodct` instead of `Product` outside any function. If you run the whole folder, the exit code is 2:

```text
$ python -m pytest -q --tb=short practice/m01/reading-reports/example
==================================== ERRORS ====================================
_____ ERROR collecting practice/m01/reading-reports/example/test_broken.py _____
practice/m01/reading-reports/example/test_broken.py:4: in <module>
    CABLE = Prodct("CAB-001", "USB cable", quantity=10, reorder_point=4)
            ^^^^^^
E   NameError: name 'Prodct' is not defined
=========================== short test summary info ============================
ERROR practice/m01/reading-reports/example/test_broken.py - NameError: name '...
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.07s
```

One broken file stopped everything. There are no letters, because none of the other tests ran.

## Common errors

Running another command before asking for the exit code: you see the code of that other command. Using `$?` in PowerShell, which answers only `True` or `False`. Reading a 0 as "everything was checked": skipped tests also give 0. Treating 5 as success: a mistake in a name may have left all the tests out.

## Safety

Do not change a script to ignore a code different from 0 just to make it green. The number is the only thing that the next step sees.

## Guided activity

Before you run each command, write down which exit code you expect. Then run it and ask for the code:

```bash
python -m pytest -q tests/test_rules.py
python -m pytest -q -ra practice/m01/reading-reports/example/test_all_skipped.py
python -m pytest -q -k supplyer practice/m01/reading-reports/example/test_outcomes.py
python -m pytest -q practice/m01/reading-reports/example/test_outcome.py
```

Which one gives 0 without checking any rule? What would you look at in the report to notice it? Compare with the [answer](../answers/README.md#reading-reports-and-exit-codes).

## Summary

Letters for each test, `-ra` for the reasons, and an exit code for the programs. A 0 says that nothing failed, so also look at how many tests really ran.

## Navigation

[Guide](../../../README.md) · [Previous: Markers, skip and xfail](../markers-skip-xfail/README.md)
