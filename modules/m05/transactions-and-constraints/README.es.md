# Transacciones y restricciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Verificar que una operación fallida se revierte y que las restricciones rechazan datos incorrectos

## Prerrequisitos

[Una base SQLite aislada](../sqlite-isolation/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`. También necesitas SQL básico: `SELECT`, `INSERT` y `UPDATE`.

## Conceptos

Una base de datos ofrece dos protecciones que una lista en memoria no tiene.

Una transacción es un grupo de cambios que se guarda completo o no se guarda. En `sqlite3`, `with connection:` guarda los cambios cuando el bloque termina bien, lo que se llama commit. Cuando un error sale del bloque, los deshace, lo que se llama rollback.

Una restricción (constraint) es una regla escrita en la propia tabla. La base la aplica a cualquier programa, incluso a uno que no use nuestro código Python:

```python
# from stockroom/database.py
CREATE TABLE IF NOT EXISTS products (
    sku TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity >= 0),
    reorder_point INTEGER NOT NULL CHECK (reorder_point >= 0)
);
```

`PRIMARY KEY` rechaza un SKU repetido, `NOT NULL` rechaza un nombre ausente, y `CHECK` rechaza un número negativo. El error es `sqlite3.IntegrityError`.

Cada protección necesita una prueba que llegue de verdad hasta ella. Para probar un rollback, algo tiene que haber cambiado antes del error. Para probar una restricción, el valor incorrecto tiene que llegar a la tabla, sin que el código Python lo detenga antes.

## Ejemplos

Estas pruebas escriben SQL directamente en la conexión. Aquí basta una conexión, así que la base puede quedarse en memoria:

```python
# practice/m05/transactions-and-constraints/example/test_protections.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import Product


@pytest.fixture
def connection():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield connection


@pytest.fixture
def stock(connection):
    stock = SqliteStock(connection)
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    return stock


def test_an_error_undoes_the_whole_transaction(stock, connection):
    with pytest.raises(sqlite3.IntegrityError, match="UNIQUE constraint failed"):
        with connection:
            connection.execute("UPDATE products SET quantity = 7 WHERE sku = 'CAB-001'")
            connection.execute("INSERT INTO products VALUES ('MOU-001', 'Other', 1, 1)")
    assert stock.get("CAB-001").quantity == 10


def test_the_table_refuses_a_product_without_a_name(stock, connection):
    with pytest.raises(sqlite3.IntegrityError, match="NOT NULL constraint failed"):
        connection.execute("INSERT INTO products VALUES ('KEY-001', NULL, 1, 2)")
```

```bash
python -m pytest -q practice/m05/transactions-and-constraints/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m05/transactions-and-constraints/example
..                                                                       [100%]
2 passed in 0.02s
```

En la primera prueba, la cantidad ya había cambiado a 7 cuando falló el segundo comando. Como los dos estaban en la misma transacción, la cantidad vuelve a ser 10.

## Errores comunes

Probar el rollback con una operación que falla en su primer paso: no había nada que deshacer, y la prueba pasa incluso sin transacción. Probar una restricción a través de `Product`: el código Python rechaza antes el valor, con `ValueError`, y la tabla nunca interviene. Esperar solo `sqlite3.IntegrityError`: el tipo es el mismo para todas las restricciones, así que comprueba también el mensaje. Poner el `assert` final dentro del bloque `pytest.raises`: después del error, no se ejecuta.

## Seguridad

Nunca quites una restricción de una tabla real para que pase una prueba o una importación. Las filas que rechaza muestran un problema que ya existe.

## Actividad guiada

`SqliteStock.remove_all` retira unidades de varios productos, de todos o de ninguno. Aquí, a diferencia de `Stock`, cada producto se cambia en la tabla antes de comprobar el siguiente:

```python
# from stockroom/database.py
    def remove_all(self, amounts):
        """Take units from several products, all of them or none.

        amounts maps each SKU to the units to take. An error inside the
        with block undoes every change made in it.
        """
        with self._connection:
            for sku, amount in amounts.items():
                self._save(rules.remove(self.get(sku), amount))
```

La carpeta start tiene las mismas fixtures del ejemplo y estas pruebas:

```python
# from practice/m05/transactions-and-constraints/start/test_refusals.py
def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove("MOU-001", 4)
    assert [product.quantity for product in stock.products()] == [10, 3]


def test_negative_quantity_is_refused(stock):
    with pytest.raises(ValueError):
        stock.add(Product("KEY-001", "Keyboard", quantity=-1, reorder_point=2))
```

Sus nombres prometen las dos protecciones, pero el verificador muestra que ninguna se prueba:

```bash
python practice/check.py m05/transactions-and-constraints
```

Para cada prueba, averigua por qué nunca llega a la protección y corrígela. Compara con la [respuesta](../answers/README.es.md#transacciones-y-restricciones).

## Resumen

Una transacción guarda todo o nada, y una restricción protege la tabla de cualquier programa. Prueba la primera con un error después de un cambio, y la segunda con un valor incorrecto enviado directamente a la tabla.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Una base SQLite aislada](../sqlite-isolation/README.es.md) · [Siguiente: Probar una línea de comandos](../command-line-tests/README.es.md)
