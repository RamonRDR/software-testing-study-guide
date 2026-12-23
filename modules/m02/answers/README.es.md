# Respuestas de M02

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respuestas de las actividades guiadas de M02. Intenta cada actividad antes. Cuando la pregunta es abierta, el texto dice qué necesita una buena respuesta.

## De la regla a los casos de prueba

La frase tiene dos partes, "los SKU que necesitan reposición" y "en orden". La primera también tiene una respuesta cuando ningún producto cumple:

| Parte de la regla | Entradas | Resultado esperado |
|---|---|---|
| Solo los que necesitan reposición | Un ratón con pocas unidades y un cable con muchas | `["MOU-001"]` |
| En orden | Un ratón con pocas unidades y después un teclado con pocas | `["KEY-001", "MOU-001"]` |
| Ninguno necesita reposición | Un cable con muchas unidades | `[]` |

```python
# practice/m02/from-rule-to-cases/solution/test_to_restock.py
from stockroom.rules import Product
from stockroom.stock import Stock

LOW_MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
LOW_KEYBOARD = Product("KEY-001", "Keyboard", quantity=1, reorder_point=2)
FULL_CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_only_products_that_need_restock_are_listed():
    assert Stock([LOW_MOUSE, FULL_CABLE]).to_restock() == ["MOU-001"]


def test_the_list_is_in_sku_order():
    assert Stock([LOW_MOUSE, LOW_KEYBOARD]).to_restock() == ["KEY-001", "MOU-001"]


def test_the_list_is_empty_when_nothing_needs_restock():
    assert Stock([FULL_CABLE]).to_restock() == []
```

```text
$ python practice/check.py m02/from-rule-to-cases --solution
Tests that pass on the correct code: 3
caught  restock-always: every product needs restock
caught  m02-restock-list-out-of-order: products are listed in the order they were added
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Un inventario con un solo producto nunca puede comprobar el orden, y un inventario que solo tiene productos con pocas unidades no muestra que los demás quedan fuera. En la segunda prueba, el ratón entra primero a propósito: si los productos ya estuvieran en orden, el defecto no aparecería.

El tercer caso no está escrito en la frase. La lista vacía es la lectura natural, pero en un proyecto real es una buena pregunta. Una buena respuesta tiene una fila para cada parte y valores concretos en cada fila.

## Particiones de equivalencia

Las tres pruebas están en el mismo grupo: un número positivo que divide las existencias exactamente. La lista completa:

| Grupo | Resultado esperado | Caso elegido |
|---|---|---|
| Positivo, número entero de días | 2 | 5 |
| Positivo, fracción de día | 2.5 | 4 |
| Cero o menos | `ValueError` | -1 |
| No es un número | `TypeError` | `"2"` |

```python
# practice/m02/equivalence-partitions/solution/test_days_left.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_whole_number_of_days():
    assert days_left(CABLE, 5) == 2


def test_fraction_of_a_day():
    assert days_left(CABLE, 4) == 2.5


def test_daily_use_that_is_not_positive_is_refused():
    with pytest.raises(ValueError, match="daily_use must be greater than 0"):
        days_left(CABLE, -1)


def test_daily_use_that_is_not_a_number_is_refused():
    with pytest.raises(TypeError, match="daily_use must be a number"):
        days_left(CABLE, "2")
```

```text
$ python practice/check.py m02/equivalence-partitions --solution
Tests that pass on the correct code: 4
caught  days-left-rounds: days_left drops the fraction of a day
caught  m02-days-left-accepts-any-number: daily_use may be zero or negative
caught  m02-days-left-converts-text: daily_use that is not a number is converted
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

El segundo grupo aparece al mirar los resultados. Todos los números positivos parecen iguales como entrada, pero solo algunos dan una fracción, y solo esos notan que la fracción se descartó. Cualquier otro valor del mismo grupo también es una buena elección. La comparación exacta con 2.5 es segura porque 2.5 tiene una forma binaria exacta; para un resultado como 10 / 3, usa `pytest.approx`.

