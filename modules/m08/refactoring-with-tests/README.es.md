# Refactorizar con pruebas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Cambiar la estructura del código con las pruebas intactas y en verde

## Prerrequisitos

[El ciclo de TDD](../tdd-cycle/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Refactorizar es cambiar la forma en que está escrito el código sin cambiar lo que hace. Un nombre queda más claro, una función larga se convierte en dos. Quien llama al código no nota ninguna diferencia.

Las pruebas son lo que te permite decir "ninguna diferencia". Para eso, deben quedarse como están. Si cambias el código y la prueba a la vez, ya no sabes cuál de los dos se movió.

Trabaja así:

1. Ejecuta las pruebas antes de empezar. Si están en rojo, o si no cubren la parte que vas a cambiar, resuelve eso primero.
2. Haz un cambio pequeño.
3. Ejecuta las mismas pruebas. Verde: conserva el cambio. Rojo: deshazlo e intenta un paso más pequeño.
4. Repite.

Una regla nueva no es una refactorización. Va en otro commit, con su propia prueba.

## Ejemplos

`label` escribe el texto de las etiquetas de estante y de caja. Funciona, pero sus nombres dicen poco y hace varias cosas:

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

Vamos a mover la parte que marca los productos con pocas unidades y los agotados a una función propia. El cambio solo toca las etiquetas de estante, así que estas tres pruebas son la protección que necesitamos:

```python
# practice/m08/refactoring-with-tests/example/test_1_before.py
from stockroom.labels import label
from stockroom.rules import Product


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_a_normal_product_has_no_mark():
    assert label(cable(5)) == "001 USB CABLE"


def test_a_low_product_has_a_star():
    assert label(cable(4)) == "001 * USB CABLE"


def test_an_empty_product_is_out():
    assert label(cable(0)) == "001 OUT USB CABLE"
```

Primer intento, en una copia. `mark` usa `needs_restock`, que dice lo mismo que la comparación antigua:

```python
# from practice/m08/refactoring-with-tests/example/test_2_wrong_step.py
def mark(product):
    """Return the text that warns about the stock."""
    if needs_restock(product):
        return "* "
    if product.quantity == 0:
        return "OUT "
    return ""


def label(p, w=20, f=0):
    s = p.name.strip().upper()
    if len(s) > w:
        s = s[:w - 1] + "."
    if f == 1:
        s = s + " x" + str(p.quantity)
    else:
        s = mark(p) + s
    return p.sku[4:] + " " + s
```

Los nombres `p`, `w` y `f` no cambiaron. Son malos nombres, pero alguien puede llamar a `label(product, f=1)`. Un parámetro con valor por defecto forma parte de lo que ve quien llama.

## Resultados esperados

Antes del cambio:

```text
$ python -m pytest -q practice/m08/refactoring-with-tests/example/test_1_before.py
...                                                                      [100%]
3 passed in 0.02s
```

Después del primer intento, con las mismas tres pruebas:

```text
$ python -m pytest -q --tb=short practice/m08/refactoring-with-tests/example/test_2_wrong_step.py
..F                                                                      [100%]
=================================== FAILURES ===================================
_________________________ test_an_empty_product_is_out _________________________
practice/m08/refactoring-with-tests/example/test_2_wrong_step.py:38: in test_an_empty_product_is_out
    assert label(cable(0)) == "001 OUT USB CABLE"
E   AssertionError: assert '001 * USB CABLE' == '001 OUT USB CABLE'
E     
E     - 001 OUT USB CABLE
E     ?     ^^^
E     + 001 * USB CABLE
E     ?     ^
=========================== short test summary info ============================
FAILED practice/m08/refactoring-with-tests/example/test_2_wrong_step.py::test_an_empty_product_is_out
1 failed, 2 passed in 0.02s
```

Un producto con 0 unidades también está en su punto de reposición o por debajo. El código antiguo preguntaba primero por el 0, y el orden de las dos preguntas formaba parte del comportamiento. El informe dice exactamente qué caso cambió. Vuelve atrás y pon las preguntas en el orden antiguo:

```python
# from practice/m08/refactoring-with-tests/example/test_3_right_step.py
def mark(product):
    """Return the text that warns about the stock."""
    if product.quantity == 0:
        return "OUT "
    if needs_restock(product):
        return "* "
    return ""
```

```text
$ python -m pytest -q practice/m08/refactoring-with-tests/example/test_3_right_step.py
...                                                                      [100%]
3 passed in 0.01s
```

## Errores comunes

Cambiar el texto esperado para que pase la prueba en rojo: entonces ya no es una refactorización. Hacer diez cambios antes de ejecutar las pruebas. Corregir un caso extraño por el camino: anótalo, termina y decide sobre él por separado. Refactorizar con pruebas que miran dentro de la función, por ejemplo qué función auxiliar se llamó: fallan con cada cambio de estructura, aunque el resultado sea correcto.

## Seguridad

Haz un commit de la versión en verde antes de empezar. Así puedes deshacer un paso en rojo sin perder otro trabajo.

## Actividad guiada

Esta función escribe el texto de un pedido para el proveedor. Repite el mismo cálculo, y sus nombres dicen poco:

```python
# practice/m08/refactoring-with-tests/start/test_order_text.py
from stockroom.rules import Product


def order_text(ps):
    t = ""
    for p in ps:
        if p.quantity <= p.reorder_point:
            if p.reorder_point * 2 - p.quantity == 1:
                t = t + p.sku + ": 1 unit\n"
            else:
                t = t + p.sku + ": " + str(p.reorder_point * 2 - p.quantity) + " units\n"
    return t


PRODUCTS = [
    Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=1),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
]


def test_each_low_product_has_a_line():
    assert order_text(PRODUCTS) == "KEY-001: 1 unit\nMOU-001: 7 units\n"


def test_nothing_low_gives_an_empty_text():
    assert order_text(PRODUCTS[:1]) == ""
```

```bash
python -m pytest -q practice/m08/refactoring-with-tests/start
```

1. Refactorízala en al menos tres pasos pequeños. Sugerencias: usar `needs_restock`, dar un nombre al cálculo, mover la línea de un producto a una función. Ejecuta las pruebas después de cada paso, sin cambiarlas.
2. ¿Cuáles de estos cambios son refactorizaciones y cuáles cambian el comportamiento? (a) `t` pasa a llamarse `text`. (b) Las líneas salen en orden alfabético. (c) El bucle se convierte en un `join`. (d) Una lista vacía de productos genera `ValueError`.
3. Un producto con 0 unidades y punto de reposición 0 produce la línea `CAB-001: 0 units`. Ninguna prueba lo muestra. ¿Qué haces con eso durante la refactorización?

Compara con la [respuesta](../answers/README.es.md#refactorizar-con-pruebas).

## Resumen

Paso pequeño, mismas pruebas, verde. Si una prueba falla, el comportamiento cambió: deshaz el paso y mira qué hacía el código antiguo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: El ciclo de TDD](../tdd-cycle/README.es.md) · [Siguiente: Probar código heredado](../legacy-code/README.es.md)
