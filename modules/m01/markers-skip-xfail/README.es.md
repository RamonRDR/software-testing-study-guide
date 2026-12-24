# Marcadores, skip y xfail

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Registrar marcadores y usar skip y xfail sin ocultar fallos reales

## Prerrequisitos

[Comparar números y colecciones](../comparing-values/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Un marcador es una etiqueta en una prueba, escrita en la línea de arriba como `@pytest.mark.name`.

Un marcador tuyo agrupa pruebas. Stockroom registra uno, `slow` ("lento"), en la lista `markers` de `pyproject.toml`. Con `-m slow` ejecutas solo esas pruebas, y con `-m "not slow"` las dejas fuera. Para crear otro, agrega una línea a esa lista. Por `--strict-markers`, un nombre que no está en la lista detiene la ejecución.

Dos marcadores de pytest cambian lo que pasa con la prueba:

- `skip` no la ejecuta. Úsalo cuando la prueba no se puede ejecutar aquí, por ejemplo porque la funcionalidad todavía no existe. `skipif` hace lo mismo solo cuando una condición es verdadera, como otro sistema operativo.
- `xfail` la ejecuta y espera que falle. Úsalo para un problema conocido que nadie ha corregido todavía. Stockroom define `xfail_strict = true`: si la prueba empieza a pasar, la ejecución falla, para que recuerdes quitar el marcador.

Los dos necesitan un motivo, en `reason`. Ninguno es una manera de hacer desaparecer un fallo: un fallo que no has entendido es información, y un marcador la escondería.

## Ejemplos

El primer archivo tiene una prueba con cada marcador. Stockroom conserva los espacios alrededor de un nombre, y la última prueba registra que eso debería cambiar:

```python
# practice/m01/markers-skip-xfail/example/test_marked.py
import pytest

from stockroom.rules import Product, receive


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.slow
def test_many_small_deliveries():
    cable = make_cable()
    for _ in range(10_000):
        cable = receive(cable, 1)
    assert cable.quantity == 10_010


@pytest.mark.skip(reason="the supplier list does not exist yet")
def test_supplier_of_a_product():
    assert make_cable().supplier == "Example Cables"


@pytest.mark.xfail(raises=AssertionError, reason="spaces around a name are not removed yet")
def test_name_loses_the_spaces_around_it():
    cable = Product("CAB-001", " USB cable ", quantity=10, reorder_point=4)
    assert cable.name == "USB cable"
```

Con `raises=AssertionError`, solo se espera un `assert` que falla. Cualquier otro error, como un error de escritura en la prueba, sigue siendo un fallo.

En el segundo archivo, el marcador quedó olvidado después de corregir el problema:

```python
# practice/m01/markers-skip-xfail/example/test_fixed.py
import pytest

from stockroom.rules import Product, remove


@pytest.mark.xfail(reason="remove refuses to empty the stock")
def test_remove_can_empty_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0
```

También está `test_typo.py`, con una prueba marcada como `slwo` en lugar de `slow`:

```bash
python -m pytest -q practice/m01/markers-skip-xfail/example/test_marked.py
python -m pytest -q -m "not slow" practice/m01/markers-skip-xfail/example/test_marked.py
python -m pytest -q practice/m01/markers-skip-xfail/example/test_fixed.py
python -m pytest -q practice/m01/markers-skip-xfail/example/test_typo.py
```

## Resultados esperados

Una prueba pasó, una se omitió (`s`) y una falló como se esperaba (`x`). La ejecución es exitosa:

```text
$ python -m pytest -q practice/m01/markers-skip-xfail/example/test_marked.py
.sx                                                                      [100%]
1 passed, 1 skipped, 1 xfailed in 0.05s
```

Sin las pruebas lentas, una queda fuera:

```text
$ python -m pytest -q -m "not slow" practice/m01/markers-skip-xfail/example/test_marked.py
sx                                                                       [100%]
1 skipped, 1 deselected, 1 xfailed in 0.03s
```

El `xfail` olvidado ahora es un fallo. XPASS significa "pasó, pero se esperaba que fallara":

```text
$ python -m pytest -q practice/m01/markers-skip-xfail/example/test_fixed.py
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________ test_remove_can_empty_the_stock ________________________
[XPASS(strict)] remove refuses to empty the stock
=========================== short test summary info ============================
FAILED practice/m01/markers-skip-xfail/example/test_fixed.py::test_remove_can_empty_the_stock
1 failed in 0.01s
```

El error de escritura se encuentra antes de ejecutar cualquier prueba. Sin `--strict-markers` solo habría un aviso, y `-m "not slow"` todavía ejecutaría esa prueba:

```text
$ python -m pytest -q practice/m01/markers-skip-xfail/example/test_typo.py
==================================== ERRORS ====================================
____ ERROR collecting practice/m01/markers-skip-xfail/example/test_typo.py _____
'slwo' not found in `markers` configuration option
=========================== short test summary info ============================
ERROR practice/m01/markers-skip-xfail/example/test_typo.py - Failed: 'slwo' n...
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.08s
```

## Errores comunes

Usar `skip` porque una prueba falla y hoy no hay tiempo. Usar `xfail` sin `raises`: cualquier error cuenta como el fallo esperado. Escribir un motivo como "roto", que no dice qué debe ocurrir para quitar el marcador. No ejecutar nunca las pruebas que `-m "not slow"` deja fuera.

## Seguridad

Una prueba omitida no protege nada, y la ejecución sigue en verde. Busca `skipped` y `xfailed` en la última línea y revisa esas pruebas de vez en cuando.

## Actividad guiada

Alguien silenció dos fallos en este archivo:

```python
# practice/m01/markers-skip-xfail/start/test_hidden.py
import pytest

from stockroom.rules import Product, needs_restock, remove


@pytest.mark.skip(reason="fails, look at it later")
def test_product_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is False


@pytest.mark.xfail(reason="remove refuses to empty the stock")
def test_remove_can_empty_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantty == 0
```

```bash
python -m pytest -q practice/m01/markers-skip-xfail/start
python practice/check.py m01/markers-skip-xfail
```

```text
$ python practice/check.py m01/markers-skip-xfail
Not checked: skipped or expected-to-fail tests are not accepted here
```

El verificador no acepta suites con pruebas silenciadas. En `practice/m01/markers-skip-xfail/start`, quita un marcador a la vez, ejecuta la prueba y lee el fallo. ¿El problema está en Stockroom o en la prueba? ¿Es verdadero el motivo del `xfail`? Corrige lo que está mal hasta que el verificador acepte la suite. Compara con la [respuesta](../answers/README.es.md#marcadores-skip-y-xfail).

## Resumen

Registra tus marcadores y da un motivo a cada `skip` y `xfail`. Describen una situación conocida. No son un lugar para guardar fallos que no has leído.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Comparar números y colecciones](../comparing-values/README.es.md) · [Siguiente: Leer informes y códigos de salida](../reading-reports/README.es.md)
