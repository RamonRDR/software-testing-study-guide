# Respuestas de M01

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respuestas de las actividades guiadas de M01. Intenta cada actividad antes. Cuando la pregunta es abierta, el texto dice qué necesita una buena respuesta.

## assert y su informe de fallo

```python
# practice/m01/assert-and-introspection/solution/test_remove.py
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    left = remove(cable, 3)
    assert left.quantity == 7
```

```text
$ python practice/check.py m01/assert-and-introspection --solution
Tests that pass on the correct code: 1
caught  remove-adds-units: remove adds units instead of taking them
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

La línea original preguntaba si `left` cuenta como verdadero. `remove` devuelve un `Product` con o sin los defectos, así que la respuesta era siempre sí. El texto después de la coma solo aparece cuando el `assert` falla.

Comparar el producto entero, `assert left == Product("CAB-001", "USB cable", quantity=7, reorder_point=4)`, también encontraría un `remove` que cambia el nombre o el punto de reposición. El costo es que la prueba pasa a depender de todos los campos: un campo nuevo en `Product` puede obligarte a cambiarla. Las dos respuestas pasan el verificador. Una buena respuesta dice de qué regla trata la prueba.

## Preparar, actuar, verificar

La preparación es la creación del `Stock`, y la acción es `remove_all`. Las verificaciones estaban en el lugar equivocado, antes de la acción, así que solo confirmaban los números que la propia prueba acababa de escribir. Después de la acción, no se comparaba nada.

```python
# practice/m01/arrange-act-assert/solution/test_remove_all.py
from stockroom.rules import Product
from stockroom.stock import Stock


def test_remove_all_takes_from_each_product():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])

    stock.remove_all({"CAB-001": 4, "MOU-001": 2})

    assert stock.get("CAB-001").quantity == 6
    assert stock.get("MOU-001").quantity == 1
```

```text
$ python practice/check.py m01/arrange-act-assert --solution
Tests that pass on the correct code: 1
caught  remove-ignores-amount: remove always takes one unit
caught  m01-remove-all-stops-early: remove_all changes only the first product
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

10 menos 4 es 6, y 3 menos 2 es 1. La prueba debe comprobar los dos productos: el primero queda bien aunque `remove_all` olvide el resto. Las dos líneas de `assert` van juntas porque comprueban el resultado de una sola acción.

## Nombres que explican el comportamiento

pytest encuentra solo una prueba. Las dos funciones se llaman `test_remove`, así que la segunda reemplazó a la primera, y la comprobación con 10 unidades nunca se ejecutó. Por eso `remove-rejects-last-unit` no se encuentra.

```python
# practice/m01/test-names/solution/test_remove.py
from stockroom.rules import Product, remove


def test_remove_can_empty_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0


def test_remove_takes_the_amount_from_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
```

```text
$ python practice/check.py m01/test-names --solution
Tests that pass on the correct code: 2
caught  remove-rejects-last-unit: remove refuses to empty the stock
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Otros nombres también son correctos si dicen la situación y el resultado. `test_remove_10` y `test_remove_3` satisfarían al verificador, pero no te dirían qué regla se rompió.

## Elegir qué pruebas ejecutar

1. El node ID elige exactamente una prueba:

```text
$ python -m pytest -q tests/test_rules.py::test_remove_can_empty_the_stock
.                                                                        [100%]
1 passed in 0.01s
```

2. Una ruta y una expresión se pueden usar juntas:

```text
$ python -m pytest -q --collect-only -k "remove and not all" tests/test_stock.py
tests/test_stock.py::test_receive_and_remove_change_one_product
tests/test_stock.py::test_unknown_product[remove]
tests/test_stock.py::test_failed_remove_changes_nothing

3/11 tests collected (8 deselected) in 0.01s
```

3. Un comando acepta más de una ruta:

```text
$ python -m pytest -q --collect-only -k restock tests/test_rules.py tests/test_stock.py
tests/test_rules.py::test_restock_at_or_below_the_reorder_point[3-True]
tests/test_rules.py::test_restock_at_or_below_the_reorder_point[4-True]
tests/test_rules.py::test_restock_at_or_below_the_reorder_point[5-False]
tests/test_stock.py::test_to_restock_lists_only_low_products

4/39 tests collected (35 deselected) in 0.01s
```

`-k stock` también busca en el nombre del archivo. `test_unknown_product` está en `test_stock.py`, así que se elige, junto con todas las demás pruebas de ese archivo. Si quieres solo nombres de funciones, mira antes la lista y elige un trozo más preciso.

## Probar excepciones

```python
# practice/m01/testing-exceptions/solution/test_errors.py
import pytest

from stockroom.rules import InsufficientStock, Product, receive, remove


def test_receive_refuses_zero_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(ValueError, match="amount must be at least 1"):
        receive(cable, 0)


def test_remove_refuses_more_than_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(InsufficientStock, match="has 10 units, cannot remove 11"):
        remove(cable, 11)
