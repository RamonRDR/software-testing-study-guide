# Cobertura de líneas y ramas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Medir la cobertura de líneas y ramas y leer las partes que faltan

## Prerrequisitos

[Encontrar el commit con git bisect](../../../modules/m06/bisecting-history/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

La cobertura dice qué partes del código se ejecutaron durante las pruebas. Sirve sobre todo para una pregunta: ¿qué no ejecutó ninguna prueba?

Hay dos medidas:

- **Cobertura de líneas** marca cada línea ejecutada.
- **Cobertura de ramas** mira también las salidas de cada decisión. Un `if` tiene dos: la condición es verdadera o es falsa. Una rama es una de esas salidas.

La diferencia aparece en un `if` sin `else`. Cuando la condición es verdadera, se ejecutan todas las líneas, y la cobertura de líneas queda satisfecha. Nadie probó la otra salida, en la que el código se salta el `if`.

La guía usa `pytest-cov`, que ya está en tu entorno. `--cov` indica el módulo que se mide y `--cov-branch` añade las ramas.

## Ejemplos

`label` escribe el texto de una etiqueta de estante. Corta los nombres largos y marca las existencias bajas:

```python
# from stockroom/labels.py
def label(p, w=20, f=0):
    s = p.name.strip().upper()
    if len(s) > w:
        s = s[:w - 1] + "."
    if f == 1:
        s = s + " x" + str(p.quantity)
    else:
        if p.quantity == 0:
            s = "OUT " + s
        elif p.quantity <= p.reorder_point:
            s = "* " + s
    return p.sku[4:] + " " + s
```

Estas tres pruebas ejecutan todas sus líneas:

```python
# practice/m07/line-and-branch-coverage/example/test_labels.py
from stockroom.labels import label
from stockroom.rules import Product


def cable(quantity):
    return Product("CAB-001", "USB cable with two metres", quantity=quantity, reorder_point=4)


def test_box_label_shows_the_units():
    assert label(cable(10), f=1) == "001 USB CABLE WITH TWO . x10"


def test_empty_shelf_is_marked():
    assert label(cable(0)) == "001 OUT USB CABLE WITH TWO ."


def test_low_stock_is_marked():
    assert label(cable(4)) == "001 * USB CABLE WITH TWO ."
```

El primer comando mide y guarda el resultado en un archivo. El segundo lo muestra. `--cov-report=`, sin nada después, evita que el primero muestre su propia tabla:

```bash
python -m pytest -q --cov=stockroom.labels --cov-branch --cov-report= practice/m07/line-and-branch-coverage/example/test_labels.py
python -m coverage report --show-missing
```

## Resultados esperados

```text
$ python -m pytest -q --cov=stockroom.labels --cov-branch --cov-report= practice/m07/line-and-branch-coverage/example/test_labels.py
...                                                                      [100%]
3 passed in 0.05s
```

```text
$ python -m coverage report --show-missing
Name                  Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------------------
stockroom/labels.py      11      0      8      2    89%   6->8, 13->15
-----------------------------------------------------------------
TOTAL                    11      0      8      2    89%
```

`Stmts` cuenta las líneas de código, y `Miss`, las que no se ejecutaron: ninguna. `Branch` cuenta las salidas de los cuatro `if`, y `BrPart`, las decisiones que solo fueron hacia un lado. Aquí son dos, y `Missing` dice cuáles:

- `6->8`: el código nunca fue de la línea 6 directamente a la línea 8. Ningún nombre era lo bastante corto para quedar entero.
- `13->15`: el código nunca fue de la línea 13 directamente a la línea 15. Ningún producto tenía existencias suficientes.

La etiqueta más común, un nombre corto con existencias suficientes, nunca se probó. Si alguien cambiara ese `elif` por `else`, todo producto con existencias quedaría marcado con existencias bajas, y las tres pruebas seguirían pasando. Una sola prueba cubre las dos salidas:

```python
# practice/m07/line-and-branch-coverage/example/test_plain_label.py
from stockroom.labels import label
from stockroom.rules import Product


def test_short_name_with_enough_stock_has_no_mark():
    mouse = Product("MOU-001", "Mouse", quantity=9, reorder_point=5)
    assert label(mouse) == "001 MOUSE"
```

```bash
python -m pytest -q --cov=stockroom.labels --cov-branch --cov-report= practice/m07/line-and-branch-coverage/example
python -m coverage report --show-missing
```

```text
$ python -m pytest -q --cov=stockroom.labels --cov-branch --cov-report= practice/m07/line-and-branch-coverage/example
....                                                                     [100%]
4 passed in 0.04s
```

```text
$ python -m coverage report --show-missing
Name                  Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------------------
stockroom/labels.py      11      0      8      0   100%
-----------------------------------------------------------------
TOTAL                    11      0      8      0   100%
```

## Errores comunes

Leer solo el porcentaje: 89% no dice qué falta, y la última columna sí. Medir sin `--cov-branch` y concluir que no falta nada: aquí la tabla mostraría 100%. Escribir una prueba que solo llama a la función para pintar una línea: también necesita un `assert` sobre el resultado. Confundir `22` con `13->15`: el primero es una línea que no se ejecutó, y el segundo es una salida que nadie usó.

## Seguridad

El resultado queda en un archivo llamado `.coverage`, en la carpeta donde ejecutas el comando. Aquí Git lo ignora, y puedes borrarlo. Los informes muestran los nombres de tus archivos, así que piénsalo antes de publicar el de un proyecto privado.

## Actividad guiada

La suite de `practice/m07/line-and-branch-coverage/start` prueba el importador de archivos CSV con dos casos:

```python
# from practice/m07/line-and-branch-coverage/start/test_importer.py
def test_good_row_is_imported(read):
    result = read(HEADER + "CAB-001,USB cable,10,4\n")
    assert [product.sku for product in result.products] == ["CAB-001"]


def test_quantity_must_be_a_whole_number(read):
    result = read(HEADER + "CAB-001,USB cable,ten,4\n")
    assert result.problems == ["line 2: quantity must be a whole number"]
```

Mide la cobertura:

```bash
python -m pytest -q --cov=stockroom.importer --cov-branch --cov-report= practice/m07/line-and-branch-coverage/start
python -m coverage report --show-missing
```

Abre `stockroom/importer.py` en cada número de la última columna. Antes de escribir ninguna prueba, anota qué contenido del archivo llegaría a esa línea. Después añade una prueba para cada una, con un `assert` sobre el mensaje, y termina cuando el verificador encuentre los tres defectos:

```bash
python practice/check.py m07/line-and-branch-coverage
```

En el día a día, `--cov-report=term-missing` muestra la misma tabla al final del comando de pytest, debajo de una línea con tu sistema y la versión de Python. Compara con la [respuesta](../answers/README.es.md#cobertura-de-líneas-y-ramas).

## Resumen

Mide con las ramas, ve directamente a la columna de lo que falta y pregunta qué entrada llegaría ahí. Una línea o una salida que nunca se ejecutó es una regla que nadie probó.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Lo que la cobertura no demuestra](../what-coverage-misses/README.es.md)
