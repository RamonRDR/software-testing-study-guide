# Valores límite

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Probar los valores en el límite y junto a cada límite de una regla

## Prerrequisitos

[Particiones de equivalencia](../equivalence-partitions/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Un límite es el punto donde termina un grupo y empieza el siguiente. Ahí es donde la gente escribe `<` en lugar de `<=`, u olvida sumar 1. Un defecto así cambia la respuesta para un solo valor, y un caso del medio del grupo nunca lo nota.

Para cada límite, prueba dos vecinos: el último valor de un lado y el primer valor del otro. Con números enteros, están a una unidad de distancia.

Una regla puede tener límites que su frase principal no menciona, como la cantidad más pequeña aceptada. Busca expresiones como "al menos", "como máximo", "más que" y "hasta", y cada comparación en el código.

## Ejemplos

La regla de `remove`: al menos una unidad, y nunca más que las existencias. Con 10 unidades hay dos límites, uno entre 0 y 1 y otro entre 10 y 11. Ahora supón que alguien escribe `amount >= product.quantity` en la comprobación que rechaza, donde el código correcto tiene `amount > product.quantity`:

| Cantidad | Código correcto | Con el defecto |
|---|---|---|
| 0 | `ValueError` | `ValueError` |
| 1 | Quedan 9 unidades | Quedan 9 unidades |
| 4 | Quedan 6 unidades | Quedan 6 unidades |
| 10 | Quedan 0 unidades | `InsufficientStock` |
| 11 | `InsufficientStock` | `InsufficientStock` |
| 25 | `InsufficientStock` | `InsufficientStock` |

Solo cambia la fila del 10. Los casos de la lección anterior, 4 y 25, representan bien a sus grupos y no notan este defecto. Los cuatro vecinos:

```python
# practice/m02/boundary-values/example/test_remove_boundaries.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_zero_units_are_refused():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        remove(CABLE, 0)


def test_one_unit_is_taken():
    assert remove(CABLE, 1).quantity == 9


def test_the_whole_stock_is_taken():
    assert remove(CABLE, 10).quantity == 0


def test_one_unit_above_the_stock_is_refused():
    with pytest.raises(InsufficientStock, match="CAB-001 has 10 units, cannot remove 11"):
        remove(CABLE, 11)
```

## Resultados esperados

```text
$ python -m pytest -q practice/m02/boundary-values/example
....                                                                     [100%]
4 passed in 0.01s
```

Cada prueba vigila un lado de un límite. Si falla una sola, sabes qué comparación leer y en qué dirección se movió.

## Errores comunes

Probar solo el valor en el límite: el vecino del otro lado encuentra el error opuesto. Probar una unidad antes y una después y olvidar el propio límite. Encontrar el límite superior y olvidar el inferior. Copiar el límite del código: si el código tiene el número equivocado, la prueba también lo tendrá.

## Seguridad

Algunos límites tienen un costo, como el tamaño de un archivo o el espacio en disco. Prueba la regla con un límite pequeño en lugar de llenar el disco.

## Actividad guiada

`decide_order`, en `stockroom/orders.py`, dice qué hacer con un pedido. Recibe dos condiciones más, `paid` (pagado) y `backorder_allowed` (puede esperar existencias), que son el tema de una lección posterior. Aquí quedan fijas en la función auxiliar `decide`, y la regla pasa a ser: el pedido se envía (`"ship"`) cuando hay existencias suficientes y se rechaza (`"reject"`) cuando no las hay. Como en las otras reglas, la cantidad es de al menos una unidad.

```python
# practice/m02/boundary-values/start/test_order_amount.py
from stockroom.orders import decide_order
from stockroom.rules import Product

MOUSE = Product("MOU-001", "Mouse", quantity=6, reorder_point=2)


def decide(amount):
    return decide_order(MOUSE, amount, paid=True, backorder_allowed=False)


def test_a_small_order_ships():
    assert decide(3) == "ship"


def test_a_large_order_is_rejected():
    assert decide(20) == "reject"
```

Las dos pruebas pasan y no encuentran ninguno de los cuatro defectos plantados. Anota los dos límites, cambia las pruebas de `practice/m02/boundary-values/start/test_order_amount.py` por los cuatro vecinos y ejecuta:

```bash
python practice/check.py m02/boundary-values
```

Mira la lista de defectos: ¿cuál de tus pruebas encuentra cada uno? Compara con la [respuesta](../answers/README.es.md#valores-límite).

## Resumen

Los defectos se concentran donde termina un grupo y empieza otro. Para cada límite, prueba el último valor de un lado y el primero del otro.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Particiones de equivalencia](../equivalence-partitions/README.es.md) · [Siguiente: Pruebas parametrizadas](../parametrization/README.es.md)