## Valores límite

Los límites están entre 0 y 1, el pedido más pequeño, y entre 6 y 7, las existencias:

```python
# practice/m02/boundary-values/solution/test_order_amount.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

MOUSE = Product("MOU-001", "Mouse", quantity=6, reorder_point=2)


def decide(amount):
    return decide_order(MOUSE, amount, paid=True, backorder_allowed=False)


def test_an_order_for_zero_units_is_refused():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        decide(0)


def test_an_order_for_one_unit_ships():
    assert decide(1) == "ship"


def test_an_order_for_the_whole_stock_ships():
    assert decide(6) == "ship"


def test_an_order_for_one_unit_above_the_stock_is_rejected():
    assert decide(7) == "reject"
```

```text
$ python practice/check.py m02/boundary-values --solution
Tests that pass on the correct code: 4
caught  m02-below-minimum-is-accepted: one less than the smallest valid number is accepted
caught  m02-minimum-is-refused: the smallest valid number is refused
caught  decision-refuses-last-unit: an order for the whole stock does not ship
caught  m02-order-ships-one-too-many: an order for one unit above the stock ships
Planted defects caught: 4 of 4
This does not prove that the suite is complete.
```

| Defecto | Prueba que lo encuentra |
|---|---|
| Se acepta uno menos que el número más pequeño | 0 unidades |
| Se rechaza el número válido más pequeño | 1 unidad |
| Un pedido de todas las existencias no se envía | 6 unidades |
| Un pedido de una unidad por encima de las existencias se envía | 7 unidades |

Cada defecto mueve un límite una unidad, en una dirección, y solo una de las cuatro pruebas lo nota. Por eso hacen falta dos pruebas para cada límite, y no una. Los valores originales, 3 y 20, están lejos de los dos. Si también los conservaste, está bien, pero no encuentran ninguno de estos defectos.

## Pruebas parametrizadas

Dos funciones tienen el mismo nombre, `test_fraction_of_a_day`. En Python, la segunda definición sustituye a la primera, así que el caso con 4 unidades al día nunca se ejecuta. Nada falla: la única señal es "2 passed" en un archivo con tres funciones. El caso perdido es el único que encuentra una fracción descartada, porque 10 / 5 y 10 / 0.5 son números enteros.

```python
# practice/m02/parametrization/solution/test_days_left.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("daily_use", "days"), [
    pytest.param(5, 2, id="whole days"),
    pytest.param(4, 2.5, id="fraction of a day"),
    pytest.param(0.5, 20, id="less than one unit a day"),
])
def test_days_left(daily_use, days):
    assert days_left(CABLE, daily_use) == days
```

```text
$ python -m pytest --collect-only -q practice/m02/parametrization/solution
practice/m02/parametrization/solution/test_days_left.py::test_days_left[whole days]
practice/m02/parametrization/solution/test_days_left.py::test_days_left[fraction of a day]
practice/m02/parametrization/solution/test_days_left.py::test_days_left[less than one unit a day]

3 tests collected in 0.01s
```

```text
$ python practice/check.py m02/parametrization --solution
Tests that pass on the correct code: 3
caught  days-left-rounds: days_left drops the fraction of a day
Planted defects caught: 1 of 1
This does not prove that the suite is complete.
```

En una prueba parametrizada, los casos no tienen nombres de función que se puedan repetir, y cada uno aparece en la lista. Otros ID sirven si dicen por qué existe el caso. "4" o "case 2" no basta.

## Tablas de decisión

La suite nunca ve `"reject"`. Esa decisión exige dos cambios a partir del pedido inicial, que falten existencias y que no pueda esperar, y la suite hace solo uno a la vez. También por eso no encuentra el defecto que hace esperar a todo pedido sin existencias.

