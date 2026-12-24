# Respuestas de M05

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respuestas de las actividades guiadas de M05. Intenta primero cada actividad. Cuando la pregunta es abierta, el texto dice qué necesita una buena respuesta.

## Elegir el nivel de la prueba

Parte 1:

| Defecto | `tests/test_rules.py` | `tests/test_database.py` |
|---|---|---|
| `restock-ignores-reorder-point` | lo encuentra | no lo encuentra |
| `remove-rejects-last-unit` | lo encuentra | lo encuentra |
| `database-products-unordered` | no lo encuentra | lo encuentra |

El primer defecto necesita un producto exactamente en su punto de reposición. Las pruebas de la base no tienen ninguno, y no lo necesitan: ese caso pertenece a la regla. El tercero no está en ninguna regla, así que solo una prueba con la base puede verlo.

Las dos suites encuentran `remove-rejects-last-unit`, porque una prueba de la base retira los tres ratones. El informe de las reglas es más rápido de usar: la prueba se llama `test_remove_can_empty_the_stock`, y el fallo está en la primera llamada. En el otro, la prueba trata de guardar, y el error atraviesa tres funciones de `database.py` y `rules.py` antes de la causa.

Parte 2:

1. Unitaria. Es un cálculo, y tiene muchos casos.
2. Integración. El riesgo está en escribir el archivo y volver a leerlo.
3. Integración. El riesgo está en cómo el programa y el archivo coinciden en las columnas.

Una buena respuesta le pone nombre al riesgo en cada caso, y no solo al nivel.

## Archivos e importación de CSV

```python
# practice/m05/files-and-csv/solution/test_partial_file.py
from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


def test_bad_rows_are_reported_and_the_good_ones_stay(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(
        HEADER
        + "CAB-001,USB cable,10,4\n"
        + "MOU-001,Mouse,three,5\n"
        + "CAB-001,Another cable,1,0\n"
        + "KEY-001,Keyboard,1,2\n",
        encoding="utf-8")
    result = read_products(path)
    assert [product.sku for product in result.products] == ["CAB-001", "KEY-001"]
    assert result.problems == [
        "line 3: quantity must be a whole number",
        "line 4: CAB-001 appears more than once",
    ]
```

```text
$ python practice/check.py m05/files-and-csv --solution
Tests that pass on the correct code: 1
caught  import-stops-at-first-problem: the rows after the first problem are lost
caught  import-reports-wrong-line: the line number of a problem is one less
caught  import-keeps-repeated-sku: a repeated SKU in the file is not reported
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Una fila mala al final no muestra si el importador continuó, así que ahora hay un teclado después de las filas malas. El número de problemas era correcto incluso con la línea equivocada, y solo el texto muestra la diferencia. El SKU repetido necesita su propia fila, porque la primera prueba no tenía ninguno.

Una prueba separada para el SKU repetido también es una buena respuesta. Lo que importa es tener una fila buena después de una mala, el texto completo de los problemas y los SKU de los productos que entraron.

## Una base SQLite aislada

```python
# practice/m05/sqlite-isolation/solution/test_database.py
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
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    return stock


def test_products_are_in_sku_order(stock):
    assert [product.quantity for product in stock.products()] == [10, 3]


def test_received_units_are_saved(stock, path):
    stock.receive("CAB-001", 5)
    with closing(sqlite3.connect(path)) as other:
        assert SqliteStock(other).get("CAB-001").quantity == 15
```

```text
$ python practice/check.py m05/sqlite-isolation --solution
Tests that pass on the correct code: 2
caught  database-does-not-save-receive: units received are lost when the connection closes
caught  database-products-unordered: products come in the order they were added
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

En la carpeta start, la prueba de recepción cambiaba los cables a 15 también para la prueba del orden, cuando se ejecutaba primero.

Después de dar a cada prueba su propia base, el defecto seguía sin encontrarse porque `stock.get` usaba la misma conexión que hizo el cambio. Una conexión ve sus propios cambios aunque no se hayan guardado. Leer con otra conexión, en un archivo, muestra solo lo que se guardó. Con `":memory:"`, la segunda conexión abriría otra base, vacía, así que el archivo es necesario aquí.

## Transacciones y restricciones

```python
# from practice/m05/transactions-and-constraints/solution/test_refusals.py
def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert [product.quantity for product in stock.products()] == [10, 3]


def test_the_table_refuses_a_negative_quantity(stock, connection):
    with pytest.raises(sqlite3.IntegrityError, match="CHECK constraint failed"):
        connection.execute("UPDATE products SET quantity = -1 WHERE sku = 'CAB-001'")
```

```text
$ python practice/check.py m05/transactions-and-constraints --solution
Tests that pass on the correct code: 2
caught  database-saves-before-failing: a failed remove_all keeps the changes made before the error
caught  database-allows-negative: the table accepts a negative quantity
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

La primera prueba pedía un solo producto, y `rules.remove` lo rechazaba antes de cualquier cambio. Sin nada que deshacer, una versión sin rollback da el mismo resultado. Ahora los cables salen primero, y el rechazo de los ratones tiene que devolverlos. El orden importa: con los ratones primero, la prueba volvería a no encontrar el defecto.

En la segunda prueba, el error venía de `Product`, antes de la base. La nueva prueba envía el valor directamente a la tabla. Una buena respuesta explica, para cada prueba, dónde se detenía antes la operación.

## Probar una línea de comandos

```python
# practice/m05/command-line-tests/solution/test_refused_command.py
import subprocess
import sys

