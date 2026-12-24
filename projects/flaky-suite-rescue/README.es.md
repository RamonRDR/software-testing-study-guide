# Flaky Suite Rescue

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Hacer repetible en cualquier orden una suite inestable y explicar cada causa

## Nivel

Senior. Reserva de dos a tres horas.

## Prerrequisitos

[Pruebas inestables](../../modules/m07/flaky-tests/README.es.md) y [Pruebas que dependen del orden](../../modules/m07/order-dependence/README.es.md). También usas [Aislamiento y orden de las pruebas](../../modules/m03/isolation-and-order/README.es.md), [Controlar el tiempo y la aleatoriedad](../../modules/m04/controlling-time/README.es.md) y [Evaluar la suite con defectos plantados](../../modules/m07/planted-defects/README.es.md). Ten el entorno activo y la terminal en la carpeta `stockroom`.

## Escenario

En un equipo ficticio, la suite de las alertas y las referencias siempre está en verde cuando alguien la ejecuta en su computadora. Las ejecuciones automáticas cambian el orden de las pruebas todos los días. Ahí falla a menudo, y no siempre en las mismas pruebas, así que la gente la inicia de nuevo hasta que pasa. La semana pasada un defecto real esperó dos días, porque todos pensaron que el rojo era el de siempre.

Tienes que devolver al equipo una suite en la que se pueda confiar. El equipo también pide una explicación por escrito, porque quiere dejar de escribir pruebas así. "Es inestable" no es una explicación: para cada causa, la gente necesita saber qué cambió entre las ejecuciones y cómo lo confirmaste.

Estos son los dos archivos:

```python
# practice/m09/flaky-suite-rescue/start/test_alerts.py
import sqlite3
from datetime import date

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock

STOCK = Stock([
    Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
])
HISTORY = SqliteHistory(sqlite3.connect(":memory:"))
MESSAGES = []


def send(subject, text):
    MESSAGES.append(text)


def broken_send(subject, text):
    raise ConnectionRefusedError("server is down")


def skus_sent():
    """Return each SKU of the messages once, for the comparison."""
    return ", ".join({sku for text in MESSAGES for sku in text.splitlines()})


def test_a_delivery_takes_the_mouse_off_the_list():
    STOCK.receive("MOU-001", 5)
    assert STOCK.to_restock() == ["KEY-001"]


def test_a_failed_alert_is_not_in_the_history():
    notify(STOCK, broken_send, HISTORY, date.today())
    assert not HISTORY.was_sent("KEY-001", date.today())


def test_the_message_has_the_low_products():
    notify(STOCK, send, HISTORY, date.today())
    assert skus_sent() == "KEY-001"


def test_the_second_alert_of_the_day_sends_nothing():
    assert notify(STOCK, send, HISTORY, date.today()) == []
```

```python
# practice/m09/flaky-suite-rescue/start/test_references.py
import random
from datetime import date

from stockroom.references import new_reference


def test_the_same_seed_gives_the_same_reference():
    random.seed(7)
    first = new_reference()
    random.seed(7)
    assert new_reference() == first


def test_two_references_are_different():
    assert new_reference() != new_reference()


def test_a_reference_has_the_date_and_a_number():
    assert new_reference() == f"ORD-{date.today():%Y%m%d}-0791"
```

## Requisitos

1. Encuentra todas las causas de inestabilidad en los dos archivos. Algunas pueden no fallar en ninguna de tus ejecuciones, y corregir una puede revelar otra.
2. Para cada causa, escribe cuatro cosas en tus notas: la causa, la evidencia, cómo la hiciste aparecer siempre y la corrección.
3. Corrige las causas en las pruebas. Los módulos de Stockroom están bien, así que no los cambies.
4. Ninguna prueba lee la fecha real ni depende de una elección aleatoria desconocida.
5. Cada prueba pasa sola, en el orden de los archivos y en el orden inverso, con cualquier orden de los conjuntos.
6. El rescate no pierde protección. La suite sigue notando una alerta que se repite el mismo día, una alerta fallida que se registra como enviada, una referencia con menos de cuatro dígitos y una referencia con el día y el mes intercambiados.
7. Si eliminas una prueba, escribe el motivo. Reintentar, omitir y fijar el orden de las pruebas no son correcciones.