```python
# practice/m02/decision-tables/solution/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "decision"), [
    pytest.param(10, True, True, "ship", id="enough, paid, backorder"),
    pytest.param(10, True, False, "ship", id="enough, paid, no backorder"),
    pytest.param(10, False, True, "hold", id="enough, unpaid, backorder"),
    pytest.param(10, False, False, "hold", id="enough, unpaid, no backorder"),
    pytest.param(11, True, True, "backorder", id="short, paid, backorder"),
    pytest.param(11, False, True, "backorder", id="short, unpaid, backorder"),
    pytest.param(11, True, False, "reject", id="short, paid, no backorder"),
    pytest.param(11, False, False, "reject", id="short, unpaid, no backorder"),
])
def test_decision(amount, paid, backorder_allowed, decision):
    assert decide_order(CABLE, amount, paid=paid,
                        backorder_allowed=backorder_allowed) == decision
```

```text
$ python practice/check.py m02/decision-tables --solution
Tests that pass on the correct code: 8
caught  decision-ignores-payment: an unpaid order ships
caught  decision-ignores-backorder: every order without stock waits as a backorder
caught  m02-backorder-needs-payment: an unpaid order without stock is rejected
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

La fila "short, unpaid, backorder" encuentra el defecto que exige el pago. Es la única con un pedido no pagado que puede esperar y para el que faltan existencias. En la tabla de cuatro filas, estaba escondida detrás del guion.

¿Eran necesarias las ocho filas? Aquí son baratas, y cada guion de la tabla corta es una afirmación que alguien podría romper. Con más condiciones, sería razonable probar los dos valores solo detrás de los guiones donde un error cuesta mucho. Una buena respuesta dice qué filas quedaron fuera y por qué.

## Entradas inválidas y casos negativos

`Product` comprueba primero el SKU y se detiene ahí. Nunca se llega al nombre, la cantidad ni el punto de reposición. Con un SKU válido, el error viene del nombre, y también es un `ValueError`:

```pycon
>>> from stockroom.rules import Product
>>> Product("cab-001", "   ", quantity=-1, reorder_point=-1)
Traceback (most recent call last):
  ...
ValueError: sku must look like ABC-123
>>> Product("CAB-001", "   ", quantity=-1, reorder_point=-1)
Traceback (most recent call last):
  ...
ValueError: name must not be empty
```

Por eso, si desaparece la comprobación del SKU, la siguiente ocupa su lugar, y la prueba no lo nota.

```python
# practice/m02/negative-cases/solution/test_product.py
import pytest

from stockroom.rules import Product


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


@pytest.mark.parametrize(("changes", "message"), [
    pytest.param({"sku": "cab-001"}, "sku must look like ABC-123", id="lowercase sku"),
    pytest.param({"name": "   "}, "name must not be empty", id="name with only spaces"),
    pytest.param({"quantity": -1}, "quantity must be at least 0", id="negative quantity"),
    pytest.param({"reorder_point": -1}, "reorder_point must be at least 0",
                 id="negative reorder point"),
])
def test_one_invalid_field_is_refused(changes, message):
    with pytest.raises(ValueError, match=message):
        make_product(**changes)


def test_the_valid_product_is_accepted():
    assert make_product().sku == "CAB-001"
