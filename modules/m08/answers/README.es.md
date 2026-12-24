# Respuestas de M08

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respuestas de las actividades guiadas de M08. Intenta primero cada actividad. Cuando la pregunta es abierta, el texto dice qué necesita una buena respuesta.

## El ciclo de TDD

**Ciclo 1.** El paso rojo obtiene 0 en lugar de 2. El cambio más simple no mira las unidades en existencias, porque ninguna prueba lo pide. Necesita `needs_restock` en el import de `stockroom.rules`:

```python
def boxes_to_order(product, target, box):
    if needs_restock(product):
        return target // box
    return 0
```

**Ciclo 2.** La función responde 5 en lugar de 4, porque ignora las 4 unidades:

```python
def boxes_to_order(product, target, box):
    if needs_restock(product):
        return (target - product.quantity) // box
    return 0
```

**Ciclo 3.** Faltan 16 unidades, y `16 // 10` da 1 en lugar de 2. Sumar `box - 1` antes de la división hace que una parte de una caja cuente como una caja entera:

```python
def boxes_to_order(product, target, box):
    if needs_restock(product):
        return (target - product.quantity + box - 1) // box
    return 0
```

**Refactorización.** El caso sin pedido va primero, y las unidades que faltan reciben un nombre:

```python
def boxes_to_order(product, target, box):
    if not needs_restock(product):
        return 0
    missing = target - product.quantity
    return (missing + box - 1) // box
```

Estas son las pruebas al final, con la función de Stockroom:

```python
# practice/m08/tdd-cycle/solution/test_boxes.py
from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_above_the_reorder_point_needs_no_order():
    assert boxes_to_order(cable(5), target=20, box=10) == 0


def test_empty_stock_needs_the_whole_target():
    assert boxes_to_order(cable(0), target=20, box=10) == 2


def test_units_in_stock_are_not_ordered_again():
    assert boxes_to_order(cable(4), target=20, box=4) == 4


def test_part_of_a_box_needs_a_whole_box():
    assert boxes_to_order(cable(4), target=20, box=10) == 2
```

```text
$ python practice/check.py m08/tdd-cycle --solution
Tests that pass on the correct code: 4
caught  boxes-ignore-reorder-point: a product above its reorder point is ordered too
caught  boxes-forget-stock: the units already in stock are ignored
caught  boxes-round-down: the order leaves out the last box when it is not full
caught  boxes-one-too-many: an exact number of boxes gets one more box
Planted defects caught: 4 of 4
This does not prove that the suite is complete.
```

Tus nombres pueden ser otros. Lo que importa es que viste fallar cada prueba nueva antes de cambiar la función. Si el verificador todavía dice `MISSED` para todos los defectos, tu función sigue en el archivo. La función de Stockroom también rechaza una caja sin unidades y un objetivo demasiado bajo. Esas serían las líneas siguientes de la lista.

## Refactorizar con pruebas

1. Un resultado posible, después de tres pasos: `needs_restock`, después `units_to_order`, después `order_line`:

```python
# from practice/m08/refactoring-with-tests/solution/test_order_text.py
def units_to_order(product):
    """Return the units that bring the product to twice its reorder point."""
    return product.reorder_point * 2 - product.quantity


def order_line(product):
    units = units_to_order(product)
    word = "unit" if units == 1 else "units"
    return f"{product.sku}: {units} {word}\n"


def order_text(products):
    """Return one line for each product that needs restock."""
    return "".join(order_line(p) for p in products if needs_restock(p))
```

```text
$ python -m pytest -q practice/m08/refactoring-with-tests/solution
..                                                                       [100%]
2 passed in 0.01s
```

2. (a) y (c) son refactorizaciones: quien llama a la función recibe el mismo texto. Las llamadas del archivo pasan la lista por posición, así que aquí el nombre del parámetro también puede cambiar. (b) y (d) cambian el comportamiento. (b) podría pasar inadvertida: los productos de la prueba ya están en orden alfabético, y las pruebas siguen en verde. Es un motivo para mirar la protección antes de empezar.

3. Deja la línea como está y anótala. La solución también produce `CAB-001: 0 units`. Pedir 0 unidades al proveedor es probablemente un error, pero corregirlo es cambiar una regla: necesita una decisión, una prueba propia y otro commit. Si quieres protección durante la refactorización, registra el resultado de hoy en una prueba. La próxima lección trata de esto.

