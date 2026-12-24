# Restock Alerts with Test Doubles: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

El fake del historial y el inventario son compartidos:

```python
# practice/m09/restock-alerts-doubles/solution/conftest.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


class FakeHistory:
    """Remember the alerts in memory, by product and day, as SqliteHistory does."""

    def __init__(self):
        self.alerts = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.alerts

    def record(self, sku, day):
        self.alerts.add((sku, day))


@pytest.fixture
def history():
    return FakeHistory()


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
```

Las pruebas de `notify`, sin ningún mock:

```python
# practice/m09/restock-alerts-doubles/solution/test_notify.py
from datetime import date

import pytest

from stockroom.alerts import notify

THURSDAY = date(2027, 1, 14)
FRIDAY = date(2027, 1, 15)


@pytest.fixture
def messages():
    return []


@pytest.fixture
def send(messages):
    return lambda subject, text: messages.append((subject, text))


def test_the_buyer_receives_one_message_with_the_low_products(
        stock, send, history, messages):
    assert notify(stock, send, history, FRIDAY) == ["KEY-001", "MOU-001"]
    assert messages == [("Products to restock: 2", "KEY-001\nMOU-001")]


def test_nothing_is_sent_when_no_product_is_low(stock, send, history, messages):
    stock.receive("KEY-001", 10)
    stock.receive("MOU-001", 10)
    assert notify(stock, send, history, FRIDAY) == []
    assert messages == []


def test_a_second_call_on_the_same_day_sends_nothing(stock, send, history, messages):
    notify(stock, send, history, FRIDAY)
    assert notify(stock, send, history, FRIDAY) == []
    assert len(messages) == 1


def test_a_product_that_becomes_low_later_is_sent_alone(
        stock, send, history, messages):
    notify(stock, send, history, FRIDAY)
    stock.remove("CAB-001", 6)
    assert notify(stock, send, history, FRIDAY) == ["CAB-001"]
    assert messages[1:] == [("Products to restock: 1", "CAB-001")]


def test_the_products_are_sent_again_on_the_next_day(stock, send, history):
    notify(stock, send, history, THURSDAY)
    assert notify(stock, send, history, FRIDAY) == ["KEY-001", "MOU-001"]


@pytest.mark.parametrize("error", [ConnectionRefusedError, TimeoutError])
def test_a_message_that_failed_is_tried_again(stock, send, history, messages, error):
    def broken_send(subject, text):
        raise error("no answer")

    assert notify(stock, broken_send, history, FRIDAY) == []
    assert notify(stock, send, history, FRIDAY) == ["KEY-001", "MOU-001"]
    assert len(messages) == 1
```

Y las pruebas de `daily_alert`, con los dos únicos:

```python
# practice/m09/restock-alerts-doubles/solution/test_daily_alert.py
from datetime import date
from unittest.mock import Mock, patch

import pytest

from stockroom import alerts

FRIDAY = date(2027, 1, 15)


@pytest.fixture
def send_mail(monkeypatch):
    clock = Mock()
    clock.today.return_value = FRIDAY
    monkeypatch.setattr(alerts, "date", clock)
    with patch("stockroom.alerts.send_mail", autospec=True) as double:
        yield double


def test_the_configured_buyer_receives_the_mail(stock, history, send_mail, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    alerts.daily_alert(stock, history)
    send_mail.assert_called_once_with(
        "ana@example.com", "Products to restock: 2", "KEY-001\nMOU-001")


def test_without_configuration_the_default_buyer_receives_it(
        stock, history, send_mail, monkeypatch):
    monkeypatch.delenv("STOCKROOM_BUYER", raising=False)
    alerts.daily_alert(stock, history)
    send_mail.assert_called_once_with(
        "buyer@example.com", "Products to restock: 2", "KEY-001\nMOU-001")


def test_the_alert_belongs_to_the_day_of_the_clock(stock, history, send_mail):
    alerts.daily_alert(stock, history)
    assert history.was_sent("MOU-001", FRIDAY)
    assert alerts.daily_alert(stock, history) == []
```

## Resultado esperado

```text
$ python practice/check.py m09/restock-alerts-doubles --solution
Tests that pass on the correct code: 10
caught  m09-alert-sent-without-products: a message is sent when there is nothing to restock
caught  m09-alert-counts-every-product: the subject counts all the products of the stock
caught  m09-alert-one-message-each: the buyer receives one message for each product
caught  m09-alert-returns-earlier-ones: the result includes products that were not in the message
caught  m09-alert-records-only-first: only the first product of the message is recorded
caught  m09-alert-handles-only-timeout: a refused connection stops the program
caught  alert-recorded-before-sending: an alert that failed is recorded as sent
caught  alert-ignores-buyer: the configured buyer is ignored
caught  m09-alert-dated-tomorrow: the daily alert is recorded on the next day
Planted defects caught: 9 of 9
This does not prove that the suite is complete.
```

## Decisiones

**Qué demostraba la suite original.** La primera prueba repetía el código línea por línea. La segunda solo sabía que se había llamado a `send`. La tercera reemplazaba la propia `notify`, así que no se probaba nada del mensaje. El único defecto detectado se detectó por casualidad: un `Mock` no tiene `len()`, y la prueba se detuvo con un `TypeError`. Un fallo así no dice qué regla se rompió.

