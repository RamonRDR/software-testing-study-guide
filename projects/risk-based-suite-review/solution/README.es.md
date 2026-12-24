# Risk-Based Suite Review: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

Esta es una buena respuesta, no la única. La tuya puede ser distinta, si cada decisión tiene un motivo que viene de los hechos.

**Revisión de las pruebas**

| Prueba | Qué protege | Decisión |
|---|---|---|
| `test_shelf_label`, 4 casos | La etiqueta común del estante. Los cuatro nombres son el mismo tipo de entrada | Unir en un caso |
| `test_box_label` | Las unidades en la etiqueta de una caja | Conservar |
| `test_paid_order_ships`, 6 casos | Un pedido pagado lejos del límite. La cantidad mayor es 6, con 10 en existencias | Unir en un caso, en el límite |
| `test_unpaid_order_is_held` | Nada sale sin pagar | Conservar |
| `test_large_order_is_rejected` | Un pedido muy por encima de las existencias | Cambiar a 11, la primera cantidad que no cabe |
| `test_remove` | Las unidades que salen, pero lee `_products`, que es interno | Cambiar para usar `get` |
| `test_remove_calls_the_rule` | Que una función llama a otra. Pasa aunque el resultado esté mal | Eliminar |
| `test_refused_order_changes_nothing` | Un pedido rechazado, solo en memoria | Conservar, y ejecutarla también con la base de datos |

**Tabla de riesgos**

| Qué puede salir mal | Impacto | Probabilidad | Decisión |
|---|---|---|---|
| Un pedido rechazado quita unidades de algunos productos en la base de datos | Alto: las existencias están mal durante semanas | Alta: ocurrió dos veces el mes pasado | Primero, prueba de integración con SQLite |
| El pedido al proveedor tiene una caja de menos | Alto: el empaquetado se detiene durante días | Alta: el código es nuevo | Primero, prueba unitaria en el límite de una caja llena |
| Un pedido sin pagar se envía, o se rechazan las últimas unidades | Alto: dinero perdido, y nadie nota una venta perdida | Baja: dos años sin cambios | Segundo. Las pruebas unitarias cuestan poco |
| El nuevo `stock.py` cambia un resultado | Medio: la gente ve la tableta y cuenta a mano | Alta: está cambiando esta semana | Segundo. Las mismas pruebas sirven para los dos inventarios |
| Una etiqueta errónea | Bajo: se ve enseguida | Baja: código antiguo | Un caso para cada tipo de etiqueta |
| Una previsión errónea | Bajo: nadie decide con ella | Baja: nada sugiere un cambio | Sin prueba. Volver a mirar si alguien empieza a usarla |

**Estrategia**

"Probamos primero lo que puede salir mal sin que nadie lo vea. Son los pedidos con varios productos en la base de datos real y el número de cajas que pedimos al proveedor. La base de datos se prueba con SQLite, porque el fallo del mes pasado estaba en la forma de guardar los cambios. Las reglas se prueban solas, en los valores donde la respuesta cambia.

La suite tiene 11 casos y se ejecuta en menos de un segundo. Quitamos nueve casos que repetían otros o no podían detectar un resultado erróneo, y añadimos cuatro donde un fallo cuesta más.

Aceptamos tres riesgos. La previsión no tiene prueba. Las marcas de las etiquetas para existencias bajas y agotadas no tienen prueba, y la persona que está en el estante notará un error. Los pedidos que esperan la reposición no tienen prueba, porque la tienda no informó de que los use. Si esto es erróneo, por favor, avisen al equipo.

La suite en verde no dice que la tienda no tenga defectos. Volvemos a mirar esta tabla en tres meses, o antes si ocurre un riesgo aceptado."

**La suite**

```python
# practice/m09/risk-based-suite-review/solution/test_labels.py
from stockroom.labels import label
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_shelf_label():
    assert label(CABLE) == "001 USB CABLE"


def test_box_label_has_the_units():
    assert label(CABLE, f=1) == "001 USB CABLE x10"
```

```python
# practice/m09/risk-based-suite-review/solution/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "decision"), [
    pytest.param(10, True, "ship", id="paid, all the units"),
    pytest.param(10, False, "hold", id="unpaid"),
    pytest.param(11, True, "reject", id="one unit too many"),
])
def test_decision(amount, paid, decision):
    assert decide_order(CABLE, amount, paid=paid, backorder_allowed=False) == decision
```

