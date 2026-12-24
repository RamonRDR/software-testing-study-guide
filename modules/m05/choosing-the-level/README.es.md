# Elegir el nivel de la prueba

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir entre prueba unitaria y de integración por el riesgo que cubre cada una

## Prerrequisitos

[Cuando hay demasiados mocks](../../../modules/m04/too-many-mocks/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`. El entorno de M00 ya tiene todo para este módulo. Incluye FastAPI, que solo usa la lección sobre APIs.

## Conceptos

Una prueba unitaria comprueba una regla sola, en memoria. Una prueba de integración comprueba que dos o más partes funcionan juntas: el código y un archivo, el código y una base de datos, un comando y las reglas que tiene detrás.

Ninguna es mejor. Cada una cubre un riesgo distinto. Antes de escribir la prueba, completa esta frase: "Temo que...".

- "...la regla dé la respuesta equivocada para 4 unidades." El riesgo está en una regla. Escribe una prueba unitaria: es rápida, y su fallo señala un solo lugar.
- "...las unidades recibidas no estén mañana en la base." El riesgo está en la conexión entre el código y la base. Solo una prueba de integración puede verlo, porque la regla puede estar bien y el resultado perderse de todos modos.

Prueba los muchos casos de una regla en el nivel unitario. En el nivel de integración, escribe pocas pruebas, para lo que solo existe cuando las partes se encuentran.

## Ejemplos

Una prueba de cada nivel:

```python
# practice/m05/choosing-the-level/example/test_levels.py
import sqlite3
from contextlib import closing

from stockroom.database import SqliteStock
from stockroom.rules import Product, needs_restock


def test_product_at_its_reorder_point_needs_restock():
    assert needs_restock(Product("CAB-001", "USB cable", quantity=4, reorder_point=4))


def test_received_units_are_still_there_after_reopening(tmp_path):
    path = tmp_path / "stock.db"
    with closing(sqlite3.connect(path)) as connection:
        stock = SqliteStock(connection)
        stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
        stock.receive("CAB-001", 5)

    with closing(sqlite3.connect(path)) as connection:
        assert SqliteStock(connection).get("CAB-001").quantity == 15
```

`SqliteStock` tiene los mismos métodos que `Stock`, pero guarda los productos en una base SQLite, que es un único archivo. `closing` cierra la conexión al final del bloque. La lección sobre SQLite explica los dos en detalle. Aquí, fíjate solo en que la prueba abre el archivo una segunda vez, como haría el programa al día siguiente.

Los otros dos comandos plantan un defecto: `SqliteStock.receive` deja de guardar las unidades. El primero ejecuta las pruebas de las reglas, y el segundo, las de la línea de comandos, donde cada comando vuelve a abrir la base:

```bash
python -m pytest -q practice/m05/choosing-the-level/example
python practice/check.py tests/test_rules.py --show database-does-not-save-receive
python practice/check.py tests/test_cli.py --show database-does-not-save-receive
```

## Resultados esperados

```text
$ python -m pytest -q practice/m05/choosing-the-level/example
..                                                                       [100%]
2 passed in 0.03s
```

Las pruebas de las reglas no ven el defecto. Tienen razón: la regla sigue funcionando.

```text
$ python practice/check.py tests/test_rules.py --show database-does-not-save-receive
............................                                             [100%]
28 passed in 0.03s
```

Las pruebas de la línea de comandos sí lo ven. Las unidades recibidas se perdieron, así que el comando que retira 15 unidades es rechazado:

```text
$ python practice/check.py tests/test_cli.py --show database-does-not-save-receive
..F......                                                                [100%]
=================================== FAILURES ===================================
___________________________ test_receive_and_remove ____________________________
suite/test_cli.py:44: in test_receive_and_remove
    assert run("remove", "CAB-001", "15") == (0, "CAB-001 now has 0 units\n", "")
E   AssertionError: assert (1, '', 'erro... remove 15\n') == (0, 'CAB-001 ... units\n', '')
E     
E     At index 0 diff: 1 != 0
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED suite/test_cli.py::test_receive_and_remove - AssertionError: assert (1...
1 failed, 8 passed in 0.09s
```

Fíjate también en el costo. La primera suite dice que la culpa no es de una regla. La segunda dice que algo está mal, pero el mensaje habla del código de salida de `remove`, y la causa está en `receive`.

## Errores comunes

Repetir todos los casos de una regla pasando por la base: la suite se vuelve lenta y no encuentra nada nuevo. Cambiar la base por un doble en una prueba sobre guardar: el doble elimina justo el riesgo que querías cubrir. Elegir el nivel por la carpeta o por costumbre: elígelo por la frase sobre el riesgo.

## Seguridad

Una prueba de integración toca algo real. Usa solo archivos y bases que la propia prueba creó, nunca una copia de datos reales.

## Actividad guiada

Parte 1. Para cada defecto plantado, anota tu predicción antes de ejecutar nada: ¿qué suite lo encuentra, `tests/test_rules.py`, `tests/test_database.py` o las dos?

1. `restock-ignores-reorder-point`: un producto en su punto de reposición no necesita reposición.
2. `remove-rejects-last-unit`: `remove` se niega a vaciar las existencias.
3. `database-products-unordered`: la base devuelve los productos en el orden en que se añadieron.

Después compruébalo. Estos son los comandos para el primer defecto; cambia el nombre para los otros:

```bash
python practice/check.py tests/test_rules.py --show restock-ignores-reorder-point
python practice/check.py tests/test_database.py --show restock-ignores-reorder-point
```

En el defecto que encuentran las dos suites, ¿qué informe te lleva más rápido a la causa?

Parte 2. Elige el nivel para cada riesgo y di por qué:

1. Un precio con descuento se redondea mal.
2. Un nombre de producto con acento vuelve distinto del archivo.
3. El programa lee una columna del archivo CSV como si fuera otra.

Compara con la [respuesta](../answers/README.es.md#elegir-el-nivel-de-la-prueba).

## Resumen

Primero ponle nombre al riesgo. Si está dentro de una regla, escribe una prueba unitaria. Si solo existe cuando dos partes se encuentran, escribe una prueba de integración, y mantén pocas de ellas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Archivos e importación de CSV](../files-and-csv/README.es.md)
