# Isolated SQLite Persistence: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

Las fixtures, compartidas por los dos archivos:

```python
# practice/m09/isolated-sqlite-persistence/solution/conftest.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import Product


@pytest.fixture
def path(tmp_path):
    return tmp_path / "stock.db"


@pytest.fixture
def connection(path):
    with closing(sqlite3.connect(path)) as connection:
        yield connection


@pytest.fixture
def stock(connection):
    stock = SqliteStock(connection)
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    return stock


@pytest.fixture
def saved_quantities(path):
    """Read the file as another program would: with a connection of its own."""
    def read():
        with closing(sqlite3.connect(path)) as other:
            return dict(other.execute("SELECT sku, quantity FROM products"))

    return read
```

Lo que se debe guardar:

```python
# practice/m09/isolated-sqlite-persistence/solution/test_saved.py
import sqlite3
from contextlib import closing

from stockroom.database import SqliteStock
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_an_added_product_is_complete_in_the_next_connection(path):
    with closing(sqlite3.connect(path)) as connection:
        SqliteStock(connection).add(CABLE)
    with closing(sqlite3.connect(path)) as connection:
        assert SqliteStock(connection).products() == [CABLE]


def test_received_units_are_saved_for_that_product_only(stock, saved_quantities):
    stock.receive("CAB-001", 5)
    assert saved_quantities() == {"CAB-001": 15, "MOU-001": 3}


def test_removed_units_are_saved_for_that_product_only(stock, saved_quantities):
    stock.remove("CAB-001", 4)
    assert saved_quantities() == {"CAB-001": 6, "MOU-001": 3}


def test_an_order_with_two_products_is_saved(stock, saved_quantities):
    stock.remove_all({"CAB-001": 4, "MOU-001": 3})
    assert saved_quantities() == {"CAB-001": 6, "MOU-001": 0}
```

Lo que se debe rechazar:

```python
# practice/m09/isolated-sqlite-persistence/solution/test_refused.py
import sqlite3

import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import UnknownProduct


def test_a_repeated_sku_is_refused_and_the_first_product_stays(stock):
    first = stock.get("CAB-001")
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))
    assert stock.get("CAB-001") == first


def test_an_unknown_product_is_refused(stock):
    with pytest.raises(UnknownProduct, match="KEY-001 is not in the stock"):
        stock.receive("KEY-001", 1)


def test_an_order_that_fails_on_its_second_product_is_undone(stock, saved_quantities):
    with pytest.raises(InsufficientStock, match="MOU-001 has 3 units"):
        stock.remove_all({"CAB-001": 4, "MOU-001": 4})
    assert [product.quantity for product in stock.products()] == [10, 3]
    assert saved_quantities() == {"CAB-001": 10, "MOU-001": 3}


@pytest.mark.parametrize(("command", "message"), [
    pytest.param("UPDATE products SET quantity = -1",
                 "CHECK constraint failed", id="negative quantity"),
    pytest.param("UPDATE products SET reorder_point = -1",
                 "CHECK constraint failed", id="negative reorder point"),
    pytest.param("INSERT INTO products VALUES ('KEY-001', NULL, 1, 2)",
                 "NOT NULL constraint failed: products.name", id="missing name"),
    pytest.param("INSERT INTO products VALUES ('CAB-001', 'Copy', 1, 2)",
                 "UNIQUE constraint failed: products.sku", id="repeated sku"),
])
def test_the_table_refuses_bad_data_from_any_program(stock, connection, command, message):
    with pytest.raises(sqlite3.IntegrityError, match=message):
        connection.execute(command)
```

## Resultado esperado

```text
$ python practice/check.py m09/isolated-sqlite-persistence --solution
Tests that pass on the correct code: 11
caught  m09-database-forgets-add: an added product is lost when the connection closes
caught  database-does-not-save-receive: units received are lost when the connection closes
caught  m09-database-open-erases: opening the stock again erases the products
caught  m09-database-changes-every-row: a change to one product changes all of them
caught  m09-database-add-overwrites: adding a repeated SKU replaces the saved product
caught  database-saves-before-failing: a failed remove_all keeps the changes made before the error
caught  database-allows-negative: the table accepts a negative quantity
Planted defects caught: 7 of 7
This does not prove that the suite is complete.
```

Cuando aparece la primera línea, la suite ya pasó en los dos órdenes.

## Decisiones

**Por qué la suite original no respondía nada.** La conexión se creaba una vez, al importar el archivo, así que cada prueba necesitaba las anteriores. Además, `:memory:` no tiene un archivo que otra conexión pueda abrir. El primer temor no se podía probar allí, hicieran lo que hicieran las pruebas.

**La tableta es una segunda conexión.** `saved_quantities` abre el archivo con una conexión propia y pregunta con SQL puro. Si usara la conexión de la prueba, vería también cambios que no se guardaron. No usa `SqliteStock`, porque la pregunta es qué hay en el archivo, para cualquier programa.

