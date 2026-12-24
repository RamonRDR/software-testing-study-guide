# Opciones de cobertura

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Opciones que muestran qué código ejecutaron las pruebas. La cobertura encuentra código que ninguna prueba toca, pero no demuestra que se comprueben los resultados.

## `--cov`

**Finalidad:** Mide el código de un paquete o módulo mientras se ejecutan las pruebas. Escribe el nombre de importación, como `stockroom.purchasing`. La ruta de un archivo no recoge ningún dato.

**Firma:** `--cov=SOURCE`

**Ejemplo:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing practice/m10/coverage-options
def test_full_boxes():
    assert boxes_to_order(MOUSE, target=15, box=6) == 2
```

**Lección:** [Cobertura de líneas y ramas](../../modules/m07/line-and-branch-coverage/README.es.md)

## `--cov-branch`

**Finalidad:** Cuenta también las dos salidas de cada decisión. Sin esta opción, un `if` sin `else` cuenta como cubierto aunque su condición sea siempre verdadera en las pruebas.

**Firma:** `--cov-branch`

**Ejemplo:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing --cov-branch practice/m10/coverage-options
def test_the_last_box_is_not_full():
    assert boxes_to_order(MOUSE, target=16, box=6) == 3
```

**Lección:** [Cobertura de líneas y ramas](../../modules/m07/line-and-branch-coverage/README.es.md)

## `--cov-report`

**Finalidad:** Elige el informe. `term-missing` añade los números de las líneas que ninguna prueba ejecutó, que es lo que necesitas para actuar. Un valor vacío no muestra ningún informe.

**Firma:** `--cov-report=TYPE`, `TYPE`: `term`, `term-missing`, `html`, `xml`, `json`, ...

**Ejemplo:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing --cov-report=term-missing tests/test_purchasing.py
```

**Lección:** [Cobertura de líneas y ramas](../../modules/m07/line-and-branch-coverage/README.es.md)

## `--cov-append`

**Finalidad:** Suma los datos de esta ejecución a los de la anterior. Sin esta opción, cada ejecución empieza de cero. Los datos antiguos pueden hacer que un código sin pruebas parezca cubierto.

**Firma:** `--cov-append`

**Ejemplo:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing --cov-report= practice/m10/coverage-options
# python -m pytest -q --cov=stockroom.purchasing --cov-append tests/test_purchasing.py
```

**Lección:** [Cobertura de líneas y ramas](../../modules/m07/line-and-branch-coverage/README.es.md)

## `--cov-fail-under`

**Finalidad:** Hace fallar la ejecución cuando el total queda por debajo del número. Úsalo para notar una caída, no como meta: las pruebas sin un `assert` útil también suben el número.

**Firma:** `--cov-fail-under=MIN`

**Ejemplo:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing --cov-fail-under=90 tests/test_purchasing.py
```

**Lección:** [Lo que la cobertura no demuestra](../../modules/m07/what-coverage-misses/README.es.md), [Evaluar la salud de una suite](../../modules/m07/suite-health/README.es.md)

## `--no-cov`

**Finalidad:** Desactiva la medición en una ejecución, por ejemplo cuando `addopts` siempre la pide y quieres usar el depurador.

**Firma:** `--no-cov`

**Ejemplo:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing --no-cov tests/test_purchasing.py
```

**Lección:** [Cobertura de líneas y ramas](../../modules/m07/line-and-branch-coverage/README.es.md), [Depurar con pdb](../../modules/m06/debugging-with-pdb/README.es.md)

## `coverage report`

**Finalidad:** Muestra otra vez la tabla con los últimos datos, sin ejecutar las pruebas. Si cambiaste el código después de la ejecución, los números de las líneas pueden ser incorrectos.

**Firma:** `python -m coverage report [options] [modules]`

**Ejemplo:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m coverage report --show-missing --include=stockroom/purchasing.py
```

**Lección:** [Cobertura de líneas y ramas](../../modules/m07/line-and-branch-coverage/README.es.md)

## Ejecutar los ejemplos

Las pruebas de esta página dejan fuera dos líneas de `purchasing.py`: el rechazo de una cantidad deseada demasiado baja, en la línea 13, y el producto que no necesita pedido, en la línea 15:

```text
$ python -m pytest -q --cov=stockroom.purchasing --cov-branch --cov-report= practice/m10/coverage-options
..                                                                       [100%]
2 passed in 0.03s
```

```text
$ python -m coverage report --show-missing
Name                      Stmts   Miss Branch BrPart  Cover   Missing
---------------------------------------------------------------------
stockroom/purchasing.py      10      2      4      2    71%   13, 15
---------------------------------------------------------------------
TOTAL                        10      2      4      2    71%
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Herramientas de depuración](../debugging-tools/README.es.md)