**Un doble para cada frontera, y ninguno por dentro.**

| Dependencia | En las pruebas | Motivo |
|---|---|---|
| `Stock` y las reglas | Los reales | Están en memoria, son rápidos y deciden quién necesita reposición |
| Historial | Un fake | La regla "una vez al día" necesita memoria entre dos llamadas |
| `send`, en `notify` | Una función que llena una lista | Solo importa lo que se envió |
| `send_mail`, en `daily_alert` | Un patch con `autospec` | Llegaría a la red, y se deben respetar sus parámetros |
| Fecha | Un mock con un día fijo | El resultado cambiaría cada día |

**Los productos se eligieron para distinguir los defectos.** Hay tres productos, y dos necesitan reposición. Con un solo producto por reponer, un mensaje por producto y un registro solo del primero parecerían correctos. El cable, que no la necesita, muestra una cuenta equivocada.

**En la segunda llamada se ve la memoria.** La suite nunca pregunta si se llamó a `record`. Llama otra vez a `notify` y mira qué recibe el comprador. Eso detecta una alerta que no se registró, una registrada solo en parte y una registrada antes de un fallo, siempre con la misma pregunta.

**Dos tipos de fallo.** `ConnectionRefusedError` y `TimeoutError` son los dos `OSError`. Solo con el tiempo agotado, el defecto `m09-alert-handles-only-timeout` sobreviviría, y es la conexión rechazada la que ocurre cuando el servidor está caído.

**Aquí un mock es la mejor herramienta.** `daily_alert` crea por sí misma la función `send`, así que no hay un parámetro que usar. La llamada a `send_mail` es el resultado visible: el destinatario, el asunto y el texto salen del programa allí. Por eso `assert_called_once_with` es lo correcto para esta llamada, y sería un error para `history.record`.

**Alternativas rechazadas:**

- `SqliteHistory` en memoria en lugar del fake. Funcionaría y es rápido. Se eligió el fake porque esta suite trata de las alertas, y un fallo en la base de datos debe aparecer en otra. La primera extensión une los dos.
- Comprobar el log del fallo. Es una buena prueba, y está en la lección [Logs y salida capturada](../../../modules/m06/logs-and-captured-output/README.es.md).
- Cambiar `daily_alert` para que reciba el comprador y el reloj. Eliminaría los dos patches, pero este proyecto no cambia el código.

## Extensiones

**1. Las mismas pruebas para los dos historiales.**

```python
# practice/m09/restock-alerts-doubles/extension/test_two_histories.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.database import SqliteHistory

THURSDAY = date(2027, 1, 14)
FRIDAY = date(2027, 1, 15)


class FakeHistory:
    def __init__(self):
        self.alerts = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.alerts

    def record(self, sku, day):
        self.alerts.add((sku, day))


@pytest.fixture(params=["fake", "sqlite"])
def history(request):
    if request.param == "fake":
        yield FakeHistory()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteHistory(connection)


def test_an_alert_counts_for_one_product_and_one_day(history):
    history.record("MOU-001", FRIDAY)
    assert history.was_sent("MOU-001", FRIDAY)
    assert not history.was_sent("MOU-001", THURSDAY)
    assert not history.was_sent("CAB-001", FRIDAY)


def test_recording_twice_changes_nothing(history):
    history.record("MOU-001", FRIDAY)
    history.record("MOU-001", FRIDAY)
    assert history.was_sent("MOU-001", FRIDAY)
```

Protegen el fake. Si alguien cambia `SqliteHistory`, por ejemplo para registrar una alerta por semana, los casos del fake y los de SQLite dejan de coincidir, y sabemos que las pruebas de `notify` pasaron a creer en algo que ya no es verdad.

**2. Un error de programación tiene que aparecer.**

```python
# practice/m09/restock-alerts-doubles/extension/test_programming_error.py
from datetime import date

import pytest

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock


class NothingSent:
    def was_sent(self, sku, day):
        return False


def test_an_error_that_is_not_of_the_mail_is_not_hidden():
    def wrong_send(subject):
        """This function forgot the text, so the call raises TypeError."""

    stock = Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])
    with pytest.raises(TypeError):
        notify(stock, wrong_send, NothingSent(), date(2027, 1, 15))
```

La función olvidó un parámetro, así que la llamada genera `TypeError`. Si `notify` tuviera `except Exception`, el error se convertiría en una línea del log, el comprador no recibiría nada, y parecería un problema del servidor de correo. Los nueve defectos no incluyen este. La prueba de arriba lo detecta.

**3. Un cambio que mantiene el comportamiento.** Esta es la primera línea de `notify` en el proyecto:

```python
# from stockroom/alerts.py
    skus = [sku for sku in stock.to_restock() if not history.was_sent(sku, today)]
```

Y en la copia, con `from stockroom.rules import needs_restock` al principio del archivo:

```python
    skus = [p.sku for p in stock.products()
            if needs_restock(p) and not history.was_sent(p.sku, today)]
```

El resultado es el mismo para cualquier inventario. En la suite original fallan dos de las tres pruebas, porque el mock solo conoce `to_restock`. En la solución pasan todas. Es la otra queja del equipo, reproducida: una prueba que falla sin defecto enseña a la gente a ignorar los fallos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
