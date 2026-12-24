# Fixture Options

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Ways to prepare data and resources for tests, share them and clean them up. A test asks for a fixture with a parameter of the same name.

## `@pytest.fixture`

**Purpose:** Marks a function that prepares a value for the tests that ask for it. Do not call it yourself: pytest stops a test that calls a fixture directly.

**Signature:** `@pytest.fixture(*, scope="function", params=None, autouse=False, ids=None, name=None)`

**Example:**

```python
# from practice/m10/fixture-options/test_fixtures.py
@pytest.fixture
def stock(cable):
    return Stock([cable])


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7
```

**Lesson:** [Your First Fixture](../../modules/m03/first-fixture/README.md)

## `yield`

**Purpose:** Hands over the value and then cleans up. The lines after `yield` run even when the test fails, but not when the preparation before it fails.

**Signature:** `yield value`

**Example:**

```python
# from practice/m10/fixture-options/test_fixtures.py
@pytest.fixture
def connection():
    connection = sqlite3.connect(":memory:")
    yield connection
    connection.close()


def test_add_to_the_database(connection, cable):
    stock = SqliteStock(connection)
    stock.add(cable)
    assert stock.products() == [cable]
```

**Lesson:** [Setup and Cleanup with yield](../../modules/m03/setup-and-cleanup/README.md)

## `scope`

**Purpose:** Says how long the value lives. Widen it only for slow data that no test changes. A fixture cannot ask for another with a narrower scope.

**Signature:** `@pytest.fixture(scope=scope)`, `scope`: `"function"`, `"class"`, `"module"`, `"package"`, `"session"`

**Example:**

```python
# from practice/m10/fixture-options/test_fixtures.py
@pytest.fixture(scope="module")
def products():
    return tuple(Product(f"CAB-{number:03}", "Cable", 10, 4) for number in range(500))


def test_all_products_are_kept(products):
    assert len(Stock(products).products()) == 500
```

**Lesson:** [Fixture Scope](../../modules/m03/fixture-scope/README.md)

## `params`

**Purpose:** Repeats every test that asks for the fixture, once for each value. Use it when all the tests must hold in every context.

**Signature:** `@pytest.fixture(params=[...])`

**Example:**

```python
# from practice/m10/fixture-options/test_fixtures.py
@pytest.fixture(params=["memory", "database"])
def any_stock(request, connection):
    if request.param == "memory":
        return Stock()
    return SqliteStock(connection)


def test_a_new_stock_is_empty(any_stock):
    assert any_stock.products() == []
```

**Lesson:** [Parametrized Fixtures](../../modules/m03/parametrized-fixtures/README.md), [Contracts Between Layers](../../modules/m05/contract-between-layers/README.md)

## `request.param`

**Purpose:** Holds the current value inside a fixture with `params`. It does not exist in a fixture without parameters.

**Signature:** `request.param`

**Example:**

```python
# from practice/m03/parametrized-fixtures/example/test_contexts.py
@pytest.fixture(params=["new", "loaded"])
def stock(request, tmp_path):
    if request.param == "new":
        return make_stock()
    path = tmp_path / "stock.json"
    save(make_stock(), path)
    return load(path)
```

**Lesson:** [Parametrized Fixtures](../../modules/m03/parametrized-fixtures/README.md)

## `autouse`

**Purpose:** Runs the fixture for every test that can see it, without anyone asking. Keep it for protections such as this one, because the reader of a test does not see it.

**Signature:** `@pytest.fixture(autouse=True)`

**Example:**

```python
# from practice/m10/fixture-options/test_fixtures.py
@pytest.fixture(autouse=True)
def no_mail_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)


def test_mail_needs_a_server():
    with pytest.raises(RuntimeError, match="set STOCKROOM_MAIL_HOST"):
        send_mail("ana@example.com", "subject", "text")
```

**Lesson:** [Where to Patch and autospec](../../modules/m04/where-to-patch/README.md)

## `conftest.py`

**Purpose:** Shares fixtures with the tests of the folder and of the folders inside it, without an import. When a name is repeated, the nearest definition wins.

**Signature:** `conftest.py`, in the folder of the tests or in one above it

**Example:**

```python
# practice/m10/fixture-options/conftest.py
import pytest

from stockroom.rules import Product


@pytest.fixture
def cable():
    """Any test in this folder can ask for this cable."""
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
```

**Lesson:** [Sharing Fixtures with conftest.py](../../modules/m03/conftest/README.md)

## `--setup-show`

**Purpose:** Shows when each fixture is prepared and cleaned up. The letter is the scope: `M` for module and `F` for function. The fixture with `autouse` appears too.

**Signature:** `python -m pytest --setup-show`

**Example:**

```text
$ python -m pytest -q --setup-show practice/m10/fixture-options/test_fixtures.py::test_all_products_are_kept
    SETUP    M products
        SETUP    F monkeypatch
        SETUP    F no_mail_server (fixtures used: monkeypatch)
        practice/m10/fixture-options/test_fixtures.py::test_all_products_are_kept (fixtures used: monkeypatch, no_mail_server, products) .
        TEARDOWN F no_mail_server
        TEARDOWN F monkeypatch
    TEARDOWN M products
1 passed in 0.01s
```

**Lesson:** [Fixture Scope](../../modules/m03/fixture-scope/README.md)

## Run the examples

Five test functions give six tests, because `any_stock` has two values:

```text
$ python -m pytest -q practice/m10/fixture-options
......                                                                   [100%]
6 passed in 0.02s
```

## Navigation

[Guide](../../README.md) · [Previous: Parametrization Options](../parametrization-options/README.md) · [Next: Built-in Fixtures](../built-in-fixtures/README.md)
