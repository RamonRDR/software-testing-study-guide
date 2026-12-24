# Una base SQLite aislada

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Dar a cada prueba su propia base SQLite, con esquema y datos conocidos

## Prerrequisitos

[Archivos e importación de CSV](../files-and-csv/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`. También necesitas SQL básico: `SELECT`, `INSERT` y `UPDATE`.

## Conceptos

SQLite guarda una base de datos entera en un archivo, y Python la usa sin instalar nada, con el módulo `sqlite3`. Una conexión es una conversación abierta con esa base.

Da a cada prueba su propia base, con dos cosas conocidas de antemano:

- El esquema, que es la definición de las tablas. `SqliteStock(connection)` crea las tablas que faltan. Deja que lo haga también en las pruebas. Una copia del esquema en la prueba acabaría siendo distinta del real.
- Los datos. La fixture añade unos pocos productos, y no hay nada más.

Con `tmp_path`, la base es un archivo nuevo para cada prueba. También existe el nombre especial `":memory:"`, que crea una base en memoria que desaparece cuando se cierra la conexión. Es práctico, pero cada conexión a `":memory:"` recibe una base distinta.

Esa diferencia importa. Una conexión ve sus propios cambios incluso antes de que se guarden. Para saber si algo se guardó de verdad, abre una segunda conexión al mismo archivo.

## Ejemplos

La fixture `path` da el archivo, `connection` lo abre y lo cierra, y `stock` pone los datos. La primera prueba cambia una cantidad sin guardar y después la mira desde los dos lados:

```python
# practice/m05/sqlite-isolation/example/test_own_database.py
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


def test_a_change_that_was_not_saved_is_invisible_to_others(stock, connection, path):
    connection.execute("UPDATE products SET quantity = 15 WHERE sku = 'CAB-001'")
    assert stock.get("CAB-001").quantity == 15
    with closing(sqlite3.connect(path)) as other:
        assert SqliteStock(other).get("CAB-001").quantity == 10


def test_the_next_test_has_the_original_data(stock):
    assert stock.get("CAB-001").quantity == 10
```

```bash
python -m pytest -q practice/m05/sqlite-isolation/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m05/sqlite-isolation/example
..                                                                       [100%]
2 passed in 0.03s
```

La conexión que hizo el cambio lee 15. La otra, en el mismo archivo, todavía lee 10. Una prueba que solo preguntara a la primera conexión diría que todo se guardó.

La segunda prueba empieza otra vez con 10, en un archivo nuevo.

## Errores comunes

Creer que `with sqlite3.connect(path) as connection` cierra la conexión: guarda o deshace los cambios, pero deja la conexión abierta. Usa `closing`. En Windows, un archivo abierto no se puede borrar. Usar `":memory:"` para probar si los datos se guardaron: una segunda conexión vería una base vacía. "ScopeMismatch" con `tmp_path`: tiene alcance `function`, así que una fixture que la usa no puede tener uno mayor.

## Seguridad

La ruta de la base debe venir siempre de la fixture. Nunca la leas, en una prueba, de la configuración del programa: un día podría apuntar a la base real.

## Actividad guiada

Estas dos pruebas pasan, pero comparten una base en memoria:

```python
# practice/m05/sqlite-isolation/start/test_database.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import Product


@pytest.fixture(scope="module")
def connection():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield connection


@pytest.fixture(scope="module")
def stock(connection):
    stock = SqliteStock(connection)
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    return stock


def test_products_are_in_sku_order(stock):
    assert [product.quantity for product in stock.products()] == [10, 3]


def test_receive_adds_units(stock):
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15
```

Ejecuta el verificador, que aquí también ejecuta las pruebas en orden inverso:

```bash
python practice/check.py m05/sqlite-isolation
```

Primero, da a cada prueba su propia base y ejecuta de nuevo el verificador. Un defecto sigue sin encontrarse: las unidades recibidas no se guardan. ¿Por qué la prueba no lo ve, si lee la cantidad después de `receive`? Cambia lo necesario para encontrarlo. Compara con la [respuesta](../answers/README.es.md#una-base-sqlite-aislada).

## Resumen

Cada prueba crea su base, con el esquema real y unos pocos productos conocidos, y la cierra al final. Para demostrar que algo se guardó, léelo con otra conexión.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Archivos e importación de CSV](../files-and-csv/README.es.md) · [Siguiente: Transacciones y restricciones](../transactions-and-constraints/README.es.md)
