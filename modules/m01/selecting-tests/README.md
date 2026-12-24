# Selecting Which Tests to Run

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Select tests by path, node ID and expression, and rerun only the last failures

## Prerequisites

[Names That Explain Behavior](../test-names/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

While you work on one rule, you do not need the whole suite each time. There are three ways to choose:

- **Path**: a folder or a file, as you have done until now.
- **Node ID**: the exact address of one test, `file.py::test_name`. It is the text that pytest prints after `FAILED`, so you can copy it from there.
- **Expression**: `-k` with a piece of a name. You can combine pieces with `and`, `or` and `not`, inside double quotes.

You already know the fourth, `--lf`: only the tests that failed the last time they ran.

An expression is wider than it looks. `-k` searches the name of the function, but also the name of the file and of the folders inside the project, and the markers of the test, without distinguishing capital letters. Add `--collect-only` to see what a selection includes before you trust it.

## Examples

The example folder has two files with two tests each. This is the second one. In the first, `test_receive.py`, the tests are `test_receive_adds_units` and `test_receive_keeps_the_original`:

```python
# practice/m01/selecting-tests/example/test_remove.py
from stockroom.rules import Product, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_takes_units():
    # Wrong on purpose: the lesson uses this failure.
    assert remove(make_cable(), 3).quantity == 8


def test_keeps_the_original():
    cable = make_cable()
    remove(cable, 3)
    assert cable.quantity == 10
```

Run everything, then choose in different ways. The option `--tb=no` leaves out the details of each failure:

```bash
python -m pytest -q --tb=no practice/m01/selecting-tests/example
python -m pytest -q practice/m01/selecting-tests/example/test_receive.py::test_receive_adds_units
python -m pytest -q --collect-only -k remove practice/m01/selecting-tests/example
python -m pytest -q -k "receive and not original" practice/m01/selecting-tests/example
python -m pytest -q --tb=no --lf practice/m01/selecting-tests/example
```

## Expected results

The whole folder has one failure, and its node ID is in the summary:

```text
$ python -m pytest -q --tb=no practice/m01/selecting-tests/example
..F.                                                                     [100%]
=========================== short test summary info ============================
FAILED practice/m01/selecting-tests/example/test_remove.py::test_takes_units
1 failed, 3 passed in 0.01s
```

By node ID, one test runs:

```text
$ python -m pytest -q practice/m01/selecting-tests/example/test_receive.py::test_receive_adds_units
.                                                                        [100%]
1 passed in 0.01s
```

With `-k remove`, both tests of `test_remove.py` are chosen. Their names do not contain "remove", but the name of the file does:

```text
$ python -m pytest -q --collect-only -k remove practice/m01/selecting-tests/example
practice/m01/selecting-tests/example/test_remove.py::test_takes_units
practice/m01/selecting-tests/example/test_remove.py::test_keeps_the_original

2/4 tests collected (2 deselected) in 0.01s
```

With an expression, one test passes and three are left out. "Deselected" is the word for those:

```text
$ python -m pytest -q -k "receive and not original" practice/m01/selecting-tests/example
.                                                                        [100%]
1 passed, 3 deselected in 0.01s
```

This last result is all green, but the failure still exists. `--lf` remembers it, because the failed test has not run again since then:

```text
$ python -m pytest -q --tb=no --lf practice/m01/selecting-tests/example
F                                                                        [100%]
=========================== short test summary info ============================
FAILED practice/m01/selecting-tests/example/test_remove.py::test_takes_units
1 failed in 0.01s
```

## Common errors

Reading "1 passed" and not seeing "3 deselected" beside it. Writing `-k` with several words and no quotes. Using `-k` with a short piece that appears in many names. Thinking that `--lf` with nothing to repeat runs nothing: if no failure is recorded in the path that you give, it runs everything there.

## Safety

A selection only answers for the tests that it chose. Before a commit, run the whole suite, with `python -m pytest -q`.

## Guided activity

Use the project's own suite, which runs when you give no path. Write one command for each item:

1. Run only the test `test_remove_can_empty_the_stock`, which is in `tests/test_rules.py`.
2. List, without running, the tests of `tests/test_stock.py` that have "remove" in the name, but not "all".
3. List every test about restock in `tests/test_rules.py` and `tests/test_stock.py`, with one command.

Then run `python -m pytest -q --collect-only -k stock`. The list includes `test_unknown_product`, which does not have "stock" in its name. Why? Names with square brackets are one test that runs with several values, which module M02 explains. Compare with the [answer](../answers/README.md#selecting-which-tests-to-run).

## Summary

Choose by path, by node ID or by a piece of the name, and look at what was left out. The last run is always the whole suite.

## Navigation

[Guide](../../../README.md) · [Previous: Names That Explain Behavior](../test-names/README.md) · [Next: Testing Exceptions](../testing-exceptions/README.md)
