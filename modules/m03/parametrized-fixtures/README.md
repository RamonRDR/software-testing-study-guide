# Parametrized Fixtures

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Run the same tests against more than one prepared context

## Prerequisites

[Data Factories](../data-factories/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Parametrizing a test, as in M02, changes its inputs. Sometimes the inputs are the same and what changes is the starting point: the same stock may have just been created, or it may have been read from a file. The rules must hold in both contexts.

A fixture can also have parameters. With `@pytest.fixture(params=[...])`, pytest prepares it once for each value and repeats every test that asks for it. Inside the fixture, `request.param` is the current value. `request` is a parameter that pytest itself fills in.

Choose this when all the tests must hold in every context. If the expected result changes with the case, parametrize the test instead.

## Examples

Two tests, two contexts, four runs:

```python
# practice/m03/parametrized-fixtures/example/test_contexts.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.fixture(params=["new", "loaded"])
def stock(request, tmp_path):
    if request.param == "new":
        return make_stock()
    path = tmp_path / "stock.json"
    save(make_stock(), path)
    return load(path)


def test_only_the_mouse_needs_restock(stock):
    assert stock.to_restock() == ["MOU-001"]


def test_all_the_cables_can_leave(stock):
    stock.remove("CAB-001", 10)
    assert stock.get("CAB-001").quantity == 0
```

```bash
python -m pytest --collect-only -q practice/m03/parametrized-fixtures/example
python -m pytest -q practice/m03/parametrized-fixtures/example
```

## Expected results

The context appears in brackets in the name of each test:

```text
$ python -m pytest --collect-only -q practice/m03/parametrized-fixtures/example
practice/m03/parametrized-fixtures/example/test_contexts.py::test_only_the_mouse_needs_restock[new]
practice/m03/parametrized-fixtures/example/test_contexts.py::test_only_the_mouse_needs_restock[loaded]
practice/m03/parametrized-fixtures/example/test_contexts.py::test_all_the_cables_can_leave[new]
practice/m03/parametrized-fixtures/example/test_contexts.py::test_all_the_cables_can_leave[loaded]

4 tests collected in 0.01s
```

```text
$ python -m pytest -q practice/m03/parametrized-fixtures/example
....                                                                     [100%]
4 passed in 0.02s
```

Suppose that `save` lost the reorder point. The mouse would come back from the file with 0, and only `test_only_the_mouse_needs_restock[loaded]` would fail. The name already says where to look: the file, not the rule.

## Common errors

Writing `if` in the test to know which context is running: the tests are then not the same, and it is better to separate them. Adding contexts that cannot break anything new: each one repeats every test, and the run becomes slower. Combining two fixtures with parameters without noticing: with two contexts in one and three in the other, each test that asks for both runs six times.

## Safety

Each context must start from its own data. Here `make_stock()` creates a new stock every time, and `tmp_path` gives a new folder to each run. Do not reuse one object between contexts.

## Guided activity

A stock must work normally after it refuses an order. In `practice/m03/parametrized-fixtures/start`, the tests only use a new stock. The data and the two tests are the same as in the example, and the fixture is this one:

```python
# from practice/m03/parametrized-fixtures/start/test_refusal.py
@pytest.fixture
def stock():
    return make_stock()
```

Run the checker and see what is missed. Then give the fixture two contexts, `new` and `after_refusal`. In the second, before returning the stock, call `remove_all` with 2 cables and 4 mice, and expect the refusal with `pytest.raises(InsufficientStock)`. There are only 3 mice, so nothing should leave. Do not change the tests.

```bash
python practice/check.py m03/parametrized-fixtures
```

Which test finds the defect, and in which context? Compare with the [answer](../answers/README.md#parametrized-fixtures).

## Summary

A fixture with parameters repeats the same tests from different starting points. Use it when the expected result does not change, and give each context a clear name.

## Navigation

[Guide](../../../README.md) · [Previous: Data Factories](../data-factories/README.md) · [Next: Isolation and Test Order](../isolation-and-order/README.md)
