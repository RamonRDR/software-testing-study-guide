# Elegir qué pruebas ejecutar

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Seleccionar pruebas por ruta, node ID y expresión, y repetir solo los últimos fallos

## Prerrequisitos

[Nombres que explican el comportamiento](../test-names/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Mientras trabajas en una regla, no necesitas la suite completa cada vez. Hay tres maneras de elegir:

- **Ruta**: una carpeta o un archivo, como has hecho hasta ahora.
- **Node ID**: la dirección exacta de una prueba, `file.py::test_name`. Es el texto que pytest muestra después de `FAILED`, así que puedes copiarlo de ahí.
- **Expresión**: `-k` con un trozo de un nombre. Puedes combinar trozos con `and`, `or` y `not`, entre comillas dobles.

La cuarta ya la conoces, `--lf`: solo las pruebas que fallaron la última vez que se ejecutaron.

Una expresión alcanza más de lo que parece. `-k` busca en el nombre de la función, pero también en el nombre del archivo y de las carpetas dentro del proyecto y en los marcadores de la prueba, sin distinguir mayúsculas de minúsculas. Añade `--collect-only` para ver qué incluye una selección antes de confiar en ella.

## Ejemplos

La carpeta de ejemplo tiene dos archivos con dos pruebas cada uno. Este es el segundo. En el primero, `test_receive.py`, las pruebas son `test_receive_adds_units` y `test_receive_keeps_the_original`:

```python
# practice/m01/selecting-tests/example/test_remove.py
from stockroom.rules import Product, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_takes_units():
    # Wrong on purpose: the lesson uses this failure.
    assert remove(make_cable(), 3).quantity == 8


def test_keeps_the_original():
    cable = make_cable()
    remove(cable, 3)
    assert cable.quantity == 10
```

Ejecuta todo y después elige de maneras distintas. La opción `--tb=no` deja fuera los detalles de cada fallo:

```bash
python -m pytest -q --tb=no practice/m01/selecting-tests/example
python -m pytest -q practice/m01/selecting-tests/example/test_receive.py::test_receive_adds_units
python -m pytest -q --collect-only -k remove practice/m01/selecting-tests/example
python -m pytest -q -k "receive and not original" practice/m01/selecting-tests/example
python -m pytest -q --tb=no --lf practice/m01/selecting-tests/example
```

## Resultados esperados

La carpeta completa tiene un fallo, y su node ID está en el resumen:

```text
$ python -m pytest -q --tb=no practice/m01/selecting-tests/example
..F.                                                                     [100%]
=========================== short test summary info ============================
FAILED practice/m01/selecting-tests/example/test_remove.py::test_takes_units
1 failed, 3 passed in 0.01s
```

Por node ID, se ejecuta una prueba:

```text
$ python -m pytest -q practice/m01/selecting-tests/example/test_receive.py::test_receive_adds_units
.                                                                        [100%]
1 passed in 0.01s
```

Con `-k remove`, se eligen las dos pruebas de `test_remove.py`. Sus nombres no contienen "remove", pero el nombre del archivo sí:

```text
$ python -m pytest -q --collect-only -k remove practice/m01/selecting-tests/example
practice/m01/selecting-tests/example/test_remove.py::test_takes_units
practice/m01/selecting-tests/example/test_remove.py::test_keeps_the_original

2/4 tests collected (2 deselected) in 0.01s
```

Con una expresión, una prueba pasa y tres quedan fuera. "Deselected" es la palabra para esas tres:

```text
$ python -m pytest -q -k "receive and not original" practice/m01/selecting-tests/example
.                                                                        [100%]
1 passed, 3 deselected in 0.01s
```

Este último resultado está todo en verde, pero el fallo sigue ahí. `--lf` lo recuerda, porque la prueba que falló no se ha vuelto a ejecutar desde entonces:

```text
$ python -m pytest -q --tb=no --lf practice/m01/selecting-tests/example
F                                                                        [100%]
=========================== short test summary info ============================
FAILED practice/m01/selecting-tests/example/test_remove.py::test_takes_units
1 failed in 0.01s
```

## Errores comunes

Leer "1 passed" y no ver "3 deselected" al lado. Escribir `-k` con varias palabras y sin comillas. Usar `-k` con un trozo corto que aparece en muchos nombres. Creer que `--lf` sin nada que repetir no ejecuta nada: si no hay un fallo anotado en la ruta que diste, ejecuta todo lo que hay ahí.

## Seguridad

Una selección solo responde por las pruebas que eligió. Antes de un commit, ejecuta la suite completa, con `python -m pytest -q`.

## Actividad guiada

Usa la suite del propio proyecto, que se ejecuta cuando no das una ruta. Escribe un comando para cada punto:

1. Ejecutar solo la prueba `test_remove_can_empty_the_stock`, que está en `tests/test_rules.py`.
2. Listar, sin ejecutar, las pruebas de `tests/test_stock.py` que tienen "remove" en el nombre, pero no "all".
3. Listar todas las pruebas sobre reposición ("restock") de `tests/test_rules.py` y `tests/test_stock.py`, con un solo comando.

Después ejecuta `python -m pytest -q --collect-only -k stock`. La lista incluye `test_unknown_product`, que no tiene "stock" en su nombre. ¿Por qué? Los nombres con corchetes son una prueba que se ejecuta con varios valores, algo que explica el módulo M02. Compara con la [respuesta](../answers/README.es.md#elegir-qué-pruebas-ejecutar).

## Resumen

Elige por ruta, por node ID o por un trozo del nombre, y mira qué quedó fuera. La última ejecución es siempre la suite completa.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Nombres que explican el comportamiento](../test-names/README.es.md) · [Siguiente: Probar excepciones](../testing-exceptions/README.es.md)
