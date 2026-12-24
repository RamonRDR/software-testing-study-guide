# Flaky Suite Rescue: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

Estas son las causas. El orden es aquel en el que suelen aparecer:

| Causa | Dónde | Evidencia | Cómo hacerla aparecer siempre |
|---|---|---|---|
| Estado compartido que una prueba necesita | `HISTORY`: la segunda alerta solo queda vacía porque otra prueba registró la primera | Falla sola, siempre con los mismos dos SKU | Ejecutarla sola |
| Estado compartido que una prueba ensucia | `STOCK` y `MESSAGES`: la entrega del ratón cambia lo que contiene el mensaje | La prueba del mensaje falla cuando va antes de la entrega | Ejecutarla sola |
| Orden de un conjunto | `skus_sent` une los elementos de un conjunto | Los mismos dos SKU, a veces en el otro orden | Fijar `PYTHONHASHSEED`, o dejar que lo haga el verificador |
| Azar | `test_a_reference_has_the_date_and_a_number` espera 0791, el cuarto número después de la semilla de otra prueba | Sola, el número es otro en casi todas las ejecuciones | Ejecutarla sola |
| Reloj | `date.today()` se lee más de una vez en la misma comprobación | Ninguna en una ejecución normal. Se encuentra leyendo | Dar dos fechas distintas, como a medianoche |

El estado compartido escondía el orden del conjunto. Mientras la entrega iba antes, solo un SKU necesitaba reposición, y un conjunto con un elemento solo tiene un orden. Con un inventario nuevo para cada prueba hay dos SKU, y aparece la segunda causa.

```python
# practice/m09/flaky-suite-rescue/solution/test_alerts.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock

FRIDAY = date(2027, 1, 15)


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.fixture
def history():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteHistory(connection)


@pytest.fixture
def messages():
    return []


@pytest.fixture
def send(messages):
    def send(subject, text):
        messages.append(text)
    return send


def broken_send(subject, text):
    raise ConnectionRefusedError("server is down")


def test_a_delivery_takes_the_mouse_off_the_list(stock):
    stock.receive("MOU-001", 5)
    assert stock.to_restock() == ["KEY-001"]


def test_a_failed_alert_is_not_in_the_history(stock, history):
    notify(stock, broken_send, history, FRIDAY)
    assert not history.was_sent("KEY-001", FRIDAY)


def test_the_message_has_the_low_products(stock, history, messages, send):
    notify(stock, send, history, FRIDAY)
    assert messages == ["KEY-001\nMOU-001"]


def test_the_second_alert_of_the_day_sends_nothing(stock, history, messages, send):
    notify(stock, send, history, FRIDAY)
    messages.clear()
    assert notify(stock, send, history, FRIDAY) == []
    assert messages == []
```

```python
# practice/m09/flaky-suite-rescue/solution/test_references.py
import random
from datetime import date

from stockroom.references import new_reference


def fifth_of_january():
    return date(2027, 1, 5)


class SmallNumber:
    """Chance under control: the choice is always the same small number."""

    def randrange(self, stop):
        return 42


def test_the_same_seed_gives_the_same_reference():
    first = new_reference(fifth_of_january, random.Random(7))
    assert new_reference(fifth_of_january, random.Random(7)) == first


def test_a_reference_has_the_date_and_four_digits():
    assert new_reference(fifth_of_january, SmallNumber()) == "ORD-20270105-0042"
```

`test_two_references_are_different` se eliminó. `new_reference` no promete referencias distintas: elige un número entre 10 000, así que dos pueden ser iguales, y la prueba fallaría más o menos una vez cada 10 000 ejecuciones. Si la tienda necesita referencias únicas, falta esa regla en el código, y el equipo debe saberlo. Una prueba que casi siempre pasa no la garantiza.

## Resultado esperado

```text
$ python practice/check.py m09/flaky-suite-rescue --solution
Tests that pass on the correct code: 6
caught  alert-repeats: the same product is sent again on the same day
caught  alert-recorded-before-sending: an alert that failed is recorded as sent
caught  reference-drops-zeros: a small number loses its zeros on the left
caught  m04-reference-swaps-day-and-month: the reference has the day before the month
Planted defects caught: 4 of 4
This does not prove that the suite is complete.
```

Son seis pruebas, una menos que antes, y los cuatro defectos se siguen detectando.

## Decisiones

**Una fixture para cada objeto, y ninguna limpieza entre pruebas.** Vaciar `MESSAGES` al principio de cada prueba funcionaría hoy. La próxima persona que escriba una prueba tendría que recordarlo. Con fixtures, una prueba nueva empieza limpia sin que nadie recuerde nada.

**El mensaje se compara con el texto exacto.** La función `skus_sent` desapareció junto con su conjunto. `sorted` también eliminaría la inestabilidad. Pero el mensaje de `notify` tiene un orden definido, el de los SKU, así que la prueba puede comprobar eso también.

**El número pequeño es una decisión.** Un generador con la semilla 7 también es repetible, pero su primer número es 5305, que ya tiene cuatro dígitos. La suite sería estable y dejaría de notar una referencia que pierde sus ceros. La suite inicial lo notaba por suerte, con 0791. `SmallNumber` devuelve 42 y dice por qué existe.

**La fecha también es una decisión.** El 5 de enero tiene un día y un mes distintos. El 1 de enero, una referencia con los dos intercambiados parecería correcta. Con la fecha real, la protección de la suite desaparecería doce días de cada año.

**La prueba de la semilla se quedó, con su propio generador.** `random.seed(7)` cambia el generador que comparte todo el proceso, y así fue como una prueba decidió el resultado de otra. `random.Random(7)` pertenece a una sola prueba.

**Descartado: límites mayores, reintentos y un orden fijo.** Cambian el color y conservan la causa. Un orden fijo también escondería la próxima dependencia.

## Extensiones

1. Por ejemplo: "El plugin haría desaparecer el rojo y dejaría las causas. Cuatro de nuestras cinco causas dependen de otra prueba o de la fecha, así que el mismo fallo volvería en otro momento. Peor aún: un defecto real que solo aparece a veces también se pondría en verde. Propongo que una prueba inestable reciba un responsable y una fecha, y quede separada de las demás hasta entonces. Corregimos estas cinco causas en una tarde."
2. En el mismo orden, ninguna. El estado compartido da el mismo resultado en cada ejecución y esconde el orden del conjunto, la semilla de la primera prueba fija el azar, y diez ejecuciones en pocos minutos no llegan a medianoche. Hacen falta otro orden, cada prueba sola, otros valores de `PYTHONHASHSEED` y, para el reloj, leer el código.
3. Una lista posible: ¿La prueba pasa sola? ¿Cambia algo al principio del archivo, o en el proceso, que queda para la siguiente? ¿De dónde vienen la fecha y los números aleatorios? ¿Compara un texto construido a partir de un conjunto? Si la regla se rompe, ¿lo mostrará este valor?

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
