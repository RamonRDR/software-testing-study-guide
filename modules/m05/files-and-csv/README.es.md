# Archivos e importación de CSV

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Probar un importador con archivos válidos, malformados y parcialmente válidos

## Prerrequisitos

[Elegir el nivel de la prueba](../choosing-the-level/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Un archivo CSV es un archivo de texto con un registro por línea y comas entre los valores. La gente lo edita a mano y en hojas de cálculo, así que un importador recibe archivos con errores. Hay tres tipos de archivo que probar:

- Válido: cada fila se convierte en un producto.
- Malformado: el archivo entero no tiene sentido, por ejemplo porque falta una columna. El importador lo rechaza con un error.
- Parcialmente válido: algunas filas están bien y otras no. Este tipo es fácil de olvidar en las pruebas.

Para un archivo parcialmente válido, el importador necesita una decisión. En Stockroom, `read_products(path)` conserva las filas buenas e informa de las otras. Devuelve un objeto con dos listas: `products` y `problems`, esta con la línea y el motivo de cada fila mala. Una prueba tiene que mirar las dos. Si una fila buena desaparece sin un problema en la lista, nadie lo sabrá.

## Ejemplos

Cada prueba escribe su propio archivo, y así quien lee ve juntos el contenido y el resultado esperado:

```python
# practice/m05/files-and-csv/example/test_import.py
import pytest

from stockroom.importer import read_products
from stockroom.rules import Product

HEADER = "sku,name,quantity,reorder_point\n"


@pytest.fixture
def csv_file(tmp_path):
    return tmp_path / "products.csv"


def test_valid_file(csv_file):
    csv_file.write_text(HEADER + "CAB-001,USB cable,10,4\n", encoding="utf-8")
    result = read_products(csv_file)
    assert result.products == [Product("CAB-001", "USB cable", quantity=10, reorder_point=4)]
    assert result.problems == []


def test_file_with_missing_columns_is_refused(csv_file):
    csv_file.write_text("sku,name\nCAB-001,USB cable\n", encoding="utf-8")
    with pytest.raises(ValueError, match="products.csv must have the columns"):
        read_products(csv_file)


def test_row_with_a_bad_quantity_is_reported(csv_file):
    csv_file.write_text(HEADER + "MOU-001,Mouse,three,5\n", encoding="utf-8")
    result = read_products(csv_file)
    assert result.products == []
    assert result.problems == ["line 2: quantity must be a whole number"]
```

```bash
python -m pytest -q practice/m05/files-and-csv/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m05/files-and-csv/example
...                                                                      [100%]
3 passed in 0.02s
```

En la última prueba, el problema está en la línea 2, porque la línea 1 es el encabezado. El número forma parte del resultado: una persona lo usa para encontrar y corregir la fila.

## Errores comunes

Guardar el archivo de prueba en una carpeta lejos de la prueba: quien lee tiene que abrir dos archivos para entender un caso. Comprobar solo cuántos productos entraron: eso no dice cuáles. Usar una única fila mala, al final del archivo: la prueba no muestra qué ocurre con las filas posteriores. Olvidar el encabezado al escribir el archivo: el importador rechaza el archivo entero, por un motivo que no es el que se prueba.

## Seguridad

Nunca uses como ejemplo un archivo real de una empresa o de clientes. Escribe unas pocas filas inventadas que muestren el mismo problema.

## Actividad guiada

Esta prueba ya tiene un archivo parcialmente válido:

```python
# practice/m05/files-and-csv/start/test_partial_file.py
from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


def test_bad_row_is_reported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(
        HEADER
        + "CAB-001,USB cable,10,4\n"
        + "MOU-001,Mouse,three,5\n",
        encoding="utf-8")
    result = read_products(path)
    assert len(result.products) == 1
    assert len(result.problems) == 1
```

Aun así, el verificador planta tres defectos, y la prueba no encuentra ninguno:

```bash
python practice/check.py m05/files-and-csv
```

Cambia el archivo y el resultado esperado hasta encontrar los tres. Piensa en dónde debe estar la fila mala, en qué necesita leer la persona que recibe el problema y en qué debe ocurrir cuando un SKU aparece dos veces en el archivo. Compara con la [respuesta](../answers/README.es.md#archivos-e-importación-de-csv).

## Resumen

Prueba un importador con un archivo válido, uno malformado y uno parcialmente válido. En el último, pon las filas malas entre filas buenas y compara tanto lo que entró como lo que se informó.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Elegir el nivel de la prueba](../choosing-the-level/README.es.md) · [Siguiente: Una base SQLite aislada](../sqlite-isolation/README.es.md)
