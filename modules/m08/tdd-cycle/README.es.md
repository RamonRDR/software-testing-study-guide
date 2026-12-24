# El ciclo de TDD

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir una regla en pasos pequeños de rojo, verde y refactorización

## Prerrequisitos

[Evaluar la salud de una suite](../../../modules/m07/suite-health/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

El desarrollo guiado por pruebas, o TDD, consiste en escribir la prueba antes que el código que comprueba. El trabajo avanza en ciclos cortos de tres pasos:

1. **Rojo.** Escribe una prueba pequeña para algo que el código todavía no hace. Ejecútala y mírala fallar por el motivo que esperas.
2. **Verde.** Escribe el código más simple que hace pasar todas las pruebas.
3. **Refactorización.** Mejora el código sin cambiar lo que hace. Las pruebas siguen en verde.

Después elige el caso siguiente y vuelve a empezar. Una lista de casos, escrita antes de la primera prueba, ayuda a elegir. Empieza por el más fácil.

El paso rojo es útil incluso cuando ya sabes la respuesta. Muestra que la prueba puede detectar la falta de la regla. Si una prueba nueva pasa enseguida, detente: o la regla ya existe, o la prueba no comprueba lo que crees.

## Ejemplos

La regla: el proveedor da un descuento del 5 por ciento a partir de 10 unidades y del 10 por ciento a partir de 50. Un pedido menor no tiene descuento.

**Primer ciclo.** El caso más fácil va primero, y la función todavía no existe:

```python
# practice/m08/tdd-cycle/example/test_1_red.py
def test_nine_units_have_no_discount():
    assert discount(9) == 0
```

`return 0` basta para que esta prueba pase. Parece una tontería, pero ninguna prueba pide más que eso.

**Segundo ciclo.** El caso siguiente pide más. Este es el archivo en el paso rojo:

```python
# practice/m08/tdd-cycle/example/test_3_red.py
def discount(units):
    return 0


def test_nine_units_have_no_discount():
    assert discount(9) == 0


def test_ten_units_have_5_percent():
    assert discount(10) == 5
```

Y esta es la función que lo pone en verde:

```python
# from practice/m08/tdd-cycle/example/test_4_green.py
def discount(units):
    if units >= 10:
        return 5
    return 0
```

**Tercer ciclo.** La prueba de 50 unidades falla de la misma manera, y un segundo `if` la hace pasar:

```python
# from practice/m08/tdd-cycle/example/test_6_green.py
def discount(units):
    if units >= 50:
        return 10
    if units >= 10:
        return 5
    return 0
```

Ahora hay dos decisiones iguales, y un descuento nuevo pediría una tercera. En el paso de refactorización, los números pasan a una lista:

```python
# from practice/m08/tdd-cycle/example/test_7_refactor.py
# The first units of each discount and its percent, from the largest down.
DISCOUNTS = [(50, 10), (10, 5)]


def discount(units):
    """Return the percent that the supplier takes off an order."""
    for minimum, percent in DISCOUNTS:
        if units >= minimum:
            return percent
    return 0
```

## Resultados esperados

En el primer ciclo, el paso rojo falla porque la función no existe:

```text
$ python -m pytest -q --tb=short practice/m08/tdd-cycle/example/test_1_red.py
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________ test_nine_units_have_no_discount _______________________
practice/m08/tdd-cycle/example/test_1_red.py:3: in test_nine_units_have_no_discount
    assert discount(9) == 0
           ^^^^^^^^
E   NameError: name 'discount' is not defined
=========================== short test summary info ============================
FAILED practice/m08/tdd-cycle/example/test_1_red.py::test_nine_units_have_no_discount
1 failed in 0.02s
```

En el segundo, el fallo ya trata de la regla. La prueba de 9 unidades sigue pasando, y la nueva obtiene 0 donde la regla pide 5:

```text
$ python -m pytest -q --tb=short practice/m08/tdd-cycle/example/test_3_red.py
.F                                                                       [100%]
=================================== FAILURES ===================================
________________________ test_ten_units_have_5_percent _________________________
practice/m08/tdd-cycle/example/test_3_red.py:11: in test_ten_units_have_5_percent
    assert discount(10) == 5
E   assert 0 == 5
E    +  where 0 = discount(10)
=========================== short test summary info ============================
FAILED practice/m08/tdd-cycle/example/test_3_red.py::test_ten_units_have_5_percent
1 failed, 1 passed in 0.02s
```

Al final del tercer ciclo, antes y después de la refactorización:

```text
$ python -m pytest -q practice/m08/tdd-cycle/example/test_6_green.py
...                                                                      [100%]
3 passed in 0.01s
```

```text
$ python -m pytest -q practice/m08/tdd-cycle/example/test_7_refactor.py
...                                                                      [100%]
3 passed in 0.01s
```

Las mismas tres pruebas pasaron en las dos versiones. Si hubieras escrito `>` en lugar de `>=` en la versión con la lista, las pruebas de 10 y de 50 unidades fallarían.

## Errores comunes

Escribir todas las pruebas de una vez: pierdes el paso pequeño, y llegan muchos fallos juntos. Saltarse el paso rojo porque "es obvio que va a fallar". Escribir, en el paso verde, código para casos que todavía no tienen prueba. Olvidar el tercer paso y dejar que el código crezca un `if` cada vez.

## Seguridad

Un paso rojo puede llamar a código que borra archivos o envía mensajes, y ese código puede estar mal. Usa `tmp_path` y dobles desde el primer ciclo, y no solo al final.

## Actividad guiada

Construye `boxes_to_order` para un proveedor que solo vende cajas enteras. Un producto por encima de su punto de reposición no necesita pedido, y `needs_restock`, de `stockroom.rules`, ya responde a esa pregunta. El primer ciclo está listo:

```python
# practice/m08/tdd-cycle/start/test_boxes.py
from stockroom.rules import Product


def boxes_to_order(product, target, box):
    """Return the whole boxes that bring the product to at least target units."""
    return 0


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_above_the_reorder_point_needs_no_order():
    assert boxes_to_order(cable(5), target=20, box=10) == 0
```

Haz un ciclo para cada línea de esta lista, en este orden:

1. Con 0 unidades, un objetivo de 20 y cajas de 10, pide 2 cajas.
2. Las unidades en existencias cuentan: con 4 unidades, un objetivo de 20 y cajas de 4, pide 4 cajas.
3. Una parte de una caja necesita una caja entera: con 4 unidades, un objetivo de 20 y cajas de 10, pide 2 cajas.

Escribe una prueba, ejecútala y anota el valor obtenido en el paso rojo. Solo entonces cambia la función:

```bash
python -m pytest -q --tb=short practice/m08/tdd-cycle/start
```

Después del último ciclo, refactoriza. Stockroom tiene su propia versión de esta regla. Borra tu función, pon esta línea al principio y comprueba tus pruebas contra los defectos plantados:

```python
from stockroom.purchasing import boxes_to_order
```

```bash
python practice/check.py m08/tdd-cycle
```

Compara con la [respuesta](../answers/README.es.md#el-ciclo-de-tdd).

## Resumen

Rojo, verde, refactorización: un caso pequeño cada vez. El paso rojo demuestra que la prueba puede fallar, y las pruebas en verde te dejan mejorar el código sin miedo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Refactorizar con pruebas](../refactoring-with-tests/README.es.md)
