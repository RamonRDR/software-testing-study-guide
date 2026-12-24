# Mantener y eliminar pruebas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decidir cuándo actualizar, unir o eliminar una prueba y explicar la decisión

## Prerrequisitos

[La suite en la CI](../suite-in-ci/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Las pruebas son código, y cada una cuesta algo: tiempo para ejecutarla, tiempo para leerla y trabajo cada vez que cambia el programa. Una suite necesita cuidado, y a veces el mejor cuidado es eliminar una prueba.

Cuando una prueba te moleste, primero averigua por qué existe. Después elige:

- **Actualizar**, cuando la regla cambió a propósito. La prueba tiene razón al fallar, porque registra la regla antigua. Confirma la regla nueva, cambia la expectativa y conserva la prueba.
- **Unir**, cuando otra prueba comprueba la misma regla con el mismo tipo de entrada. Conserva la más clara, o junta los casos si cada uno aporta algo.
- **Eliminar**, cuando la regla ya no existe, o cuando la prueba no encuentra ningún defecto que otra no encuentre ya.
- **Ninguna de las tres**, cuando no sabes por qué falla. Un fallo sin explicación es información. Investiga primero.

Antes y después de unir o eliminar, planta defectos. Si se encuentran los mismos, tienes evidencia de que no se perdió protección. Solo vale para los defectos que plantaste, así que lee también la regla.

Escribe el motivo en el mensaje del commit. "Remove tests" no dice nada. "Remove the test of six units: the one of five checks the same rule" se puede revisar.

## Ejemplos

Tres pruebas de `receive`, escritas en días diferentes:

```python
# practice/m08/test-maintenance/example/test_before.py
from stockroom.rules import Product, receive


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_receive():
    assert receive(cable(10), 5).quantity == 15


def test_receive_other_amount():
    assert receive(cable(10), 6).quantity == 16


def test_receive_returns_a_product():
    assert isinstance(receive(cable(10), 5), Product)
```

| Prueba | ¿Qué defecto encuentra solo ella? | Decisión |
|---|---|---|
| `test_receive` | Ninguno que la segunda no encuentre | Conservar una de las dos, con un nombre mejor |
| `test_receive_other_amount` | Ninguno. 5 y 6 unidades son el mismo tipo de entrada | Unir con la primera |
| `test_receive_returns_a_product` | Ninguno. Sin un producto, `.quantity` en la primera prueba fallaría | Eliminar |

Queda una prueba, con el nombre de la regla:

```python
# from practice/m08/test-maintenance/example/test_after.py
def test_received_units_are_added():
    assert receive(cable(10), 5).quantity == 15
```

## Resultados esperados

```text
$ python -m pytest -q practice/m08/test-maintenance/example/test_before.py
...                                                                      [100%]
3 passed in 0.01s
```

```text
$ python -m pytest -q practice/m08/test-maintenance/example/test_after.py
.                                                                        [100%]
1 passed in 0.01s
```

El número de pruebas bajó de 3 a 1. La protección no bajó. Con el defecto plantado `receive-ignores-amount`, en el que `receive` siempre suma una unidad, las dos primeras pruebas del archivo antiguo fallan juntas, la tercera pasa, y la prueba del archivo nuevo también falla.

Dos pruebas parecidas no siempre están repetidas. Para `needs_restock`, 3 y 4 unidades con un punto de reposición de 4 son casos diferentes, porque solo uno de ellos está en el límite.

## Errores comunes

Eliminar una prueba porque falla. Cambiar el valor esperado por el obtenido sin preguntar si la regla cambió de verdad: eso convierte un defecto en regla. Guardarlo todo "por si acaso", hasta que nadie lea la suite. Eliminar muchas pruebas en un solo commit, junto con un cambio en el programa.

## Seguridad

Elimina pruebas en un commit solo para ellas. Si más tarde surge una duda, el historial muestra qué comprobaba la prueba y por qué se fue, y un comando la trae de vuelta.

## Actividad guiada

En el pasado, Stockroom guardaba las últimas unidades en el estante: un pedido de todas las existencias se rechazaba. La regla cambió a propósito, y hoy `decide_order` dice:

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

Nadie cuidó de la suite:

```python
# practice/m08/test-maintenance/start/test_decisions.py
from stockroom.orders import decide_order
from stockroom.rules import Product


def decide(amount, paid=True, backorder_allowed=False):
    """Decide an order for a cable with 10 units in stock."""
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    return decide_order(cable, amount, paid=paid, backorder_allowed=backorder_allowed)


def test_paid_order():
    assert decide(3) == "ship"


def test_paid_order_with_four_units():
    assert decide(4) == "ship"


def test_the_last_unit_stays_on_the_shelf():
    assert decide(10) == "reject"


def test_the_decision_is_text():
    assert isinstance(decide(3), str)


def test_an_unpaid_order_is_held():
    assert decide(3, paid=False) == "hold"


def test_an_order_above_the_stock_can_wait():
    assert decide(11, backorder_allowed=True) == "backorder"


def test_an_order_above_the_stock_is_rejected():
    assert decide(11) == "reject"
```

```bash
python practice/check.py m08/test-maintenance
```

1. El verificador se detiene, porque una prueba falla con el código correcto. ¿Actualizarla, unirla o eliminarla? ¿Qué se perdería con cada elección?
2. Decide qué hacer con las demás pruebas: conservar, actualizar, unir o eliminar. Escribe una frase con el motivo para cada una que cambies.
3. Ejecuta el verificador hasta que se encuentren todos los defectos. Después borra la prueba que corregiste en el paso 1 y ejecútalo de nuevo. ¿Qué dice el verificador? Vuelve a poner la prueba.

Compara con la [respuesta](../answers/README.es.md#mantener-y-eliminar-pruebas).

## Resumen

Actualiza cuando la regla cambió, une cuando dos pruebas dicen lo mismo, elimina cuando no se escaparía ningún defecto. Muestra la evidencia y escribe el motivo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: La suite en la CI](../suite-in-ci/README.es.md)
