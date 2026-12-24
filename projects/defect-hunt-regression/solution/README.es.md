# Defect Hunt & Regression: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

Tres informes describen defectos. El Informe 4 no: `needs_restock` dice "at or below its reorder point", es decir, en su punto de reposición o por debajo. Un ratón con 5 unidades y punto de reposición 5 está marcado a propósito.

Estas son las pruebas de regresión:

```python
# practice/m09/defect-hunt-regression/solution/test_reports.py
"""Regression tests for the reports of the week."""
import sqlite3
from contextlib import closing

import pytest

from stockroom.cli import main
from stockroom.database import SqliteStock
from stockroom.rules import Product

DELIVERY = """\
sku,name,quantity,reorder_point
CAB-001,USB cable,10,4
KEY-001,Keyboard,1,2
"""


@pytest.fixture
def run(tmp_path, capsys):
    """Run a command on one database. Return the code, the output and the errors."""
    def run(*arguments):
        code = main(["--db", str(tmp_path / "stock.db"), *arguments])
        return code, *capsys.readouterr()
    return run


@pytest.fixture
def import_text(run, tmp_path):
    """Write the text to a CSV file and import it."""
    def import_text(text):
        path = tmp_path / "delivery.csv"
        path.write_text(text, encoding="utf-8")
        return run("import", str(path))
    return import_text


def test_a_good_file_is_imported(import_text):
    assert import_text(DELIVERY) == (0, "2 products added\n", "")


def test_a_corrected_row_is_imported_after_the_wrong_one(import_text, run):
    header = "sku,name,quantity,reorder_point\n"
    code, output, errors = import_text(header + "KEY-001,Keyboard,x,2\nKEY-001,Keyboard,1,2\n")
    assert (code, output) == (1, "1 products added\n")
    assert errors == "line 2: quantity must be a whole number\n"
    assert run("list")[1] == "KEY-001      1  Keyboard  restock\n"


def test_a_removal_changes_only_its_sku_when_names_are_equal():
    black = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    white = Product("CAB-002", "USB cable", quantity=8, reorder_point=4)
    with closing(sqlite3.connect(":memory:")) as connection:
        stock = SqliteStock(connection)
        stock.add(black)
        stock.add(white)
        stock.remove("CAB-002", 1)
        assert stock.get("CAB-001") == black
        assert stock.get("CAB-002").quantity == 7


def test_a_known_sku_alone_gives_exit_code_1(import_text):
    import_text(DELIVERY)
    code, output, errors = import_text("sku,name,quantity,reorder_point\nCAB-001,USB cable,10,4\n")
    assert (code, output) == (1, "0 products added\n")
    assert errors == "CAB-001 is already in the stock\n"
```

**Informe 1.** El caso reducido tiene dos líneas, la errónea y la buena, con el mismo SKU. Cambiar el nombre o quitar el cable no influye. Sin la línea errónea, la buena entra. El código marcaba el SKU como visto antes de saber si la línea era buena. El módulo dice que las líneas buenas se conservan, así que solo una línea buena puede marcar su SKU. En `code/importer.py`:

```python
# from practice/m09/defect-hunt-regression/solution/code/importer.py
        for row in rows:
            try:
                product = _product(row)
                if product.sku in seen:
                    raise ValueError(f"{product.sku} appears more than once")
            except ValueError as error:
                problems.append(f"line {rows.line_num}: {error}")
            else:
                seen.add(product.sku)
                products.append(product)
```

**Informe 2.** El caso reducido tiene dos productos con el mismo nombre. El nombre más largo y el ratón son irrelevantes, y el día con mucha gente también. El cambio se guardaba por el nombre, pero solo el SKU identifica un producto. En `code/database.py`:

```python
# from practice/m09/defect-hunt-regression/solution/code/database.py
    def _save(self, product):
        self._connection.execute("UPDATE products SET quantity = ? WHERE sku = ?",
                                 (product.quantity, product.sku))
```

**Informe 3.** El caso reducido tiene un producto, importado dos veces. El código de salida solo miraba los problemas del archivo y olvidaba los que aparecen al añadir cada producto. La docstring dice que cualquier problema da el código de salida 1. La última línea de `code/cli.py`:

```python
# from practice/m09/defect-hunt-regression/solution/code/cli.py
    return 1 if problems else 0
```