from stockroom.cli import main


def test_unknown_product_is_refused(tmp_path, capsys):
    code = main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"])
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == "error: KEY-001 is not in the stock\n"
    assert code == 1


def test_the_process_ends_with_the_code_of_the_command(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom",
         "--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"],
        capture_output=True, text=True, encoding="utf-8")
    assert result.returncode == 1
```

```text
$ python practice/check.py m05/command-line-tests --solution
Tests that pass on the correct code: 2
caught  cli-errors-in-output: refused operations write the error to the normal output
caught  cli-always-succeeds: a refused operation ends with exit code 0
caught  m05-process-loses-exit-code: the process ends with exit code 0 after a refusal
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

La prueba anterior unía la salida y los errores, así que no importaba dónde aparecía el mensaje, e ignoraba el valor que devolvía `main`.

El tercer defecto cambia `raise SystemExit(main())` por `main()`. La función sigue devolviendo 1, pero nadie pasa el número al sistema operativo, y el proceso termina con 0. Ninguna prueba que llame a `main` directamente puede ver esto.

## Probar una API pequeña

```python
# from practice/m05/api-tests/solution/test_refusals.py
def test_removal_above_the_stock_is_refused(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 11})
    assert response.status_code == 409
    assert response.json() == {"detail": "CAB-001 has 10 units, cannot remove 11"}


def test_zero_units_is_an_invalid_request(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 0})
    assert response.status_code == 422
```

```text
$ python practice/check.py m05/api-tests --solution
Tests that pass on the correct code: 2
caught  api-refusal-is-404: an order above the stock answers 404 instead of 409
caught  m05-api-hides-reason: the refusal does not say how many units there are
caught  api-accepts-zero: the API passes zero units on to the stock
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Con `!= 200`, los estados 404 y 409 parecían iguales. El mensaje del cuerpo es lo que dice a la persona cuántas unidades hay.

Con `api-accepts-zero`, la prueba falla con `ValueError: amount must be at least 1`, y no llega ninguna respuesta. La API dejó pasar el 0, la regla lo rechazó, y la aplicación no trata ese error. `TestClient` deja pasar la excepción hasta la prueba. Un cliente real recibiría un 500, como si el servidor se hubiera roto, cuando el error estaba en la petición.

## Contratos entre capas

Las pruebas no cambian. Esta es la fixture:

```python
# from practice/m05/contract-between-layers/solution/test_stock_contract.py
@pytest.fixture(params=["memory", "sqlite"])
def stock(request):
    if request.param == "memory":
        yield Stock()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteStock(connection)
```

Al principio, el archivo ahora también importa `sqlite3`, `closing` y `SqliteStock`.

```text
$ python practice/check.py m05/contract-between-layers --solution
Tests that pass on the correct code: 6
caught  add-replaces-product: adding a repeated SKU replaces the product
caught  database-products-unordered: products come in the order they were added
caught  database-saves-before-failing: a failed remove_all keeps the changes made before the error
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Tres pruebas se convirtieron en seis. `add-replaces-product` está en `Stock`, y los otros dos están en `SqliteStock`, así que una suite con uno solo de los lados no puede encontrarlos todos.

1. Sí. Quien usa un inventario puede esperar ese error de cualquiera de los dos.
2. No. Un `Stock` en memoria nunca prometió esto. Pertenece a las pruebas de la base.
3. No. La tabla es un detalle de `SqliteStock`. En los dos, el código ya rechaza una cantidad negativa en `Product`, y esa regla tiene sus propias pruebas.

## Pruebas de integración rápidas y fiables

```python
# practice/m05/reliable-integration/solution/test_alerts.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock

FRIDAY = date(2027, 1, 15)
SATURDAY = date(2027, 1, 16)


@pytest.fixture
def history():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteHistory(connection)


@pytest.fixture
def stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


@pytest.fixture
def messages():
    return []


@pytest.fixture
def send(messages):
    return lambda subject, text: messages.append((subject, text))


def test_alert_is_not_repeated_on_the_same_day(stock, history, send, messages):
    assert notify(stock, send, history, FRIDAY) == ["MOU-001"]
    assert notify(stock, send, history, FRIDAY) == []
    assert messages == [("Products to restock: 1", "MOU-001")]


def test_alert_is_sent_again_on_the_next_day(stock, history, send):
    notify(stock, send, history, FRIDAY)
    assert notify(stock, send, history, SATURDAY) == ["MOU-001"]
```

```text
$ python practice/check.py m05/reliable-integration --solution
Tests that pass on the correct code: 2
caught  alert-repeats: the same product is sent again on the same day
caught  history-ignores-day: an alert counts for every day
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

- Red: `send` pone el mensaje en una lista.
- Reloj: `FRIDAY` y `SATURDAY` son fijas.
- Estado compartido: sin `scope="module"`, cada prueba tiene su propio historial. Por eso la primera prueba hace ahora las dos llamadas. Antes, la segunda prueba dependía de lo que la primera había registrado.

`daily_alert` pregunta la fecha al reloj, y el reloj solo da el día de hoy. Para ver el día siguiente, la prueba tendría que esperarlo, o reemplazar un nombre dentro del módulo, como en M04. Con `notify`, el día es solo un argumento.

Una buena respuesta conserva `SqliteHistory`. Con un fake en su lugar, la suite no encontraría `history-ignores-day`, porque ese defecto está en el SQL.

[Volver a la guía](../../../docs/localized/README.es.md)
