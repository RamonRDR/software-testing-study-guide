# Leer un traceback

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Localizar el origen de un fallo en un traceback con varias llamadas y causas

## Prerrequisitos

[Pruebas de integración rápidas y fiables](../../../modules/m05/reliable-integration/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Un traceback es la lista de las llamadas que estaban abiertas cuando se generó una excepción. Cada paso muestra un archivo, el número de la línea y su código. El primer paso es tu prueba, el último es la línea que generó la excepción, y la línea con `E` dice qué ocurrió.

A veces hay dos excepciones, una después de otra. Esto ocurre cuando el código captura un error y se genera otro. Una frase entre ellas dice qué relación tienen:

- "The above exception was the direct cause of the following exception": el código escribió `raise ... from error`, para explicar el primer problema con mejores palabras.
- "During handling of the above exception, another exception occurred": el código que trataba el primer problema generó un error propio. Muchas veces es un segundo defecto.

En los dos casos, la primera excepción aparece arriba, a partir del `try` que la capturó, y no de tu prueba. La última línea cuenta lo que dijo el programa al final. El origen está encima de esa frase.

## Ejemplos

La versión anterior de un programa guardaba la cantidad como texto, `"10"`. Esta prueba carga un archivo así con `load`:

```python
# practice/m06/reading-tracebacks/example/test_old_file.py
import json

from stockroom.storage import load


def write_old_file(path):
    """Write the products as the previous version of the program did."""
    product = {"sku": "CAB-001", "name": "USB cable", "quantity": "10", "reorder_point": 4}
    path.write_text(json.dumps([product]), encoding="utf-8")


def test_a_file_of_the_previous_version_loads(tmp_path):
    path = tmp_path / "stock.json"
    write_old_file(path)
    assert load(path).get("CAB-001").quantity == 10
```

```bash
python -m pytest -q --tb=short practice/m06/reading-tracebacks/example
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m06/reading-tracebacks/example
F                                                                        [100%]
=================================== FAILURES ===================================
__________________ test_a_file_of_the_previous_version_loads ___________________
stockroom/storage.py:22: in load
    return Stock(Product(**item) for item in items)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
stockroom/stock.py:12: in __init__
    for product in products:
stockroom/storage.py:22: in <genexpr>
    return Stock(Product(**item) for item in items)
                 ^^^^^^^^^^^^^^^
stockroom/rules.py:26: in __post_init__
    _require_whole_number("quantity", self.quantity, minimum=0)
stockroom/rules.py:38: in _require_whole_number
    raise TypeError(f"{field} must be a whole number")
E   TypeError: quantity must be a whole number

The above exception was the direct cause of the following exception:
practice/m06/reading-tracebacks/example/test_old_file.py:16: in test_a_file_of_the_previous_version_loads
    assert load(path).get("CAB-001").quantity == 10
           ^^^^^^^^^^
stockroom/storage.py:24: in load
    raise ValueError(f"{path.name} is not a valid stock file") from error
E   ValueError: stock.json is not a valid stock file
=========================== short test summary info ============================
FAILED practice/m06/reading-tracebacks/example/test_old_file.py::test_a_file_of_the_previous_version_loads
1 failed in 0.03s
```

Léelo en tres movimientos:

1. **El final.** "stock.json is not a valid stock file". Es verdad, pero no dice qué está mal en el archivo.
2. **La frase del medio.** Es una causa directa, así que el motivo está arriba.
3. **El final de la parte de arriba.** "quantity must be a whole number", generada en `rules.py`, línea 38. El paso anterior muestra qué valor se estaba comprobando: `self.quantity`.

La línea que generó la excepción no siempre es la línea con el defecto. Aquí `rules.py` hace bien en rechazar un texto. El valor equivocado vino del archivo, que escribió `write_old_file`.

## Errores comunes

Leer solo la última línea y buscar el problema en `storage.py`. Cambiar la línea que generó la excepción solo porque el traceback la señala: primero pregunta de dónde vino el valor incorrecto. Esconder el motivo en tu propio código: una excepción nueva sin `from error` todavía muestra la primera, pero como un accidente durante el tratamiento, y no como la causa.

## Seguridad

Un traceback puede mostrar valores y rutas de carpetas. Antes de pegar uno en un lugar público, léelo y quita datos de personas, contraseñas y nombres de tus carpetas.

## Actividad guiada

Este archivo escribe una línea para cada SKU de una lista, y su prueba falla:

```python
# practice/m06/reading-tracebacks/start/test_stock_lines.py
from stockroom.rules import Product
from stockroom.stock import Stock, UnknownProduct


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def read_skus(text):
    """Return the SKUs of a list separated by commas."""
    return text.split(",")


def stock_lines(stock, skus):
    """Return one line for each SKU, also for the unknown ones."""
    lines = []
    for sku in skus:
        try:
            lines.append(f"{sku}: {stock.get(sku).quantity} units")
        except UnknownProduct as error:
            lines.append("not found: " + error)
    return lines


def test_one_line_for_each_sku():
    skus = read_skus("CAB-001, MOU-001")
    assert stock_lines(make_stock(), skus) == ["CAB-001: 10 units", "MOU-001: 3 units"]
```

```bash
python -m pytest -q --tb=short practice/m06/reading-tracebacks/start
```

Antes de cambiar nada, responde con el traceback:

1. ¿Qué excepción vino primero, y en qué archivo se generó?
2. ¿Qué te dice la frase entre las dos excepciones?
3. Hay dos defectos. ¿En qué función está cada uno?

Después corrige los dos y escribe una prueba para un SKU que no está en el inventario. ¿Qué defecto seguiría escondido sin esa prueba nueva? Compara con la [respuesta](../answers/README.es.md#leer-un-traceback).

## Resumen

Empieza por el final para saber qué ocurrió y sube para encontrar dónde empezó. Cuando hay dos excepciones, el origen está en la primera.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Depurar con pdb](../debugging-with-pdb/README.es.md)
