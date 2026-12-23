# Tablas de decisión

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Cubrir las combinaciones de condiciones que cambian un resultado

## Prerrequisitos

[Pruebas parametrizadas](../parametrization/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Algunos resultados dependen de varias condiciones juntas. Probar cada condición por separado no basta, porque el defecto puede estar en una combinación.

Una tabla de decisión enumera las combinaciones. Las primeras columnas son las condiciones, la última es el resultado, y cada fila es un caso. Con tres condiciones de sí o no, hay 2 × 2 × 2 = 8 filas.

Muchas veces, una condición no importa en algunas filas. Un guion lo marca, y las filas con el mismo resultado se pueden unir. La tabla queda más corta y más fácil de discutir con quien decide la regla. Pero el guion también es una promesa: "esta condición no cambia nada aquí". Si romper esa promesa costara mucho, prueba la fila con los dos valores.

## Ejemplos

La regla completa de `decide_order`. Un "backorder" es un pedido que espera la llegada de más existencias:

```python
# from stockroom/orders.py
def decide_order(product, amount, *, paid, backorder_allowed):
    """Return "ship", "hold", "backorder" or "reject".

    With enough stock, a paid order ships and an unpaid one is held.
    Without enough stock, the order waits as a backorder when that is allowed
    and is rejected when it is not. Payment does not matter in that case.
    """
    _require_whole_number("amount", amount, minimum=1)
    if amount <= product.quantity:
        return "ship" if paid else "hold"
    return "backorder" if backorder_allowed else "reject"
```

En forma de tabla, con las decisiones enviar, retener, esperar y rechazar:

| Existencias suficientes | Pagado | Puede esperar | Decisión |
|---|---|---|---|
| sí | sí | - | `"ship"` |
| sí | no | - | `"hold"` |
| no | - | sí | `"backorder"` |
| no | - | no | `"reject"` |

Ocho combinaciones se convirtieron en cuatro filas. En la prueba, cada guion necesita un valor, y aquí es siempre `True`:

```python
# practice/m02/decision-tables/example/test_four_rules.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "decision"), [
    pytest.param(10, True, True, "ship", id="enough, paid"),
    pytest.param(10, False, True, "hold", id="enough, unpaid"),
    pytest.param(11, True, True, "backorder", id="short, backorder allowed"),
    pytest.param(11, True, False, "reject", id="short, no backorder"),
])
def test_decision(amount, paid, backorder_allowed, decision):
    assert decide_order(CABLE, amount, paid=paid,
                        backorder_allowed=backorder_allowed) == decision
```

Las cantidades 10 y 11 son los dos vecinos del límite de las existencias, así que cada fila también prueba el límite.

## Resultados esperados

```text
$ python -m pytest -q practice/m02/decision-tables/example
....                                                                     [100%]
4 passed in 0.02s
```

Cada decisión aparece una vez. Ahora lee otra vez la tercera fila. Dice que el pago no importa cuando faltan existencias, pero la prueba solo usó un pedido pagado. Si alguien escribiera que el pedido también debe estar pagado para esperar, estas cuatro pruebas seguirían pasando.

## Errores comunes

Cambiar una condición a la vez a partir de un solo pedido: los resultados que exigen dos cambios nunca aparecen. Unir filas porque el código lo hace así: únelas porque la regla lo dice. Dejar fuera una combinación que "no puede ocurrir" sin anotar el motivo. Hacer una tabla con diez condiciones: con tantas filas, divide antes la regla.

## Seguridad

Con cada condición más, el número de filas se duplica. Si no puedes probarlas todas, anota cuáles quedaron fuera, para que nadie lea la tabla como completa.

## Actividad guiada

Esta suite parte de un pedido y cambia una condición a la vez:

```python
# practice/m02/decision-tables/start/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "decision"), [
    # Start from one order and change one condition at a time.
    pytest.param(10, True, True, "ship", id="starting order"),
    pytest.param(10, False, True, "hold", id="not paid"),
    pytest.param(10, True, False, "ship", id="no backorder"),
    pytest.param(11, True, True, "backorder", id="not enough stock"),
])
def test_decision(amount, paid, backorder_allowed, decision):
    assert decide_order(CABLE, amount, paid=paid,
                        backorder_allowed=backorder_allowed) == decision
```

¿Qué decisión no ve nunca? En `practice/m02/decision-tables/start/test_orders.py`, cambia los casos por las ocho combinaciones, sin unir filas. Toma cada decisión esperada de la tabla de arriba, no del código. Después ejecuta:

```bash
python practice/check.py m02/decision-tables
```

¿Cuál de tus filas encuentra el defecto que exige el pago para que el pedido espere? Compara con la [respuesta](../answers/README.es.md#tablas-de-decisión).

## Resumen

Cuando las condiciones actúan juntas, escribe la tabla antes que las pruebas. Une filas solo donde la regla dice que una condición no importa, y prueba esa afirmación donde un error costaría mucho.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Pruebas parametrizadas](../parametrization/README.es.md) · [Siguiente: Entradas inválidas y casos negativos](../negative-cases/README.es.md)
