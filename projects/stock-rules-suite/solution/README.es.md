# Stock Rules Suite: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

Un archivo para cada función. Las pruebas de `receive`:

```python
# practice/m09/stock-rules-suite/solution/test_receive.py
import pytest

from stockroom.rules import Product, receive

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_the_amount_and_keeps_the_other_fields():
    expected = Product("CAB-001", "USB cable", quantity=35, reorder_point=4)
    assert receive(CABLE, 25) == expected


def test_receive_accepts_one_unit():
    assert receive(CABLE, 1).quantity == 11


def test_receive_refuses_zero_units():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        receive(CABLE, 0)
```

Las pruebas de `remove`, que tiene dos límites:

```python
# practice/m09/stock-rules-suite/solution/test_remove.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_remove_takes_the_amount_and_keeps_the_other_fields():
    expected = Product("CAB-001", "USB cable", quantity=6, reorder_point=4)
    assert remove(CABLE, 4) == expected


def test_remove_accepts_one_unit():
    assert remove(CABLE, 1).quantity == 9


def test_remove_accepts_the_whole_stock():
    assert remove(CABLE, 10).quantity == 0


def test_remove_refuses_one_unit_above_the_stock():
    message = "CAB-001 has 10 units, cannot remove 11"
    with pytest.raises(InsufficientStock, match=message):
        remove(CABLE, 11)


def test_remove_refuses_zero_units():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        remove(CABLE, 0)
```

Y las pruebas del punto de reposición:

```python
# practice/m09/stock-rules-suite/solution/test_restock.py
from stockroom.rules import Product, needs_restock


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_one_unit_below_the_reorder_point_needs_restock():
    assert needs_restock(cable(3))


def test_the_reorder_point_itself_needs_restock():
    assert needs_restock(cable(4))


def test_one_unit_above_the_reorder_point_does_not_need_restock():
    assert not needs_restock(cable(5))
```

## Resultado esperado

```text
$ python practice/check.py m09/stock-rules-suite --solution
Tests that pass on the correct code: 11
caught  receive-ignores-amount: receive always adds one unit
caught  m09-receive-refuses-one-unit: receive needs at least two units
caught  m01-receive-accepts-zero: receive accepts zero units
caught  remove-ignores-amount: remove always takes one unit
caught  remove-rejects-last-unit: remove refuses to empty the stock
caught  m09-remove-lets-one-too-many: one unit above the stock is not refused as such
caught  m09-remove-accepts-zero: remove accepts zero units
caught  m09-restock-only-at-the-point: a product below its reorder point is not listed
caught  m09-restock-one-early: one unit above the reorder point needs restock
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
Planted defects caught: 10 of 10
This does not prove that the suite is complete.
```

Tu número de pruebas puede ser distinto. Lo que importa es que cada límite tenga dos vecinos y que puedas decir por qué existe cada prueba.

## Decisiones

**Los casos salieron de una lista.** Esta es la que está detrás de la solución, para un producto con 10 unidades y punto de reposición 4:

| Regla | Caso común | Límite y sus vecinos |
|---|---|---|
| `receive`: al menos 1 | 25 da 35 | 0 se rechaza, 1 da 11 |
| `remove`: al menos 1 | 4 da 6 | 0 se rechaza, 1 da 9 |
| `remove`: nunca más que las existencias | 4 da 6 | 10 da 0, 11 se rechaza |
| `needs_restock`: en el punto o por debajo | 3 dice que sí | 4 dice que sí, 5 dice que no |

**Once unidades, no cincuenta.** Con el defecto `m09-remove-lets-one-too-many`, un pedido de 50 unidades se sigue rechazando bien. Solo el 11 muestra el problema: la comprobación de `remove` lo deja pasar, y entonces `Product` rechaza una cantidad de -1 con `ValueError`. Una prueba que esperase cualquier excepción quedaría satisfecha. Esta espera `InsufficientStock`, porque quien llama a `remove` trata ese error de otra manera.

