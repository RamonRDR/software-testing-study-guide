# Opciones de línea de comandos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Opciones que escribes después de `python -m pytest` para elegir pruebas y controlar el informe. Ejecuta los comandos en la carpeta `stockroom`.

## ID de la prueba `::`

**Finalidad:** Ejecuta exactamente una prueba. Copia la dirección de una línea `FAILED`. Sin los corchetes de un caso, se ejecutan todos los casos de una prueba parametrizada.

**Firma:** `python -m pytest path/file.py::test_name`

**Ejemplo:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q practice/m10/command-line-options/test_moves.py::test_receive_adds_units
def test_receive_adds_units():
    assert receive(CABLE, 5).quantity == 15
```

**Lección:** [Elegir qué pruebas ejecutar](../../modules/m01/selecting-tests/README.es.md)

## `-k`

**Finalidad:** Selecciona pruebas por partes de sus nombres, unidas con `and`, `or` y `not`. También busca en los nombres de archivos, carpetas y marcadores, así que puede seleccionar más de lo que esperas.

**Firma:** `-k EXPRESSION`

**Ejemplo:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q -k "restock and not low" practice/m10/command-line-options
def test_full_product_needs_no_restock():
    assert needs_restock(CABLE) is False
```

**Lección:** [Elegir qué pruebas ejecutar](../../modules/m01/selecting-tests/README.es.md)

## `-m`

**Finalidad:** Selecciona pruebas por marcador, por ejemplo para dejar fuera las lentas mientras programas. Las pruebas que quedan fuera no protegen nada hasta que otra ejecución las incluya.

**Firma:** `-m MARKEXPR`

**Ejemplo:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q -m "not slow" practice/m10/command-line-options
@pytest.mark.slow
def test_many_small_deliveries():
    cable = CABLE
    for _ in range(10_000):
        cable = receive(cable, 1)
    assert cable.quantity == 10_010
```

**Lección:** [Marcadores, skip y xfail](../../modules/m01/markers-skip-xfail/README.es.md), [Pruebas de integración rápidas y fiables](../../modules/m05/reliable-integration/README.es.md)

## `--collect-only`

**Finalidad:** Muestra la lista de las pruebas seleccionadas sin ejecutarlas. Úsala para comprobar una expresión antes de confiar en ella.

**Firma:** `--collect-only`, `--co`

**Ejemplo:**

```text
$ python -m pytest -q --collect-only -k restock practice/m10/command-line-options
practice/m10/command-line-options/test_moves.py::test_full_product_needs_no_restock
practice/m10/command-line-options/test_moves.py::test_low_product_needs_restock

2/6 tests collected (4 deselected) in 0.01s
```

**Lección:** [Elegir qué pruebas ejecutar](../../modules/m01/selecting-tests/README.es.md)

## `-x`

**Finalidad:** Se detiene en el primer fallo, para que trabajes en un problema a la vez. El número de fallos del resumen, en ese caso, no es el total.

**Firma:** `-x`, `--exitfirst`

**Ejemplo:**

```text
$ python -m pytest -q -x --tb=short practice/m10/command-line-options
.F
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m10/command-line-options/test_moves.py:17: in test_remove_takes_units
    assert remove(CABLE, 3).quantity == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)
=========================== short test summary info ============================
FAILED practice/m10/command-line-options/test_moves.py::test_remove_takes_units
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 1 passed in 0.02s
```

**Lección:** [El ciclo diario de pruebas](../../modules/m00/daily-test-loop/README.es.md)

## `--lf`

**Finalidad:** Ejecuta solo las pruebas que fallaron la última vez, mientras las corriges. Si ninguna falló, las ejecuta todas. Termina con una ejecución sin esta opción.

**Firma:** `--lf`, `--last-failed`

**Ejemplo:**

```text
$ python -m pytest -q --tb=no --lf practice/m10/command-line-options
F                                                                        [100%]
=========================== short test summary info ============================
FAILED practice/m10/command-line-options/test_moves.py::test_remove_takes_units
1 failed in 0.01s
```

**Lección:** [El ciclo diario de pruebas](../../modules/m00/daily-test-loop/README.es.md), [Elegir qué pruebas ejecutar](../../modules/m01/selecting-tests/README.es.md)

## `--tb`

**Finalidad:** Elige cuánto se muestra de cada fallo. Usa `short` para muchos fallos y `no` para ver solo el resumen, pero lee un fallo completo antes de corregirlo.

**Firma:** `--tb=style`, `style`: `auto`, `long`, `short`, `line`, `native`, `no`

**Ejemplo:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q --tb=line practice/m10/command-line-options
def test_remove_takes_units():
    # Wrong on purpose: 3 units leave 7, and this page uses the failure.
    assert remove(CABLE, 3).quantity == 8
```

**Lección:** [assert y su informe de fallo](../../modules/m01/assert-and-introspection/README.es.md), [Leer un traceback](../../modules/m06/reading-tracebacks/README.es.md)

## `-r`

**Finalidad:** Añade líneas al resumen final. Con `-ra`, cada prueba omitida o con fallo esperado aparece con su motivo, y solo quedan fuera las que pasaron.

**Firma:** `-r chars`, `chars`: `f`, `E`, `s`, `x`, `X`, `p`, `P`, `a`, `A`, `w`, `N`

**Ejemplo:**

```text
$ python -m pytest -q -ra --tb=no practice/m10/command-line-options
.Fs...                                                                   [100%]
=========================== short test summary info ============================
SKIPPED [1] practice/m10/command-line-options/test_moves.py:20: no supplier list yet
FAILED practice/m10/command-line-options/test_moves.py::test_remove_takes_units
1 failed, 4 passed, 1 skipped in 0.03s
```

**Lección:** [Leer informes y códigos de salida](../../modules/m01/reading-reports/README.es.md)

## `-q`

**Finalidad:** Acorta la salida: el encabezado desaparece y quedan solo las letras, los fallos y el resumen. Cambia solo el informe, nunca el resultado.

**Firma:** `-q`, `--quiet`

**Ejemplo:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q --tb=no practice/m10/command-line-options
```

**Lección:** [Tu primera prueba](../../modules/m00/first-test/README.es.md)

## `--durations`

**Finalidad:** Muestra las N etapas más lentas, o todas con 0. Las que quedan por debajo del mínimo se ocultan. La preparación, la prueba y la limpieza se miden por separado, así que una fixture lenta aparece como `setup`.

**Firma:** `--durations=N`, `--durations-min=N`

**Ejemplo:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q --durations=3 --durations-min=0.01 practice/m10/command-line-options
```

**Lección:** [Suites lentas](../../modules/m07/slow-suites/README.es.md)

## Ejecutar los ejemplos

Una prueba falla a propósito y otra se omite:

```text
$ python -m pytest -q --tb=short practice/m10/command-line-options
.Fs...                                                                   [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m10/command-line-options/test_moves.py:17: in test_remove_takes_units
    assert remove(CABLE, 3).quantity == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)
=========================== short test summary info ============================
FAILED practice/m10/command-line-options/test_moves.py::test_remove_takes_units
1 failed, 4 passed, 1 skipped in 0.04s
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Siguiente: Opciones de configuración](../configuration-options/README.es.md)
