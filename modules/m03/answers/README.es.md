# Respuestas de M03

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respuestas de las actividades guiadas de M03. Intenta cada actividad antes. Cuando la pregunta es abierta, el texto dice qué necesita una buena respuesta.

## Tu primera fixture

```python
# practice/m03/first-fixture/solution/test_stock.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_adds_units(stock):
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7


def test_order_for_all_ten_units_ships(stock):
    cable = stock.get("CAB-001")
    assert decide_order(cable, 10, paid=True, backorder_allowed=False) == "ship"
```

```text
$ python practice/check.py m03/first-fixture --solution
Tests that pass on the correct code: 3
caught  receive-ignores-amount: receive always adds one unit
caught  remove-ignores-amount: remove always takes one unit
caught  decision-refuses-last-unit: an order for the whole stock does not ship
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

La copia de la tercera prueba tenía 12 unidades. El nombre dice que el pedido se lleva las diez unidades, pero con 12 sobraban 2, así que una regla que rechaza la última unidad daba la misma respuesta. Con una sola preparación, el pedido es exactamente del tamaño de las existencias. Una buena respuesta señala el 12 y el límite que escondía.

## Preparación y limpieza con yield

Cambia `return` por `yield` y cierra el aparato después:

```python
# from practice/m03/setup-and-cleanup/solution/test_scanner.py
@pytest.fixture
def scanner():
    device = Scanner()
    device.open()
    yield device
    device.close()
```

```text
$ python practice/check.py m03/setup-and-cleanup --solution
Tests that pass on the correct code: 2
caught  receive-ignores-amount: receive always adds one unit
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Con `== 16` hay 1 fallo y 1 prueba que pasa. La primera prueba falla por el número equivocado, y la segunda sigue encontrando el lector libre. Si hubieras escrito `scanner.close()` al final de cada prueba, el verificador también lo aceptaría, pero este último experimento terminaría con un fallo y un error.

## Alcance de las fixtures

`restock-ignores-reorder-point` pasa sin ser encontrado. La primera prueba retira 2 de las 4 unidades, así que la segunda ve 2, y no las 4 que promete su nombre. Con 2, tanto `<` como `<=` piden reposición. Sin el alcance compartido, ve 4 y encuentra el defecto:

```python
# from practice/m03/fixture-scope/solution/test_restock.py
@pytest.fixture
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=4, reorder_point=4)])
```

```text
$ python practice/check.py m03/fixture-scope --solution
Tests that pass on the correct code: 2
caught  remove-ignores-amount: remove always takes one unit
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Para las tres fixtures:

1. `function`. Compartir sería seguro, porque los productos no cambian, pero la preparación no cuesta casi nada.
2. `module` o `session`. Es lenta, y ninguna prueba la cambia.
3. `function`, aunque sea lenta, porque algunas pruebas la cambian. Una buena respuesta también puede compartir solo los datos lentos que no cambian y construir con ellos un `Stock` nuevo, como hace el ejemplo con `products`.

## Compartir fixtures con conftest.py

Crea `conftest.py` junto a los dos archivos de prueba y mueve ahí la fixture:

```python
# practice/m03/conftest/solution/conftest.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
```

`test_add.py` conserva solo lo que usa, y `test_remove_all.py` no cambia:

```python
# practice/m03/conftest/solution/test_add.py
import pytest

from stockroom.rules import Product


def test_add_rejects_a_repeated_sku(stock):
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))
```

```text
$ python practice/check.py m03/conftest --solution
Tests that pass on the correct code: 2
caught  add-replaces-product: adding a repeated SKU replaces the product
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

El error era "fixture 'stock' not found": una fixture dentro de `test_add.py` no existe para otro archivo.

Sin `low/conftest.py`, `test_low.py` recibiría el `stock` de la carpeta de arriba, con 10 cables. Fallaría, porque `to_restock()` devolvería una lista vacía en lugar de `["CAB-001"]`.

## Archivos temporales con tmp_path