## Cómo empezar

Los archivos están en `practice/m09/flaky-suite-rescue/start`. Primero mira el problema: la suite pasa.

```bash
python -m pytest -q practice/m09/flaky-suite-rescue/start
```

Ahora ejecuta solo la última prueba de las alertas:

```text
$ python -m pytest -q --tb=short practice/m09/flaky-suite-rescue/start/test_alerts.py::test_the_second_alert_of_the_day_sends_nothing
F                                                                        [100%]
=================================== FAILURES ===================================
________________ test_the_second_alert_of_the_day_sends_nothing ________________
practice/m09/flaky-suite-rescue/start/test_alerts.py:48: in test_the_second_alert_of_the_day_sends_nothing
    assert notify(STOCK, send, HISTORY, date.today()) == []
E   AssertionError: assert ['KEY-001', 'MOU-001'] == []
E     
E     Left contains 2 more items, first extra item: 'KEY-001'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED practice/m09/flaky-suite-rescue/start/test_alerts.py::test_the_second_alert_of_the_day_sends_nothing
1 failed in 0.02s
```

Falla siempre, así que esto ya es una reproducción fiable. ¿Qué prueba la ayudaba cuando se ejecutaba el archivo entero?

Haz lo mismo con cada una de las siete pruebas y anota el resultado. Una prueba que pasa sola no es inocente: puede dejar algo para las demás o fallar solo algunos días. Después lee el código de cada prueba y pregunta de dónde viene cada valor. Si viene del reloj, del azar, de un conjunto o de otra prueba, es sospechoso.

Corrige una causa cada vez y ejecuta todo de nuevo antes de la siguiente. Si una prueba empieza a fallar después de una corrección, lee el mensaje antes de deshacerla.

## Comprueba tu trabajo

```bash
python practice/check.py m09/flaky-suite-rescue
```

El verificador ejecuta la suite en el orden de los archivos y después de la última prueba a la primera. Con los archivos como están, se detiene ahí y dice `some tests fail or are skipped in reverse order`. Cuando eso está corregido, planta cuatro defectos y después ejecuta la suite con tres valores de `PYTHONHASHSEED`, la variable que decide el orden de los textos en un conjunto. Si el último paso falla, el mensaje es `the suite passes in some runs and fails in others`.

El verificador no puede verlo todo. Una prueba que lee el reloj pasa hoy y fallará a medianoche, o en cierto día del año. Busca `today` y `random` en tus archivos y explica cada uno que quede. Después compara con la [solución](solution/README.es.md).

## Rúbrica

| Criterio | Todavía no | Bien | Muy bien |
|---|---|---|---|
| Diagnóstico | "Es inestable", sin una causa | Cada causa tiene evidencia de una ejecución | Se consiguió que cada causa fallara siempre antes de la corrección |
| Estado compartido | Cada prueba limpia lo que dejó la anterior | Cada prueba recibe sus propios datos de fixtures | Sabes decir, para cada objeto compartido, qué prueba lo cambiaba y cuál dependía de él |
| Reloj y azar | El valor solo se lee antes, o la semilla solo cambió de lugar | La fecha y la elección aleatoria vienen de la prueba | Los valores elegidos pueden revelar un defecto, y sabes decir cuál |
| Protección | Una prueba se volvió más débil para ser estable | Los defectos plantados se siguen detectando | Cada comprobación eliminada o cambiada tiene un motivo escrito |
| Explicación | Enumera cambios en el código | Relaciona causa, evidencia y corrección | Con ella, un colega encontraría la misma causa en otra suite |

## Extensiones

1. Alguien sugiere un plugin que repite hasta tres veces cada prueba que falla. Escribe la respuesta que darías al equipo, en cinco frases como máximo.
2. ¿Cuáles de las causas encontrarías con diez ejecuciones en el mismo orden? ¿Cuáles no, y qué harías con ellas?
3. Escribe una lista corta, con cuatro o cinco preguntas, para la revisión de pruebas nuevas en este equipo.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