## Probar código heredado

```python
# from practice/m08/legacy-code/solution/test_label_today.py
def test_a_name_with_exactly_the_width_is_not_cut():
    assert label(product("USB cable"), w=9) == "001 USB CABLE"


def test_box_label_shows_the_units():
    assert label(product(quantity=10), f=1) == "001 USB CABLE x10"


def test_box_label_of_a_low_product_has_no_mark():
    assert label(product(quantity=3), f=1) == "001 USB CABLE x3"


def test_spaces_around_the_name_are_removed():
    assert label(product("  USB cable ")) == "001 USB CABLE"
```

```text
$ python practice/check.py m08/legacy-code --solution
Tests that pass on the correct code: 5
caught  label-cuts-one-more: a name with exactly the full width is cut
caught  label-marks-box: the box label loses its units when the stock is low
caught  m08-label-keeps-spaces: the spaces around the name are printed
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

1. Con `w=9`, "USB cable" tiene exactamente 9 caracteres, contando el espacio, y no se corta.
2. No. La etiqueta de caja de un producto con pocas unidades muestra solo las unidades. Puede ser a propósito o no. La prueba lo registra, y una persona decide.
3. Los espacios se eliminan.

`tests/test_labels.py` también registra que la marca no cuenta en el ancho: con `w=9`, un producto con pocas unidades da `001 * USB CABLE`, que tiene más de 9 caracteres. Registra además la etiqueta de estante y la de caja con 0 unidades. Una buena respuesta nombra al menos un punto que tus pruebas no registran y dice si se notaría un cambio ahí.

## Una estrategia de pruebas por riesgo

Una tabla posible:

| Riesgo | Impacto | Probabilidad | Decisión |
|---|---|---|---|
| Importación de CSV | Alto: cantidades equivocadas que nadie comprueba | Alta: el archivo cambió tres veces este año | Primero, prueba de integración con un archivo real en `tmp_path` |
| Alerta diaria | Alto: los productos se agotan y solo el log lo sabe | Alta: el servidor se detuvo dos veces el mes pasado | Primero, prueba unitaria de `notify` con una función fake de correo |
| Retiradas por la API | Alto: pedidos que no se pueden enviar | Baja: código corto que rara vez cambia | La siguiente de la cola |
| Etiquetas | Bajo: la persona que está en el estante ve el error | Baja: el código no cambia desde hace años | Después. Registrar el comportamiento antes del próximo cambio |
| Orden de la lista | Bajo: la gente tarda más | Baja: nada sugiere un cambio | Ahora no |

La API es la línea difícil. Su impacto es tan alto como el de las dos primeras, pero ningún hecho hace probable el fallo ahora. Otra elección es aceptable si un hecho la apoya, por ejemplo que el otro programa empiece a usar la API la semana que viene. Una buena respuesta usa los hechos, deja algo fuera y dice por qué.

El comando muestra que `tests/test_alerts.py` falla con el defecto plantado: una alerta que falló y cuenta como enviada ya se nota. Así que esa parte no necesita una prueba nueva, y el tiempo va a lo que no está protegido. Sobre la alerta, puedes preguntar por otros defectos, como un fallo que no deja nada en el log. Esto cambia el plan, pero no la tabla: el riesgo sigue siendo alto, y ahora tiene protección.

## Revisar pruebas

1. `test_received_units_are_added` no necesita cambios. Tiene valores claros, una regla y un nombre que la explica.

2. Comentarios posibles:

- `test_remove_all`: "El último `assert` está dentro del bloque `with`, después de la línea que genera la excepción, así que nunca se ejecuta. Si una retirada rechazada cambiara el primer producto, la prueba seguiría pasando. ¿Puedes sacarlo del bloque y poner la regla en el nombre?"
- `test_to_restock`: "La lista esperada se calcula con `needs_restock`, la misma función que usa el código. Si esa regla está mal, los dos lados se equivocan juntos. ¿Puedes escribir los SKU a mano? El teclado está exactamente en su punto de reposición, así que es un buen caso."
- `test_days_left`: "Sin una comparación, pasa cualquier número distinto de 0. 10 unidades a 4 por día duran 2.5 días, y un resultado de 2 no se notaría. ¿Puedes comparar con 2.5?"

3. Las pruebas corregidas:

```python
# from practice/m08/reviewing-tests/solution/test_pull_request.py
def test_a_refused_removal_changes_no_product():
    stock = make_stock()
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10