```

```text
$ python practice/check.py m02/negative-cases --solution
Tests that pass on the correct code: 5
caught  m02-sku-accepts-lowercase: a SKU with lowercase letters is accepted
caught  m02-name-accepts-spaces: a name with only spaces is accepted
caught  m02-quantity-accepts-negatives: a negative quantity is accepted
caught  m02-reorder-point-accepts-negatives: a negative reorder point is accepted
Planted defects caught: 4 of 4
This does not prove that the suite is complete.
```

`make_product` parte de valores válidos y cambia solo lo que el caso indica, así que cada caso tiene un único problema. El mensaje importa aquí porque los cuatro problemas generan el mismo tipo. Cuatro pruebas separadas son tan buenas como una prueba parametrizada.

La última prueba protege a las demás. Si `make_product` tuviera un valor inválido por error, o si `Product` rechazara todo, fallaría.

## Estado después de un fallo

No. En la prueba original, el ratón va primero y es el que falla, así que el defecto se detiene antes de cambiar nada. Había dos problemas: la prueba no miraba el estado, y sus entradas no habrían podido cambiarlo.

```python
# practice/m02/state-after-failure/solution/test_remove_all.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock, UnknownProduct


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.mark.parametrize(("amounts", "error"), [
    pytest.param({"CAB-001": 1, "MOU-001": 4}, InsufficientStock, id="second is short"),
    pytest.param({"CAB-001": 1, "KEY-001": 1}, UnknownProduct, id="second is unknown"),
])
def test_a_refused_remove_all_changes_no_product(amounts, error):
    stock = make_stock()
    before = stock.products()

    with pytest.raises(error):
        stock.remove_all(amounts)

    assert stock.products() == before
```

```text
$ python practice/check.py m02/state-after-failure --solution
Tests that pass on the correct code: 2
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
Planted defects caught: 1 of 1
This does not prove that the suite is complete.
```

El cable, que es válido, ahora va antes que el producto que falla. Con el defecto, el cable termina con 9 unidades en lugar de 10. El ratón seguiría con 3, así que comprobar solo el producto que falló no encontraría el defecto.

`before` guarda la lista que devolvió `stock.products()`. Comparar con un diccionario de cantidades escrito a mano es igual de bueno. Una buena respuesta tiene el producto válido primero, la comprobación fuera del bloque `with` y todo el inventario en la comparación.

## Invariantes y razonamiento por propiedades

Las menores existencias iniciales válidas son 0, y la menor cantidad recibida válida es 1:

```python
# practice/m02/invariants-and-properties/solution/test_round_trip.py
from stockroom.rules import Product, receive, remove


def test_receive_then_remove_gives_the_same_product():
    for quantity in range(0, 21):
        for amount in range(1, 21):
            cable = Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)
            back = remove(receive(cable, amount), amount)
            assert back == cable, f"{quantity} in stock, {amount} received"


def test_receive_adds_the_exact_amount():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(cable, 5).quantity == 15
```

```text
$ python practice/check.py m02/invariants-and-properties --solution
Tests that pass on the correct code: 2
caught  receive-ignores-amount: receive always adds one unit
caught  remove-ignores-amount: remove always takes one unit
caught  remove-rejects-last-unit: remove refuses to empty the stock
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Los bucles comprueban 21 × 20 = 420 casos. El defecto que se niega a vaciar las existencias aparece solo cuando las existencias iniciales son 0, porque solo entonces la retirada se lleva todo:

```text
$ python practice/check.py m02/invariants-and-properties --solution --show remove-rejects-last-unit
F.                                                                       [100%]
=================================== FAILURES ===================================
_______________ test_receive_then_remove_gives_the_same_product ________________
suite/test_round_trip.py:9: in test_receive_then_remove_gives_the_same_product
    back = remove(receive(cable, amount), amount)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
stockroom/rules.py:53: in remove
    raise InsufficientStock(
E   stockroom.rules.InsufficientStock: CAB-001 has 1 units, cannot remove 1
=========================== short test summary info ============================
FAILED suite/test_round_trip.py::test_receive_then_remove_gives_the_same_product
1 failed, 1 passed in 0.02s
```

Un bucle que empieza en 1 no lo encontraría, por grandes que fueran los números. Más casos no sustituyen a los límites.

La ida y vuelta nunca ve un defecto que se deshace al volver. Si `receive` y `remove` usaran 1 en lugar de la cantidad, el producto volvería igual. Por eso la solución también conserva un ejemplo con un resultado exacto, 10 más 5 son 15. El verificador no lo exige, pero una buena respuesta explica por qué está ahí.

[Volver a la guía](../../../docs/localized/README.es.md)
