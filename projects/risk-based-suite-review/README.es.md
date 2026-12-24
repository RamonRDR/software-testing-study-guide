# Risk-Based Suite Review

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar una suite y defender una estrategia de pruebas basada en riesgo y coste

## Nivel

Senior. Reserva de tres a cuatro horas, y al menos una de ellas para la escritura.

## Prerrequisitos

[Una estrategia de pruebas por riesgo](../../modules/m08/risk-based-strategy/README.es.md), [Revisar pruebas](../../modules/m08/reviewing-tests/README.es.md) y [Mantener y eliminar pruebas](../../modules/m08/test-maintenance/README.es.md). También usas [Valores límite](../../modules/m02/boundary-values/README.es.md), [Cuando hay demasiados mocks](../../modules/m04/too-many-mocks/README.es.md), [Contratos entre capas](../../modules/m05/contract-between-layers/README.es.md) y [Refactorizar con pruebas](../../modules/m08/refactoring-with-tests/README.es.md). Ten el entorno activo y la terminal en la carpeta `stockroom`.

## Escenario

Una tienda en línea ficticia te pide que revises la suite de abajo antes de una temporada de mucho trabajo. Tiene 16 casos, todos en verde, y el equipo se siente seguro. La persona responsable de la tienda quiere un texto corto que diga qué está protegido, qué no lo está y por qué el tiempo se usó donde se usó.

```python
# practice/m09/risk-based-suite-review/start/test_labels.py
import pytest

from stockroom.labels import label
from stockroom.rules import Product


@pytest.mark.parametrize(("name", "text"), [
    ("USB cable", "001 USB CABLE"),
    ("Mouse", "001 MOUSE"),
    ("Keyboard", "001 KEYBOARD"),
    ("USB hub", "001 USB HUB"),
])
def test_shelf_label(name, text):
    assert label(Product("CAB-001", name, quantity=10, reorder_point=4)) == text


def test_box_label():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert label(cable, f=1) == "001 USB CABLE x10"
```

```python
# practice/m09/risk-based-suite-review/start/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize("amount", [1, 2, 3, 4, 5, 6])
def test_paid_order_ships(amount):
    assert decide_order(CABLE, amount, paid=True, backorder_allowed=False) == "ship"


def test_unpaid_order_is_held():
    assert decide_order(CABLE, 3, paid=False, backorder_allowed=False) == "hold"


def test_large_order_is_rejected():
    assert decide_order(CABLE, 500, paid=True, backorder_allowed=False) == "reject"
```

```python
# practice/m09/risk-based-suite-review/start/test_stock.py
from unittest import mock

import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove(stock):
    stock.remove("CAB-001", 3)
    assert stock._products["CAB-001"].quantity == 7


def test_remove_calls_the_rule(stock):
    with mock.patch("stockroom.rules.remove") as remove:
        stock.remove("CAB-001", 3)
    remove.assert_called_once()


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10
```

Esto es lo que averiguaste al hablar con el equipo:

1. **Pedidos con varios productos.** El programa de ventas los envía a la base de datos, `SqliteStock`. El mes pasado dos pedidos rechazados dejaron mal las existencias, y nadie lo supo hasta el recuento, tres semanas después.
2. **Cajas para el proveedor.** `boxes_to_order` se reescribió este mes. Una caja de menos detiene el empaquetado durante días. Una caja de más solo ocupa espacio.
3. **Decisión sobre un pedido.** `decide_order` no cambia desde hace dos años. Un pedido sin pagar que se envía es dinero perdido. En una promoción la tienda suele vender las últimas unidades, y un pedido rechazado por error es una venta que nadie sabe que se perdió.
4. **Etiquetas.** El código es antiguo y no cambia. La persona que está en el estante ve enseguida una etiqueta errónea.
5. **Inventario en memoria.** La tableta del almacén usa `Stock`. Un colega está cambiando la estructura de `stock.py` esta semana, sin cambiar lo que hace. La nueva versión está lista, y dos pruebas de la suite fallan con ella.
6. **Previsión.** `days_left` aparece en una pantalla. Nadie decide nada con ella.

Dos personas leen cada cambio en la suite, así que el equipo acepta como máximo 12 casos hasta la próxima revisión, dentro de tres meses.

## Requisitos