**El punto de reposición tiene tres pruebas.** Dos vecinos, 4 y 5, bastan para el límite. La cantidad 3 representa a todos los productos por debajo del punto, y es el caso común de esta regla. Un defecto que acepta solo el número exacto, `==` en lugar de `<=`, pasa con 4 y 5 y falla con 3.

**Una prueba para cada operación compara el producto entero.** Las pruebas originales miraban solo la cantidad. Comparar con un `Product` completo comprueba la última regla de la lista en una línea. Las pruebas de límites siguen mirando solo la cantidad, porque ese es su tema, y un fallo allí es más corto de leer.

**Las pruebas de un archivo comparten el producto `CABLE`.** Es seguro porque un `Product` no se puede cambiar: cada operación devuelve uno nuevo. Con un objeto que cambia, cada prueba necesitaría el suyo.

**Alternativas rechazadas:**

- Una prueba larga para cada función. El primer fallo ocultaría los demás, y el informe diría menos.
- Un cálculo en el valor esperado, como `CABLE.quantity + 25`. Repite el código, y quien comete dos veces el mismo error ve una prueba en verde.
- Más casos comunes, como 2, 3 y 7. Pertenecen al mismo grupo que el 4, así que añaden tiempo y ninguna protección.
- Pruebas con texto o `None` como cantidad. Son útiles, pero no están en las reglas de este proyecto. El próximo proyecto trata de la validación.

## Extensiones

**1. Pruebas parametrizadas.** Los tres casos del punto de reposición tienen la misma acción y el mismo tipo de comprobación, así que caben en una prueba. El rechazo de cero unidades es igual para las dos operaciones y también cabe:

```python
# practice/m09/stock-rules-suite/extension/test_unit_cases.py
import pytest

from stockroom.rules import Product, needs_restock, receive, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize("operation", [receive, remove])
def test_zero_units_are_refused(operation):
    with pytest.raises(ValueError, match="amount must be at least 1"):
        operation(CABLE, 0)


@pytest.mark.parametrize(("quantity", "expected"), [
    pytest.param(3, True, id="one below"),
    pytest.param(4, True, id="at the point"),
    pytest.param(5, False, id="one above"),
])
def test_restock_around_the_reorder_point(quantity, expected):
    product = Product("CAB-001", "USB cable", quantity, reorder_point=4)
    assert needs_restock(product) is expected
```

Deja el rechazo de 11 unidades separado del rechazo de 0: el error es distinto, y el motivo también. Una prueba parametrizada que necesita un `if` para decidir qué comprobar son, en realidad, dos pruebas.

**2. Un defecto plantado por ti.** Haz la copia junto a la carpeta de la guía y trabaja solo en ella:

```bash
python -c "import shutil; shutil.copytree('.', '../../planted')"
cd ../../planted
python -m pytest -q practice/m09/stock-rules-suite/start
```

En la copia, el final de `receive` queda así:

```python
return replace(product, quantity=product.quantity + amount, reorder_point=0)
```

Si solo se comprueba la cantidad, todas las pruebas pasan. La comparación con el producto entero falla, porque el resultado tiene punto de reposición 0 donde se esperaba 4. En el uso real, este producto saldría de la lista de reposición en cuanto alguien recibiera una entrega. Al terminar, vuelve a la carpeta `stockroom` de la guía y borra `planted`.

**3. La propiedad.**

```python
# practice/m09/stock-rules-suite/extension/test_round_trip.py
from stockroom.rules import Product, receive, remove


def test_removing_what_was_received_returns_the_same_product():
    for stock in range(4):
        product = Product("CAB-001", "USB cable", stock, reorder_point=4)
        for amount in range(1, 6):
            assert remove(receive(product, amount), amount) == product
```

La propiedad nunca puede encontrar un defecto que se equivoca igual en los dos sentidos, ni uno que esté fuera de las dos funciones. Los tres defectos de `needs_restock` son invisibles para ella. También lo son los dos que aceptan cero y el que deja pasar una unidad de más, porque el bucle solo usa cantidades que las dos funciones deben aceptar. Una propiedad complementa los ejemplos con resultado exacto. No los sustituye.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
