# Contratos entre capas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ejecutar un mismo conjunto de pruebas contra un fake y la implementación real

## Prerrequisitos

[Probar una API pequeña](../api-tests/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

En M04, un fake ocupó el lugar de la dependencia real. Eso solo funciona mientras el fake se comporta como la real. Si llegan a ser distintos, las pruebas que usan el fake pasan, y el programa falla.

Un contrato es lo que el código que usa una parte puede esperar de ella: qué métodos existen, qué devuelven y qué errores generan. Una prueba de contrato comprueba solo eso. La escribes una vez y la ejecutas contra todas las implementaciones, el fake y la real. Si pasa para las dos, el fake merece confianza en las demás pruebas, en todo lo que comprueba el contrato.

La herramienta ya la conoces de M03: una fixture con parámetros, donde cada parámetro es una implementación. Las pruebas no saben cuál recibieron.

## Ejemplos

Las alertas de Stockroom necesitan un historial: `record` guarda que un producto tuvo una alerta un día, y `was_sent` dice si la tuvo. `SqliteHistory` es el real. El fake de aquí tiene un error a propósito:

```python
# practice/m05/contract-between-layers/example/test_history_contract.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.database import SqliteHistory

FRIDAY = date(2027, 1, 15)
SATURDAY = date(2027, 1, 16)


class FakeHistory:
    # Wrong on purpose: it forgets the day.
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return sku in self.sent

    def record(self, sku, day):
        self.sent.add(sku)


@pytest.fixture(params=["fake", "sqlite"])
def history(request):
    if request.param == "fake":
        yield FakeHistory()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteHistory(connection)


def test_recorded_alert_was_sent(history):
    history.record("CAB-001", FRIDAY)
    sent = history.was_sent("CAB-001", FRIDAY)
    assert sent is True


def test_alert_counts_only_for_its_day(history):
    history.record("CAB-001", FRIDAY)
    sent = history.was_sent("CAB-001", SATURDAY)
    assert sent is False
```

```bash
python -m pytest -q --tb=short practice/m05/contract-between-layers/example
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m05/contract-between-layers/example
..F.                                                                     [100%]
=================================== FAILURES ===================================
___________________ test_alert_counts_only_for_its_day[fake] ___________________
practice/m05/contract-between-layers/example/test_history_contract.py:44: in test_alert_counts_only_for_its_day
    assert sent is False
E   assert True is False
=========================== short test summary info ============================
FAILED practice/m05/contract-between-layers/example/test_history_contract.py::test_alert_counts_only_for_its_day[fake]
1 failed, 3 passed in 0.03s
```

La misma prueba pasa con `[sqlite]` y falla con `[fake]`. El nombre del fallo dice qué lado está mal: el fake responde que la alerta del viernes también se envió el sábado. Con este fake, las alertas no envían nada el sábado, pero el programa real sí. Una prueba que no esperara ningún mensaje el sábado pasaría aquí y estaría equivocada.

La corrección está en el fake: guardar el par `(sku, day)` en lugar de solo el `sku`.

## Errores comunes

Cambiar la prueba de contrato para que pase el fake: primero decide qué comportamiento es el correcto, y aquí decide el real. Probar detalles de un lado, como las tablas o el atributo `sent`: eso no forma parte del contrato. Escribir `if` en la prueba para cada implementación: si deben comportarse de forma distinta, no es un solo contrato. Confiar en un fake en lo que el contrato no comprueba: añade antes el caso al contrato.

## Seguridad

Ejecuta el lado real contra algo que la prueba crea, como SQLite en memoria. Cuando el lado real es un servicio de otra empresa, una prueba de contrato puede costar dinero o cambiar datos, así que usa solo el entorno de pruebas que ofrece la empresa.

## Actividad guiada

`Stock` guarda los productos en memoria, y `SqliteStock` promete las mismas operaciones y los mismos errores. Eso hace de `Stock` un buen fake para pruebas que necesitan un inventario, pero no una base. En la carpeta start, las pruebas se ejecutan solo contra `Stock`:

```python
# practice/m05/contract-between-layers/start/test_stock_contract.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


@pytest.fixture
def stock():
    return Stock()


def test_repeated_sku_is_refused(stock):
    stock.add(CABLE)
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(CABLE)


def test_products_are_in_sku_order(stock):
    stock.add(MOUSE)
    stock.add(CABLE)
    assert stock.products() == [CABLE, MOUSE]


def test_refused_order_changes_nothing(stock):
    stock.add(CABLE)
    stock.add(MOUSE)
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.products() == [CABLE, MOUSE]
```

Ejecuta el verificador y mira qué defectos pasan sin ser encontrados:

```bash
python practice/check.py m05/contract-between-layers
```

Cambia solo la fixture y los imports, para que las tres pruebas se ejecuten contra las dos implementaciones. No copies ninguna prueba. Después responde: ¿cuáles de estos puntos pertenecen al contrato de las dos?

1. Un SKU desconocido genera `UnknownProduct`.
2. Los productos siguen ahí después de cerrar la conexión.
3. La tabla rechaza una cantidad negativa.

Compara con la [respuesta](../answers/README.es.md#contratos-entre-capas).

## Resumen

Ejecuta las mismas pruebas contra el fake y la implementación real. Una diferencia aparece como un fallo con el nombre del lado, antes de que el fake pueda esconder un defecto.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Probar una API pequeña](../api-tests/README.es.md) · [Siguiente: Pruebas de integración rápidas y fiables](../reliable-integration/README.es.md)
