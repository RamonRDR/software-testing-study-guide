# Depurar con pdb

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Detenerse en un fallo, inspeccionar valores y avanzar por el código con pdb

## Prerrequisitos

[Leer un traceback](../reading-tracebacks/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Un fallo muestra los valores finales. Para ver cómo llegó el código hasta ellos, puedes detenerlo y mirar. `pdb` es el depurador que viene con Python: detiene el programa en una línea, muestra `(Pdb)` y espera un comando.

Hay dos formas de detenerse:

- `python -m pytest --pdb` se detiene en cada fallo, y puedes mirar los valores que había ahí.
- `breakpoint()`, escrito en el código, se detiene justo antes de que se ejecute la línea siguiente, y puedes seguir el código desde ahí.

Cinco comandos bastan para empezar:

- `p expresión` muestra un valor.
- `n` ejecuta la línea actual y se detiene en la siguiente.
- `s` hace lo mismo, pero, cuando la línea llama a una función, entra en ella.
- `c` continúa hasta la siguiente parada.
- `q` sale.

Antes de mirar un valor, di qué esperas ver. El defecto está cerca del primer valor que te sorprende.

## Ejemplos

Cada producto con pocas unidades debe pedirse hasta el doble de su punto de reposición. El ratón tiene 3 unidades y un punto de reposición de 5, así que el pedido debería ser 7:

```python
# practice/m06/debugging-with-pdb/example/test_orders.py
from stockroom.rules import Product, needs_restock

PRODUCTS = [
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
]


def units_to_order(products):
    """For each low product, order up to twice its reorder point."""
    orders = {}
    units = 0
    for product in products:
        if needs_restock(product):
            units += product.reorder_point * 2 - product.quantity
            orders[product.sku] = units
    return orders


def test_each_product_has_its_own_units():
    orders = units_to_order(PRODUCTS)
    assert orders == {"KEY-001": 3, "MOU-001": 7}
```

`test_orders_stopped.py` es el mismo archivo con una línea más:

```python
# from practice/m06/debugging-with-pdb/example/test_orders_stopped.py
    for product in products:
        if needs_restock(product):
            breakpoint()
            units += product.reorder_point * 2 - product.quantity
            orders[product.sku] = units
```

Ejecuta los dos comandos y escribe lo que aparece después de `(Pdb)` en la próxima sección:

```bash
python -m pytest -q --pdb practice/m06/debugging-with-pdb/example/test_orders.py
python -m pytest -q practice/m06/debugging-with-pdb/example/test_orders_stopped.py
```

## Resultados esperados

Sin el depurador, el fallo muestra que el ratón tiene 10, y no 7:

```text
$ python -m pytest -q practice/m06/debugging-with-pdb/example/test_orders.py
F                                                                        [100%]
=================================== FAILURES ===================================
_____________________ test_each_product_has_its_own_units ______________________

    def test_each_product_has_its_own_units():
        orders = units_to_order(PRODUCTS)
>       assert orders == {"KEY-001": 3, "MOU-001": 7}
E       AssertionError: assert {'KEY-001': 3, 'MOU-001': 10} == {'KEY-001': 3, 'MOU-001': 7}
E         
E         Omitting 1 identical items, use -vv to show
E         Differing items:
E         {'MOU-001': 10} != {'MOU-001': 7}
E         Use -v to get more diff

practice/m06/debugging-with-pdb/example/test_orders.py:23: AssertionError
=========================== short test summary info ============================
FAILED practice/m06/debugging-with-pdb/example/test_orders.py::test_each_product_has_its_own_units
1 failed in 0.02s
```

Con `--pdb`, pytest muestra el mismo fallo y se detiene en el `assert`. Tu terminal también muestra algunas líneas de separación y la ruta completa del archivo. Aquí esas líneas se omiten y la ruta está acortada:

```text
> practice/m06/debugging-with-pdb/example/test_orders.py(23)test_each_product_has_its_own_units()
-> assert orders == {"KEY-001": 3, "MOU-001": 7}
(Pdb) p orders
{'KEY-001': 3, 'MOU-001': 10}
(Pdb) q
```

El valor equivocado está ahí, pero `units_to_order` ya terminó. La parada llega demasiado tarde para ver cómo se hizo. El segundo comando se detiene dentro del bucle:

```text
> practice/m06/debugging-with-pdb/example/test_orders_stopped.py(17)units_to_order()
-> units += product.reorder_point * 2 - product.quantity
(Pdb) p product.sku, units
('KEY-001', 0)
(Pdb) n
> practice/m06/debugging-with-pdb/example/test_orders_stopped.py(18)units_to_order()
-> orders[product.sku] = units
(Pdb) p units
3
(Pdb) c
> practice/m06/debugging-with-pdb/example/test_orders_stopped.py(17)units_to_order()
-> units += product.reorder_point * 2 - product.quantity
(Pdb) p product.sku, units
('MOU-001', 3)
(Pdb) q
```

La línea con la flecha todavía no se ha ejecutado. Con el teclado, `units` empieza en 0 y pasa a 3, como se esperaba. Con el ratón, debería empezar otra vez en 0, pero ya está en 3. Las unidades del primer producto se suman a las del segundo, y 3 más 7 da el 10 del fallo. La corrección es `units =` en lugar de `units +=`.

## Errores comunes

Pulsar `n` muchas veces sin una pregunta en mente: detente cerca del valor sospechoso y mira dos o tres nombres. Creer que la línea con la flecha ya se ejecutó. Olvidar `breakpoint()` en el código: donde no hay teclado para responder, como en un servidor, la prueba falla con `BdbQuit`.

## Seguridad

Lo que escribes en `(Pdb)` se ejecuta como código de verdad, así que una llamada que borra o envía algo lo hace realmente. No detengas un programa que está atendiendo a personas reales.

## Actividad guiada

`only_low` debería conservar solo los productos que necesitan reposición, pero el hub USB, con 9 unidades y un punto de reposición de 3, sigue en la lista:

```python
# from practice/m06/debugging-with-pdb/start/test_only_low.py
def only_low(stock, skus):
    """Return the SKUs that need restock, in the same order."""
    low = stock.to_restock()
    for sku in skus:
        if sku not in low:
            skus.remove(sku)
    return skus


def test_only_the_low_products_stay():
    skus = ["CAB-001", "HUB-001", "KEY-001", "MOU-001"]
    assert only_low(make_stock(), skus) == ["KEY-001", "MOU-001"]
```

```bash
python -m pytest -q practice/m06/debugging-with-pdb/start
```

Escribe `breakpoint()` como primera línea dentro del `for`, ejecuta la prueba de nuevo y, en cada parada, usa `p sku, skus` y después `c`. Anota qué SKU visita el bucle. ¿Cuál no se visita nunca, y por qué?

Corrige la función, quita `breakpoint()` y ejecuta el verificador:

```bash
python practice/check.py m06/debugging-with-pdb
```

Compara con la [respuesta](../answers/README.es.md#depurar-con-pdb).

## Resumen

`--pdb` muestra los valores en el momento del fallo. `breakpoint()` muestra cómo se hicieron. Di qué esperas, mira y detente en la primera sorpresa.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Leer un traceback](../reading-tracebacks/README.es.md) · [Siguiente: Logs y salida capturada](../logs-and-captured-output/README.es.md)