Las demás líneas de los tres módulos no cambian.

**Respuesta al Informe 4**, por ejemplo: "La lista sigue la regla del proyecto: un producto necesita reposición cuando está en su punto de reposición o por debajo. Con 5 unidades todavía hay tiempo de comprar antes de que el estante quede vacío. Si quieres el aviso solo con 4 unidades, cambia el punto de reposición del ratón a 4. Si la regla debe cambiar para todos los productos, podemos hablarlo con el equipo."

## Resultado esperado

```text
$ python practice/check.py m09/defect-hunt-regression --solution
Acceptance tests that pass on your code: 5
Tests that pass on the correct code: 4
caught  m09-import-refuses-corrected-row: a good row is refused after a bad row with the same SKU
caught  m09-database-changes-same-name: a change reaches every product with the same name
caught  m09-import-hides-known-sku: a product that is already in the stock does not change the exit code
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Esta es la prueba del Informe 2 cuando su defecto vuelve:

```text
$ python practice/check.py m09/defect-hunt-regression --solution --show m09-database-changes-same-name
..F.                                                                     [100%]
=================================== FAILURES ===================================
___________ test_a_removal_changes_only_its_sku_when_names_are_equal ___________
suite/test_reports.py:58: in test_a_removal_changes_only_its_sku_when_names_are_equal
    assert stock.get("CAB-001") == black
E   AssertionError: assert Product(sku='...order_point=4) == Product(sku='...order_point=4)
E     
E     Omitting 3 identical items, use -vv to show
E     Differing attributes:
E     ['quantity']
E     
E     Drill down into differing attribute quantity:
E       quantity: 7 != 10
=========================== short test summary info ============================
FAILED suite/test_reports.py::test_a_removal_changes_only_its_sku_when_names_are_equal
1 failed, 3 passed in 0.04s
```

El mensaje muestra el cable negro con 7 unidades en vez de 10, como en el informe: un producto que nadie tocó.

## Decisiones

**Las pruebas usan el nivel en el que ocurrió el informe, salvo una.** Los Informes 1 y 3 tratan de un comando, de su salida y de su código de salida, así que sus pruebas llaman a `main`. Para el Informe 2, una prueba con `SqliteStock` es más corta, y el mensaje muestra los dos productos uno junto al otro. La misma prueba desde la línea de comandos también estaría bien.

**El caso del Informe 1 usa `x` en lugar de la celda vacía.** Cualquier cantidad no válida muestra el defecto. Una celda vacía, como en el informe, sirve igual. Lo que importa es que la línea se rechace por su propio motivo.

**Las pruebas comparan toda la salida de errores.** Solo con el código de salida, la prueba del Informe 1 pasaría incluso con el defecto, porque el archivo tiene una línea errónea en los dos casos.

**Descartado: quitar la comprobación de SKU repetidos.** El Informe 1 desaparecería, y dos líneas buenas con el mismo SKU entrarían en silencio. La prueba de aceptación tiene una tercera línea por este motivo.

**Descartado: una condición para productos con nombres iguales.** Trataría el ejemplo y conservaría la causa, que es identificar un producto por algo que puede repetirse.

## Extensiones

1. En el Informe 1, una suite con una línea buena repetida y con una línea errónea de otro SKU, pero nunca con las dos cosas en el mismo SKU. En el Informe 2, una suite en la que todos los productos tienen nombres distintos, lo que parece natural y esconde el defecto. En el Informe 3, una suite con los dos tipos de problema en la misma importación, de modo que un tipo oculta el otro. En los tres, cada condición se prueba, y falta la combinación o el caso separado.
2. En este código, `receive` y `remove` guardan con la misma función, así que una prueba ya falla si el defecto vuelve. Una segunda aportaría poco ahora. Si alguien separa después las dos operaciones, aportaría protección. Las dos decisiones son buenas cuando el motivo está escrito. Las pruebas de aceptación comprueban ambas, porque no pueden saber cómo escribiste tu código.
3. Primero, la decisión por escrito, con quién la pidió. Después la prueba del límite, actualizada a la nueva regla y vista fallar. Después `needs_restock` y su docstring. Después los otros lugares que repiten la regla con palabras, como la documentación, y `label`, que compara los números por su cuenta y se quedaría con la regla antigua.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
