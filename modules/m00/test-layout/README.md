# Test Files and Project Layout

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Organize code and tests so that pytest finds and imports both

## Prerequisites

[Watching a Test Fail](../watching-a-test-fail/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Finding the tests is called collection. By default, pytest enters the folders it receives, opens the files named `test_*.py` or `*_test.py`, and collects the functions whose names start with `test`. Anything else is ignored without a warning, and a forgotten test looks the same as a test that does not exist.

Code and tests live in separate folders, so that the product does not depend on its tests:

```text
stockroom/
  pyproject.toml
  stockroom/
    __init__.py
    rules.py
    ...
  tests/
    test_rules.py
    ...
  practice/
    check.py
    m00/
```

The outer `stockroom` is the project folder. The inner one is the package, the code that you import.

## Examples

The project tells pytest how to work in `pyproject.toml`:

```toml
# pyproject.toml
[tool.pytest.ini_options]
# Run pytest from this folder: python -m pytest
testpaths = ["tests"]
pythonpath = ["."]
addopts = ["--strict-markers", "--strict-config", "--import-mode=importlib"]
xfail_strict = true
markers = ["slow: takes longer than the others"]
```

- `testpaths`: where to look when you give no path. That is why `practice`, with tests that fail on purpose, does not take part in the normal run.
- `pythonpath`: adds this folder to the import path, so that `from stockroom.rules import ...` works.
- `--import-mode=importlib`: lets two folders have test files with the same name.
- The two `--strict` options turn typing mistakes in markers and settings into errors. `xfail_strict` concerns tests marked as expected to fail. `markers` lists the markers that the project accepts. Module M01 returns to them.

This example folder has two files, `test_receive.py` and `remove_checks.py`. The first one has two checks:

```python
# practice/m00/test-layout/example/test_receive.py
from stockroom.rules import Product, receive


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def receive_keeps_the_original():
    cable = make_cable()
    receive(cable, 5)
    assert cable.quantity == 10
```

Ask pytest what it finds, without running anything:

```bash
python -m pytest --collect-only -q practice/m00/test-layout/example
```

## Expected results

```text
$ python -m pytest --collect-only -q practice/m00/test-layout/example
practice/m00/test-layout/example/test_receive.py::test_receive_adds_units

1 test collected in 0.01s
```

One test out of three checks. `receive_keeps_the_original` does not start with `test`, and the whole `remove_checks.py` file was ignored because of its name. Nothing failed, and nothing warned you.

## Common errors

Running pytest in the folder above `stockroom`: it does not find this `pyproject.toml`, and imports fail with "No module named stockroom.rules". Trusting "passed" without looking at the number of tests. Naming a helper function `test_something`: pytest will run it as a test.

## Safety

Collection imports the test files, so any code outside the functions runs even with `--collect-only`. Keep actions that change files out of there.

## Guided activity

The folder `practice/m00/test-layout/start` has one file with two checks, and pytest finds none:

```python
# practice/m00/test-layout/start/stock_checks.py
from stockroom.rules import Product, receive, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def test_remove_takes_units():
    assert remove(make_cable(), 3).quantity == 7
```

Without changing what the checks do, rename what is needed so that pytest finds both. Then confirm:

```bash
python -m pytest --collect-only -q practice/m00/test-layout/start
python practice/check.py m00/test-layout
```

Compare with the [answer](../answers/README.md#test-files-and-project-layout).

## Summary

Names decide what pytest runs. Keep code and tests apart, run from the project folder, and check the number of tests, not only the color.

## Navigation

[Guide](../../../README.md) · [Previous: Watching a Test Fail](../watching-a-test-fail/README.md) · [Next: The Daily Test Loop](../daily-test-loop/README.md)
