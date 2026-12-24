# Configuration Options

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Settings of the project, kept in the `[tool.pytest.ini_options]` table of `pyproject.toml`, so that everyone runs the tests in the same way.

## `testpaths`

**Purpose:** Says where to look for tests when the command has no path. A command with a path ignores it.

**Signature:** `testpaths = ["folder", ...]`

**Example:**

```toml
# from pyproject.toml
# Run pytest from this folder: python -m pytest
testpaths = ["tests"]
```

**Lesson:** [Test Files and Project Layout](../../modules/m00/test-layout/README.md)

## `pythonpath`

**Purpose:** Adds folders to the import path, so that `from stockroom.rules import Product` works. The folders are relative to the one with `pyproject.toml`.

**Signature:** `pythonpath = ["folder", ...]`

**Example:**

```toml
# from pyproject.toml
pythonpath = ["."]
```

**Lesson:** [Test Files and Project Layout](../../modules/m00/test-layout/README.md)

## `addopts`

**Purpose:** Adds options to every command. Keep here only what every run needs: an option that hides tests would hide them from everyone.

**Signature:** `addopts = ["option", ...]`

**Example:**

```toml
# from pyproject.toml
addopts = ["--strict-markers", "--strict-config", "--import-mode=importlib"]
```

**Lesson:** [Test Files and Project Layout](../../modules/m00/test-layout/README.md)

## `markers`

**Purpose:** Registers the markers of the project. The text after the colon appears in `python -m pytest --markers`.

**Signature:** `markers = ["name: description", ...]`

**Example:**

```toml
# from pyproject.toml
markers = ["slow: takes longer than the others"]
```

**Lesson:** [Markers, skip and xfail](../../modules/m01/markers-skip-xfail/README.md)

## `--strict-markers`

**Purpose:** Stops the run at a marker that is not registered. Without it, the wrong name below gives only a warning, and `-m "not slow"` still runs the test.

**Signature:** `addopts = ["--strict-markers"]`

**Example:**

```python
# from practice/m01/markers-skip-xfail/example/test_typo.py
@pytest.mark.slwo
def test_receive_adds_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(cable, 5).quantity == 15
```

**Lesson:** [Markers, skip and xfail](../../modules/m01/markers-skip-xfail/README.md)

## `--strict-config`

**Purpose:** Turns an unknown setting into an error, so that a typing mistake is not ignored. Here `-o` sets a misspelled `testpaths` for one run.

**Signature:** `addopts = ["--strict-config"]`

**Example:**

```text
$ python -m pytest -q -o testpats=tests practice/m10/configuration-options/full
no tests ran in 0.01s
ERROR: Unknown config option: testpats
```

**Lesson:** [Test Files and Project Layout](../../modules/m00/test-layout/README.md)

## `--import-mode`

**Purpose:** Chooses how test files are imported. With `importlib`, two folders can have a file with the same name. With the default, `prepend`, two such files without `__init__.py` give the error "import file mismatch".

**Signature:** `--import-mode=mode`, `mode`: `prepend`, `append`, `importlib`

**Example:**

```python
# from practice/m10/configuration-options/low/test_stock.py
# The folder "full" has a file with this same name.
from stockroom.rules import Product
from stockroom.stock import Stock


def test_a_low_stock_needs_cables():
    cable = Product("CAB-001", "USB cable", quantity=2, reorder_point=4)
    assert Stock([cable]).to_restock() == ["CAB-001"]
```

**Lesson:** [Test Files and Project Layout](../../modules/m00/test-layout/README.md)

## `xfail_strict`

**Purpose:** Makes a test marked with `xfail` fail when it passes, so that nobody forgets an old marker. In pytest 9 the setting is also called `strict_xfail`.

**Signature:** `xfail_strict = true`

**Example:**

```python
# from practice/m10/configuration-options/test_xfail.py
@pytest.mark.xfail(reason="remove refuses the last unit")
def test_remove_can_empty_the_stock():
    # Wrong on purpose: the reason is no longer true, so the test passes.
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0
```

**Lesson:** [Markers, skip and xfail](../../modules/m01/markers-skip-xfail/README.md)

## Run the examples

The two files called `test_stock.py` pass. The test with the forgotten `xfail` fails on purpose:

```text
$ python -m pytest -q practice/m10/configuration-options
..F                                                                      [100%]
=================================== FAILURES ===================================
_______________________ test_remove_can_empty_the_stock ________________________
[XPASS(strict)] remove refuses the last unit
=========================== short test summary info ============================
FAILED practice/m10/configuration-options/test_xfail.py::test_remove_can_empty_the_stock
1 failed, 2 passed in 0.01s
```

## Navigation

[Guide](../../README.md) · [Previous: Command-Line Options](../command-line-options/README.md) · [Next: Assertions and Exceptions](../assertions-and-exceptions/README.md)