```python
# practice/m03/tmp-path/solution/test_storage.py
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save

MOUSE = Product("MOU-001", "Ratón óptico", quantity=8, reorder_point=5)


def test_load_returns_what_was_saved(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([MOUSE]), path)
    assert load(path).products() == [MOUSE]


def test_accents_are_readable_in_the_file(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([MOUSE]), path)
    assert "Ratón óptico" in path.read_text(encoding="utf-8")
```

```text
$ python practice/check.py m03/tmp-path --solution
Tests that pass on the correct code: 2
caught  save-escapes-accents: save writes accented letters as codes
caught  save-loses-reorder-point: save always writes 0 as the reorder point
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Comparar `products()` con la lista completa incluye el punto de reposición y cualquier campo que se añada en el futuro. En cuanto a los acentos, `load` convierte los códigos de nuevo en letras: el inventario vuelve correcto, aunque el archivo sea difícil de leer. Solo una prueba que lee el texto del archivo ve la diferencia.

## Fábricas de datos

```python
# practice/m03/data-factories/solution/test_products.py
from stockroom.forecast import days_left
from stockroom.rules import Product, needs_restock


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


def test_product_at_its_reorder_point_needs_restock():
    assert needs_restock(make_product(quantity=4, reorder_point=4)) is True


def test_days_left_can_end_in_half_a_day():
    assert days_left(make_product(quantity=7), 2) == 3.5
```

```text
$ python practice/check.py m03/data-factories --solution
Tests that pass on the correct code: 2
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  days-left-rounds: days_left drops the fraction of a day
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

La primera prueba usaba 3 unidades, 10 menos 7, una por debajo del punto de reposición, donde `<` y `<=` coinciden. La segunda usaba 10 unidades y un uso diario de 2, lo que da exactamente 5 días, así que descartar la fracción no cambiaba nada.

También sirven otros valores, como `quantity=5, reorder_point=5`, o 9 unidades con un uso diario de 2, que da 4,5. Una buena respuesta tiene los valores decisivos escritos en la prueba. `needs_restock(remove(make_product(), 6))` también encuentra el defecto, pero quien lee tiene que abrir la fábrica para descubrir que 4 es el punto de reposición.

## Fixtures parametrizadas

```python
# from practice/m03/parametrized-fixtures/solution/test_refusal.py
@pytest.fixture(params=["new", "after_refusal"])
def stock(request):
    stock = make_stock()
    if request.param == "after_refusal":
        with pytest.raises(InsufficientStock):
            stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    return stock
```

```text
$ python practice/check.py m03/parametrized-fixtures --solution
Tests that pass on the correct code: 4
caught  remove-ignores-amount: remove always takes one unit
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

El defecto lo encuentra `test_all_the_cables_can_leave[after_refusal]`. Con él, el pedido rechazado ya se había llevado 2 cables, así que quedan solo 8 y no es posible retirar 10. La misma prueba con `[new]` pasa, porque el inventario nunca rechazó nada. `test_only_the_mouse_needs_restock` pasa en los dos contextos: 8 cables siguen por encima del punto de reposición.

## Aislamiento y orden de las pruebas

Las dos cosas compartidas son el `stock` con alcance `module` y el diccionario `ORDER`, que la segunda prueba cambia:

```python
# practice/m03/isolation-and-order/solution/test_orders.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove_all_takes_the_units(stock):
    stock.remove_all({"CAB-001": 2, "MOU-001": 1})
    assert stock.get("CAB-001").quantity == 8


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10
```

```text
$ python practice/check.py m03/isolation-and-order --solution
Tests that pass on the correct code: 2
caught  remove-ignores-amount: remove always takes one unit
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

El pedido rechazado parte ahora de 10 cables, y no de los 8 que dejaba la otra prueba, y ese es el número que cambia.

Corregir solo el alcance no basta, porque `ORDER` seguiría con 4 ratones después del pedido rechazado. En orden inverso, la otra prueba pediría entonces 4 de los 3 ratones y sería rechazada. Una buena respuesta señala las dos y no depende de hacer una copia ni de limpiar al final de una prueba.

[Volver a la guía](../../../docs/localized/README.es.md)
