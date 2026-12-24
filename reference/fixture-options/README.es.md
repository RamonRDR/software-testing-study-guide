# Opciones de fixtures

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Formas de preparar datos y recursos para las pruebas, compartirlos y limpiarlos. Una prueba pide una fixture con un parámetro del mismo nombre.

## `@pytest.fixture`

**Finalidad:** Marca una función que prepara un valor para las pruebas que lo piden. No la llames tú: pytest detiene una prueba que llama a una fixture directamente.

**Firma:** `@pytest.fixture(*, scope="function", params=None, autouse=False, ids=None, name=None)`

**Ejemplo:**

```python
# from practice/m10/fixture-options/test_fixtures.py
@pytest.fixture
def stock(cable):
    return Stock([cable])


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7
```

**Lección:** [Tu primera fixture](../../modules/m03/first-fixture/README.es.md)

## `yield`

**Finalidad:** Entrega el valor y después limpia. Las líneas después de `yield` se ejecutan aunque la prueba falle, pero no cuando falla la preparación anterior.

**Firma:** `yield value`

**Ejemplo:**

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

**Lección:** [Preparación y limpieza con yield](../../modules/m03/setup-and-cleanup/README.es.md)

## `scope`

**Finalidad:** Indica cuánto tiempo vive el valor. Amplía el alcance solo para datos lentos que ninguna prueba cambia. Una fixture no puede pedir otra de alcance menor.

**Firma:** `@pytest.fixture(scope=scope)`, `scope`: `"function"`, `"class"`, `"module"`, `"package"`, `"session"`

**Ejemplo:**

```python
# from practice/m10/fixture-options/test_fixtures.py
@pytest.fixture(scope="module")
def products():
    return tuple(Product(f"CAB-{number:03}", "Cable", 10, 4) for number in range(500))


def test_all_products_are_kept(products):
    assert len(Stock(products).products()) == 500
```

**Lección:** [Alcance de las fixtures](../../modules/m03/fixture-scope/README.es.md)

## `params`

**Finalidad:** Repite cada prueba que pide la fixture, una vez por cada valor. Úsalo cuando todas las pruebas deben cumplirse en todos los contextos.

**Firma:** `@pytest.fixture(params=[...])`

**Ejemplo:**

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

**Lección:** [Fixtures parametrizadas](../../modules/m03/parametrized-fixtures/README.es.md), [Contratos entre capas](../../modules/m05/contract-between-layers/README.es.md)

## `request.param`

**Finalidad:** Contiene el valor actual dentro de una fixture con `params`. No existe en una fixture sin parámetros.

**Firma:** `request.param`

**Ejemplo:**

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

**Lección:** [Fixtures parametrizadas](../../modules/m03/parametrized-fixtures/README.es.md)

## `autouse`

**Finalidad:** Ejecuta la fixture para cada prueba que puede verla, sin que nadie la pida. Resérvala para protecciones como esta, porque quien lee la prueba no la ve.

**Firma:** `@pytest.fixture(autouse=True)`

**Ejemplo:**

```python
# from practice/m10/fixture-options/test_fixtures.py
@pytest.fixture(autouse=True)
def no_mail_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)


def test_mail_needs_a_server():
    with pytest.raises(RuntimeError, match="set STOCKROOM_MAIL_HOST"):
        send_mail("ana@example.com", "subject", "text")
```

**Lección:** [Dónde aplicar el patch y autospec](../../modules/m04/where-to-patch/README.es.md)

## `conftest.py`

**Finalidad:** Comparte fixtures con las pruebas de la carpeta y de las carpetas que contiene, sin import. Cuando un nombre se repite, vale la definición más cercana.

**Firma:** `conftest.py`, en la carpeta de las pruebas o en una superior

**Ejemplo:**

```python
# practice/m10/fixture-options/conftest.py
import pytest

from stockroom.rules import Product


@pytest.fixture
def cable():
    """Any test in this folder can ask for this cable."""
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
```

**Lección:** [Compartir fixtures con conftest.py](../../modules/m03/conftest/README.es.md)

## `--setup-show`

**Finalidad:** Muestra cuándo se prepara y se limpia cada fixture. La letra es el alcance: `M` de módulo y `F` de función. La fixture con `autouse` también aparece.

**Firma:** `python -m pytest --setup-show`

**Ejemplo:**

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

**Lección:** [Alcance de las fixtures](../../modules/m03/fixture-scope/README.es.md)

## Ejecutar los ejemplos

Cinco funciones de prueba dan seis pruebas, porque `any_stock` tiene dos valores:

```text
$ python -m pytest -q practice/m10/fixture-options
......                                                                   [100%]
6 passed in 0.02s
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Opciones de parametrización](../parametrization-options/README.es.md) · [Siguiente: Fixtures integradas](../built-in-fixtures/README.es.md)