```python
# practice/m09/risk-based-suite-review/solution/test_stock.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


@pytest.fixture(params=["memory", "sqlite"])
def stock(request):
    if request.param == "memory":
        yield Stock([CABLE, MOUSE])
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            stock = SqliteStock(connection)
            stock.add(CABLE)
            stock.add(MOUSE)
            yield stock


def test_remove_takes_the_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.products() == [CABLE, MOUSE]
```

```python
# practice/m09/risk-based-suite-review/solution/test_purchasing.py
import pytest

from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product


@pytest.mark.parametrize(("target", "boxes"), [
    pytest.param(22, 2, id="exactly two full boxes"),
    pytest.param(23, 3, id="one unit more"),
])
def test_boxes_reach_the_target(target, boxes):
    cable = Product("CAB-001", "USB cable", quantity=2, reorder_point=4)
    assert boxes_to_order(cable, target=target, box=10) == boxes
```

## Resultado esperado

```text
$ python practice/check.py m09/risk-based-suite-review --solution
Acceptance tests that pass on your code: 5
Tests that pass on the correct code: 11
caught  database-saves-before-failing: a failed remove_all keeps the changes made before the error
caught  boxes-round-down: the order leaves out the last box when it is not full
caught  decision-ignores-payment: an unpaid order ships
caught  decision-refuses-last-unit: an order for the whole stock does not ship
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 5 of 5
This does not prove that the suite is complete.
```

Son 11 casos donde había 16. `code/stock.py` no cambió.

## Decisiones

**La suite inicial era grande en el lugar equivocado.** Diez de sus 16 casos eran etiquetas del estante y pedidos pagados de 1 a 6 unidades. Con ellos, `decide_order` parecía la función mejor protegida, y aun así un pedido de las 10 unidades en existencias podía rechazarse sin ninguna prueba en rojo.

**Las pruebas frágiles estaban mal, no la refactorización.** Nadie prometió que un `Stock` tenga un atributo `_products`, ni que llame a `rules.remove` a través de su módulo. Las docstrings prometen lo que sale. Con pruebas sobre eso, la refactorización no toca la suite, y la suite puede decir algo sobre la refactorización.

**Un solo conjunto de pruebas para los dos inventarios.** La tabla pedía una prueba de la base de datos y cuidado con el nuevo `stock.py`. La fixture con dos parámetros da las dos cosas y cuesta solo dos casos más. Usa SQLite en memoria: el hecho trata de deshacer cambios, y eso no necesita un archivo.

**Dos casos para las cajas.** Un número exacto de cajas y una unidad más son los dos lados del límite. Una caja de más cuesta poco, pero el primer caso sale casi gratis y mantiene la pareja legible.

**Descartado: una prueba para cada función, para que ningún archivo quede sin pruebas.** Eso reparte los 12 casos por igual, y el riesgo no está repartido por igual.

**Descartado: conservar `test_remove_calls_the_rule` "por si acaso".** Con las unidades equivocadas, sigue en verde. Con una refactorización correcta, se pone en rojo. Da la respuesta equivocada en las dos situaciones.

## Extensiones

1. Un buen lugar es `Stock.receive` y `SqliteStock.receive`: las entregas también cambian la cantidad, y ningún caso las prueba. Otro es un producto por encima de su punto de reposición, que debe pedir 0 cajas. Cambiarías de opinión con un hecho, por ejemplo que los clientes ahora esperan la reposición. Entonces los dos casos van a `backorder`.
2. Con `--cov=stockroom.orders --cov-branch`, el informe da el 100% para `orders.py`. Aun así, la suite inicial no nota que se rechaza un pedido de las últimas unidades, y ninguna prueba recibe `backorder`. La elección entre `backorder` y `reject` está en una sola línea, así que ejecutar una de las dos ya cuenta como cubierto. Un objetivo de cobertura diría que ese archivo está terminado. También llevaría al equipo a escribir pruebas para las etiquetas y la previsión, donde faltan líneas y se pierde poco. La cobertura es útil para preguntar qué no ejecuta nadie, y la tabla dice si eso importa.
3. La línea de las cajas pierde su motivo si el proveedor deja de vender cajas: la prueba se va cuando se vaya la función, y no antes. La línea de las etiquetas sube. Una persona notaba enseguida una etiqueta errónea, pero un lector automático puede leerla y continuar, así que el impacto pasa a ser alto hasta que averigües qué hace. La estrategia se escribe con los hechos de un día, y por eso tiene una fecha para la próxima revisión.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