```

```text
$ python practice/check.py m01/testing-exceptions --solution
Tests that pass on the correct code: 2
caught  m01-receive-accepts-zero: receive accepts zero units
caught  m01-remove-loses-its-error: remove no longer raises InsufficientStock
caught  m01-error-shows-wrong-stock: the InsufficientStock message shows the wrong stock
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

En la primera prueba, `CAB-1` no es un SKU válido. `Product` generó `ValueError` dentro del bloque, y `receive` nunca se llamó. Con un producto válido fuera del bloque y `match`, solo el rechazo de la cantidad hace pasar la prueba.

En la segunda, `Exception` lo aceptaba todo. Con el defecto `m01-remove-loses-its-error`, `remove` intenta crear un producto con -1 unidades, y `Product` genera `ValueError`. Es una excepción, pero no la que promete la regla. El `match` encuentra el último defecto, en el que el mensaje muestra las existencias equivocadas.

Un `match` más corto sirve si incluye el 10, que es el número que ese defecto cambia.

## Comparar números y colecciones

La primera prueba aceptaría 2, o incluso 3.4, porque `abs=1` permite una diferencia de un día. La segunda aceptaría `["MOU-001", "KEY-001"]`, en el orden equivocado, y también una lista con un SKU repetido.

```python
# practice/m01/comparing-values/solution/test_reports.py
from stockroom.forecast import days_left
from stockroom.rules import Product
from stockroom.stock import Stock


def test_days_left_keeps_the_fraction():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert days_left(cable, 4) == 2.5


def test_restock_list_is_in_sku_order():
    stock = Stock([
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    ])
    assert stock.to_restock() == ["KEY-001", "MOU-001"]
```

```text
$ python practice/check.py m01/comparing-values --solution
Tests that pass on the correct code: 2
caught  days-left-rounds: days_left drops the fraction of a day
caught  m01-products-keep-entry-order: products come in the order in which they were added
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Aquí `pytest.approx` no hace falta: 10 dividido entre 4 es exactamente 2.5, y la computadora puede guardar ese número sin aproximación. `pytest.approx(2.5)`, con la tolerancia predeterminada, también es una buena respuesta, y es más segura si alguien cambia los números después.

En la segunda prueba, los productos se agregan con el ratón primero a propósito. Si ya estuvieran en el orden de los SKU, una función que no ordena daría el mismo resultado.

## Marcadores, skip y xfail

Sin el `skip`, la primera prueba falla con `assert True is False`. La regla dice que un producto en su punto de reposición necesita reposición, así que el código está bien y la expectativa está mal.

Sin el `xfail`, la segunda falla con un `AttributeError`: la prueba dice `quantty` en lugar de `quantity`. El motivo del marcador era falso. `remove` sí vacía las existencias, y el `xfail` aceptó un error de escritura como si fuera el problema conocido. Con `raises=AssertionError`, se habría notado.

```python
# practice/m01/markers-skip-xfail/solution/test_hidden.py
from stockroom.rules import Product, needs_restock, remove


def test_product_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True


def test_remove_can_empty_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0
```

```text
$ python practice/check.py m01/markers-skip-xfail --solution
Tests that pass on the correct code: 2
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  remove-rejects-last-unit: remove refuses to empty the stock
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Ninguno de los problemas estaba en Stockroom y, mientras las pruebas estaban silenciadas, las dos reglas quedaron sin protección. Borrar las pruebas también quitaría los marcadores, pero entonces el verificador no encontraría ninguna prueba.

## Leer informes y códigos de salida

1. **0.** Todas las pruebas de las reglas pasan.
2. **0.** La única prueba se omitió.
3. **5.** La expresión tiene un error de escritura, `supplyer`, así que todas las pruebas quedaron fuera.
4. **4.** El archivo se llama `test_outcomes.py`, y la ruta no existe.

```text
$ python -m pytest -q -ra practice/m01/reading-reports/example/test_all_skipped.py
s                                                                        [100%]
=========================== short test summary info ============================
SKIPPED [1] practice/m01/reading-reports/example/test_all_skipped.py:7: fails, look at it later
1 skipped in 0.01s
```

```text
$ python -m pytest -q -k supplyer practice/m01/reading-reports/example/test_outcomes.py
5 deselected in 0.01s
```

```text
$ python -m pytest -q practice/m01/reading-reports/example/test_outcome.py
no tests ran in 0.00s
ERROR: file or directory not found: practice/m01/reading-reports/example/test_outcome.py
```

El segundo comando da 0 sin comprobar ninguna regla. El informe lo muestra: la letra es `s`, y la última línea dice "1 skipped" y no tiene "passed". La prueba incluso espera 8, que está mal, y nadie lo nota mientras se omite.

Una buena respuesta mira el número de pruebas que pasaron, no solo la ausencia de fallos.

[Volver a la guía](../../../docs/localized/README.es.md)
