# Sharing Fixtures with conftest.py

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Share fixtures by folder and explain where each one comes from

## Prerequisites

[Fixture Scope](../fixture-scope/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A fixture written in a test file is available only in that file. To share it, write it in a file called `conftest.py`. The tests in the same folder, and in the folders inside it, can then ask for it by name, without any import. pytest finds the file because of its name.

When a test asks for a fixture, pytest looks for the name in the test file, then in the `conftest.py` of the same folder, then in the folder above, and so on. The nearest one wins. The same name can therefore mean different data in two folders, and a reader who looks at the wrong `conftest.py` misunderstands the test.

Keep a fixture as close as possible to the tests that use it: in the test file while one file needs it, and in `conftest.py` when two do.

## Examples

This folder has two `conftest.py` files, and each one defines `stock`:

```text
example/
  conftest.py
  test_full.py
  low/
    conftest.py
    test_low.py
```

The first one is in `example`:

```python
# practice/m03/conftest/example/conftest.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    """Ten cables, above the reorder point."""
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
```

The one in `low` uses the same name:

```python
# from practice/m03/conftest/example/low/conftest.py
@pytest.fixture
def stock():
    """Two cables, below the reorder point."""
    return Stock([Product("CAB-001", "USB cable", quantity=2, reorder_point=4)])
```

Two tests ask for `stock`:

```python
# practice/m03/conftest/example/test_full.py
def test_full_stock_needs_nothing(stock):
    assert stock.to_restock() == []
```

```python
# practice/m03/conftest/example/low/test_low.py
def test_low_stock_needs_cables(stock):
    assert stock.to_restock() == ["CAB-001"]
```

The second command below does not run the tests. It shows which fixtures each test uses and where each one was written:

```bash
python -m pytest -q practice/m03/conftest/example
python -m pytest -q --fixtures-per-test practice/m03/conftest/example
```

## Expected results

Both tests pass, although they expect opposite answers from a fixture with the same name:

```text
$ python -m pytest -q practice/m03/conftest/example
..                                                                       [100%]
2 passed in 0.01s
```

These are the lines of the second command that matter: the file, the line and the text of each fixture.

```text
stock -- practice/m03/conftest/example/low/conftest.py:8
    Two cables, below the reorder point.
stock -- practice/m03/conftest/example/conftest.py:8
    Ten cables, above the reorder point.
```

`test_low.py` received the one from its own folder. `test_full.py` received the one from `example`, because pytest never looks into the folders below.

## Common errors

Writing `from conftest import stock`: ask for the fixture with a parameter, without importing it. Calling the file `conftests.py` or `fixtures.py`: pytest does not look for those names. Putting every fixture in the top `conftest.py`: the file grows, and nobody knows who uses each one. Reusing a name for different data without need: two names, such as `full_stock` and `low_stock`, are clearer.

## Safety

A fixture in `conftest.py` can affect many tests. Before you change its data, run the whole suite, not only the file in front of you.

## Guided activity

In `practice/m03/conftest/start`, the fixture is inside `test_add.py`:

```python
# practice/m03/conftest/start/test_add.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_add_rejects_a_repeated_sku(stock):
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))
```

The tests of `test_remove_all.py` need the same data:

```python
# practice/m03/conftest/start/test_remove_all.py
import pytest

from stockroom.rules import InsufficientStock


def test_refused_remove_all_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10
```

Run the checker and read the error. Then share the fixture without copying it, remove the imports that are no longer used, and run the checker again:

```bash
python practice/check.py m03/conftest
```

Now look at the example again. If you deleted `low/conftest.py`, which `stock` would `test_low.py` receive, and would it pass? Compare with the [answer](../answers/README.md#sharing-fixtures-with-conftestpy).

## Summary

`conftest.py` shares fixtures with its folder and the folders inside it, and the nearest definition wins. When in doubt, `--fixtures-per-test` says where each one comes from.

## Navigation

[Guide](../../../README.md) · [Previous: Fixture Scope](../fixture-scope/README.md) · [Next: Temporary Files with tmp_path](../tmp-path/README.md)