def test_products_at_or_below_the_reorder_point_need_restock():
    assert make_stock().to_restock() == ["KEY-001", "MOU-001"]


def test_days_left_keeps_the_fraction():
    assert days_left(make_stock().get("CAB-001"), daily_use=4) == 2.5
```

```text
$ python practice/check.py m08/reviewing-tests --solution
Tests that pass on the correct code: 4
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  days-left-rounds: days_left drops the fraction of a day
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

`needs_restock` también sale del import, porque la prueba ya no la usa.

## La suite en la CI

**Parte 1**

1. No. `testing-smoke` tiene `needs: quality`, así que solo empieza cuando `quality` pasó en los dos sistemas. Un fallo en el primer job oculta el resultado del segundo, por eso corrígelo primero.
2. Una buena respuesta nombra tres de estas: el otro sistema; el orden de la última prueba a la primera; la cobertura completa de ramas; las versiones del lock en un entorno nuevo; los ejemplos de las lecciones; las comprobaciones del job `quality`.

**Parte 2**

1. Falla `test_an_accent_is_kept`. Con `encoding="cp1252"` en `write_text`, la `ç` se escribe como un byte que no es UTF-8 válido, y `read_products` genera `UnicodeDecodeError`. `test_a_good_row_is_imported` pasa porque sus letras tienen los mismos bytes en las dos codificaciones.

2. La búsqueda hace fallar las dos pruebas, porque los dos archivos se escriben sin codificación. La que hoy pasa en la CI fallaría el día en que alguien pusiera un acento en ella. La corrección es la misma en las dos. Esta es la segunda prueba:

```python
# from practice/m08/suite-in-ci/solution/test_supplier_rows.py
def test_an_accent_is_kept(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(HEADER + "CAB-001,Cabo de força,10,4\n", encoding="utf-8")
    assert [p.name for p in read_products(path).products] == ["Cabo de força"]
```

```text
$ python -X warn_default_encoding -m pytest -q --tb=no -W error::EncodingWarning practice/m08/suite-in-ci/solution
..                                                                       [100%]
2 passed in 0.02s
```

El importador no necesita cambios. Ya dice con qué codificación lee.

## Mantener y eliminar pruebas

1. Actualizarla. La regla cambió a propósito, y la documentación de la función lo confirma: con existencias suficientes, un pedido pagado se envía. Si se uniera con `test_paid_order` o se eliminara, se perdería el caso del límite, que ninguna otra prueba comprueba.

2. Un resultado posible:

- `test_paid_order` se queda, con el nombre de la regla.
- `test_paid_order_with_four_units` se une a ella: 3 y 4 unidades, con 10 en existencias, son el mismo tipo de entrada.
- `test_the_decision_is_text` se elimina: las demás pruebas comparan con textos exactos, así que ya fallan con cualquier otra cosa.
- Las tres pruebas del final se quedan como están. Cada una protege un resultado diferente.

```python
# from practice/m08/test-maintenance/solution/test_decisions.py
def test_a_paid_order_ships():
    assert decide(3) == "ship"


def test_an_order_can_take_the_whole_stock():
    assert decide(10) == "ship"


def test_an_unpaid_order_is_held():
    assert decide(3, paid=False) == "hold"


def test_an_order_above_the_stock_can_wait():
    assert decide(11, backorder_allowed=True) == "backorder"


def test_an_order_above_the_stock_is_rejected():
    assert decide(11) == "reject"
```

```text
$ python practice/check.py m08/test-maintenance --solution
Tests that pass on the correct code: 5
caught  decision-refuses-last-unit: an order for the whole stock does not ship
caught  decision-ignores-payment: an unpaid order ships
caught  decision-ignores-backorder: every order without stock waits as a backorder
caught  m08-order-never-waits: an order that could wait is rejected
Planted defects caught: 4 of 4
This does not prove that the suite is complete.
```

3. Sin la prueba de todas las existencias, el verificador dice `MISSED  decision-refuses-last-unit`. Esa es la protección que se perdería al eliminar la prueba solo porque fallaba.

El verificador no te obliga a eliminar las pruebas repetidas, porque no perjudican el resultado. Esa decisión es tuya, y el motivo va en el mensaje del commit.

[Volver a la guía](../../../docs/localized/README.es.md)