1. Revisa cada prueba de los tres archivos. Para cada una, escribe qué protege y una decisión: conservar, cambiar, unir o eliminar, con el motivo.
2. Escribe una tabla de riesgos para los seis hechos, con impacto, probabilidad y decisión. Cada "alto" necesita un hecho.
3. Escribe una estrategia de 200 palabras como máximo: qué se prueba primero, en qué nivel, qué queda fuera, cuánto costará la suite y cuándo la vuelve a mirar el equipo.
4. Cambia la suite para que siga tu estrategia. Tiene como máximo 12 casos, según los cuenta pytest.
5. La suite pasa con el Stockroom original y también con la nueva versión de `stock.py`. No depende de la estructura interna del código.
6. La suite detecta los defectos plantados. Solo están en lo que los hechos muestran como importante.
7. La estrategia y la suite concuerdan. Una prueba sin una línea en la tabla, o una línea que dice "primero" sin una prueba, pide una corrección en una de las dos.

## Cómo empezar

La suite está en `practice/m09/risk-based-suite-review/start`. Este proyecto trae la carpeta `code` ya hecha: `code/stock.py` es la nueva versión de tu colega. No la cambies. Ejecuta la suite como está, con esa versión:

```bash
python practice/check.py m09/risk-based-suite-review --run
```

Dos pruebas fallan. Antes de corregirlas, decide de quién es el problema. Las docstrings de `code/stock.py` prometen lo mismo que antes. ¿Qué suponían las dos pruebas?

Escribe la revisión y la tabla antes de escribir ninguna prueba. Es tentador empezar por el código, pero entonces la estrategia solo describe lo que ya hiciste. Cuando la tabla esté lista, pregunta en cada línea si alguna prueba notaría hoy ese fallo. En una línea sobre `decide_order`, mira los valores y no el número de casos.

## Comprueba tu trabajo

```bash
python practice/check.py m09/risk-based-suite-review
```

El verificador ejecuta pruebas de aceptación fijas con `code/stock.py`, para mostrar que la nueva versión sigue las reglas, y después ejecuta tu suite con ella. Mientras la suite dependa de la estructura interna, el mensaje es `your suite must also pass on your code`. Aquí, "your code" es la versión de tu colega. Después planta cinco defectos en el Stockroom original.

El verificador muestra el número de casos, pero no rechaza más de 12. No puede decir si una prueba que eliminaste era importante, y no lee la estrategia. Si un defecto sale como `MISSED`, vuelve a la tabla antes de escribir la prueba: ¿el riesgo estaba ahí, y tenía una decisión?

Valora los textos con la rúbrica. Si puedes, da la estrategia a alguien que no programa y pregúntale qué riesgo aceptó el equipo. Después compara con la [solución](solution/README.es.md).

## Rúbrica

| Criterio | Todavía no | Bien | Muy bien |
|---|---|---|---|
| Tabla de riesgos | Casi todo es "alto" | Cada valor tiene un hecho del escenario | El orden entre las líneas es claro, y se dice qué hecho lo cambiaría |
| Revisión de las pruebas | Dice que una prueba es buena o mala | Dice qué protege cada prueba y por qué se queda, cambia o se va | Muestra una protección que parecía existir y no existía |
| Estrategia | Describe las herramientas o el número de pruebas | Dice qué va primero, qué queda fuera y por qué | Una persona que no programa entiende el riesgo aceptado |
| Suite | Tiene más casos que el límite, o repite el mismo tipo de entrada | Hasta 12 casos, y cada uno puede fallar por su propio motivo | Cada caso tiene una línea en la tabla, y la nueva estructura de `stock.py` no cambia ninguna prueba |
| Honestidad | Dice que ahora la tienda está segura | Dice qué no se probó | Dice cómo notaría el equipo un fallo en lo que quedó fuera |

## Extensiones

1. El equipo te da dos casos más. ¿Dónde los usas, y qué te haría cambiar de opinión?
2. Un colega propone un objetivo del 95% de cobertura en lugar de la estrategia. Ejecuta la suite inicial con la cobertura de `stockroom/orders.py` y usa el resultado en tu respuesta.
3. Tres meses después, el proveedor empieza a vender unidades sueltas, y ahora un lector automático lee las etiquetas. ¿Qué líneas de la tabla cambian?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