**Añadir tiene una prueba sin la fixture `stock`.** Este es el defecto más escondido. Si `add` no guarda, el producto queda pendiente en la conexión. El siguiente `receive` abre `with self._connection:` y, al final, guarda todo lo pendiente, incluido el producto. Por eso, una prueba que añade, recibe y después mira el archivo no encuentra nada malo. Esta añade, cierra y abre de nuevo, sin ninguna otra operación. Mira qué pruebas fallan con el defecto:

```bash
python practice/check.py m09/isolated-sqlite-persistence --solution --show m09-database-forgets-add
```

Fallan dos pruebas: esta y la del pedido rechazado. En la segunda, los productos de la fixture todavía están pendientes, y el rollback del pedido se los lleva también.

**El pedido rechazado se comprueba desde los dos lados.** Dos errores distintos llevan a un pedido a medias:

- Si el cambio de cada producto se guarda en el momento, las dos conexiones ven 6 cables en lugar de 10.
- Si no hay ninguna transacción, el cambio queda pendiente. La conexión que falló ve 6, y las demás todavía ven 10. La siguiente operación correcta lo guardaría, sin que nadie lo pidiera.

El verificador planta solo el primero. El segundo lo detecta la línea que usa `stock.products()`.

**El orden de los productos en el pedido rechazado importa.** El cable va primero y es válido. Si el ratón fuera primero, la operación fallaría antes de cualquier cambio, y no habría nada que deshacer.

**Las restricciones reciben SQL.** `Product` rechaza -1 mucho antes que la tabla, así que solo el SQL muestra la última protección. El mensaje dice qué tipo de restricción actuó, porque `sqlite3.IntegrityError` es el mismo tipo para todas.

**Alternativas rechazadas:**

- Una base de datos para todo el módulo, limpiada entre las pruebas. Sería un poco más rápido, pero la limpieza es una cosa más que puede fallar. Estas pruebas tardan una fracción de segundo.
- Borrar el archivo a mano al final. `closing` cierra la conexión, también cuando falla una prueba, y pytest borra por sí solo las carpetas temporales antiguas.
- Probar todas las cantidades inválidas a través de la base de datos. Las reglas tienen su propia suite. Aquí basta un rechazo en medio de un pedido para probar la transacción.

## Extensiones

**1. Otros errores en medio de un pedido.** El rollback no depende del tipo del error: `with self._connection:` deshace los cambios cuando cualquier excepción sale del bloque. Los tres casos tienen la misma forma, así que caben en una prueba. `CABLE` y `MOUSE` son los dos productos de la fixture:

```python
# from practice/m09/isolated-sqlite-persistence/extension/test_other_failures.py
@pytest.mark.parametrize(("second", "amount", "error"), [
    pytest.param("KEY-001", 1, UnknownProduct, id="unknown product"),
    pytest.param("MOU-001", 0, ValueError, id="zero units"),
    pytest.param("MOU-001", "2", TypeError, id="amount as text"),
])
def test_any_error_undoes_the_order(stock, second, amount, error):
    with pytest.raises(error):
        stock.remove_all({"CAB-001": 4, second: amount})
    assert stock.products() == [CABLE, MOUSE]
```

**2. La alerta después de cerrar.**

```python
# from practice/m09/isolated-sqlite-persistence/extension/test_other_failures.py
def test_an_alert_is_remembered_by_the_next_connection(connection, path):
    SqliteHistory(connection).record("MOU-001", FRIDAY)
    with closing(sqlite3.connect(path)) as other:
        assert SqliteHistory(other).was_sent("MOU-001", FRIDAY)
```

Para saber que puede fallar, planta el defecto a mano en una copia del proyecto: en `record`, cambia `with self._connection:` por `if True:`. La inserción se sigue haciendo, pero nadie la guarda, y la segunda conexión no encuentra la alerta. En el uso real, el comprador recibiría la misma alerta otra vez en cada reinicio.

**3. Dos programas a la vez.** SQLite permite un solo programa escribiendo a la vez. Normalmente, el segundo espera hasta cinco segundos y después falla con `database is locked`. La fixture de esta extensión pide una espera de cero:

```python
# from practice/m09/isolated-sqlite-persistence/extension/test_other_failures.py
@pytest.fixture
def connection(path):
    with closing(sqlite3.connect(path, timeout=0)) as connection:
        yield connection
```

La prueba ocupa el lugar de la tableta y empieza a escribir con `BEGIN IMMEDIATE`, un comando que reserva en el momento el derecho a escribir. Todo ocurre en un solo hilo, en un orden fijo, así que la suerte no interviene:

```python
# from practice/m09/isolated-sqlite-persistence/extension/test_other_failures.py
def test_a_change_is_refused_while_another_program_is_saving(stock, path):
    with closing(sqlite3.connect(path)) as other:
        other.execute("BEGIN IMMEDIATE")
        with pytest.raises(sqlite3.OperationalError, match="database is locked"):
            stock.receive("CAB-001", 5)
        other.rollback()
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15
```

La oficina ve un error, y no una cantidad equivocada. Cuando la tableta termina, la misma operación funciona. `stockroom/cli.py` no trata `OperationalError`, así que hoy la oficina vería un traceback. Es un buen tema para una issue, y no para un cambio silencioso en esta suite.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
