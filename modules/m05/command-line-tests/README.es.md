# Probar una línea de comandos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comprobar la salida, el flujo de error y el código de salida de un comando

## Prerrequisitos

[Transacciones y restricciones](../transactions-and-constraints/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Un comando da tres resultados, y otros programas dependen de cada uno de ellos:

- La salida, o stdout: el texto que se pidió. Puede guardarse en un archivo o pasarse a otro programa.
- El flujo de error, o stderr: mensajes sobre problemas, separados de la salida.
- El código de salida: un número, donde 0 significa éxito y cualquier otro significa que algo salió mal. Un script lee ese número, no el texto.

Una buena línea de comandos tiene poco código alrededor de una función. En Stockroom, `main(arguments)` recibe una lista de textos, imprime y devuelve el código de salida. Una prueba puede llamarla como a cualquier otra función. `capsys` es una fixture de pytest que captura lo que se imprime: `capsys.readouterr()` devuelve un objeto con `out` y `err`.

Una prueba en el mismo proceso es rápida, pero no pasa por el pequeño archivo que inicia el programa:

```python
# from stockroom/__main__.py
from stockroom.cli import main

raise SystemExit(main())
```

Para esa parte, basta una prueba que inicie un proceso de verdad.

## Ejemplos

El primer archivo llama a `main` directamente:

```python
# practice/m05/command-line-tests/example/test_in_process.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.cli import main
from stockroom.database import SqliteStock
from stockroom.rules import Product


@pytest.fixture
def db(tmp_path):
    path = str(tmp_path / "stock.db")
    with closing(sqlite3.connect(path)) as connection:
        SqliteStock(connection).add(
            Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    return path


def test_receive_shows_the_new_quantity(db, capsys):
    code = main(["--db", db, "receive", "CAB-001", "5"])
    captured = capsys.readouterr()
    assert captured.out == "CAB-001 now has 15 units\n"
    assert captured.err == ""
    assert code == 0
```

El segundo inicia un nuevo Python con `subprocess.run`. `sys.executable` es la ruta del Python que está ejecutando las pruebas, así que el nuevo proceso tiene los mismos paquetes. `python -m stockroom` encuentra el proyecto porque la terminal está en la carpeta `stockroom`:

```python
# practice/m05/command-line-tests/example/test_process.py
import subprocess
import sys


def test_list_of_an_empty_stock(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), "list"],
        capture_output=True, text=True, encoding="utf-8")
    assert (result.returncode, result.stdout, result.stderr) == (0, "", "")
```

```bash
python -m pytest -q practice/m05/command-line-tests/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m05/command-line-tests/example
..                                                                       [100%]
2 passed in 0.09s
```

La primera prueba compara los tres resultados por separado. En la segunda, `returncode` es el código de salida que recibió el sistema operativo.

## Errores comunes

Unir la salida y los errores en un solo texto: la prueba no nota que un mensaje va al lugar equivocado. Comprobar el mensaje y olvidar el código: un script continuaría como si nada hubiera pasado. Escribir `"python"` en lugar de `sys.executable`: puede ser otro Python, sin los paquetes. Llamar a `main` con argumentos que `argparse`, el módulo de Python que los lee, no acepta, como `many` en lugar de la cantidad: genera `SystemExit` con el código 2, así que usa `pytest.raises(SystemExit)`.

## Seguridad

Pasa el comando como una lista, como en el ejemplo, y no como un solo texto para un shell. Da siempre a `--db` una ruta dentro de `tmp_path`, para que una prueba nunca cambie tu inventario.

## Actividad guiada

Esta prueba comprueba un comando rechazado:

```python
# practice/m05/command-line-tests/start/test_refused_command.py
from stockroom.cli import main


def test_unknown_product_is_refused(tmp_path, capsys):
    main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"])
    captured = capsys.readouterr()
    assert "KEY-001 is not in the stock" in captured.out + captured.err
```

Ejecuta el verificador:

```bash
python practice/check.py m05/command-line-tests
```

Los dos primeros defectos están en `main`: el error va a la salida, y el código es 0. Corrige la prueba para encontrar los dos. El tercero está en el archivo que inicia el programa, y `main` sigue devolviendo el número correcto. Añade una segunda prueba para encontrarlo. Compara con la [respuesta](../answers/README.es.md#probar-una-línea-de-comandos).

## Resumen

Comprueba la salida, el flujo de error y el código de salida, cada uno por separado. Llama a `main` en casi todos los casos, e inicia un proceso de verdad una vez, para probar el inicio del programa.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Transacciones y restricciones](../transactions-and-constraints/README.es.md) · [Siguiente: Probar una API pequeña](../api-tests/README.es.md)
