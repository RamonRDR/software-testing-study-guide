# Respuestas de M04

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respuestas de las actividades guiadas de M04. Intenta cada actividad antes. Cuando la pregunta es abierta, el texto dice qué necesita una buena respuesta.

## Tipos de dobles

1. Un stub: solo tiene que responder 12.
2. Un spy o un mock. La prueba necesita saber cómo se llamó a la función.
3. Un fake: lo que una llamada guarda, otra debe encontrarlo.
4. Ninguno. `decide_order` es una regla pura, así que la prueba la llama directamente.

Una buena respuesta dice qué quiere saber la prueba, no solo el tipo de doble.

Con `NothingSent()`, la prueba falla con `assert ['MOU-001'] == []`. El stub siempre responde que no hubo alerta, así que la segunda llamada a `notify` envía el producto otra vez. El programa es correcto, pero un stub no tiene memoria.

## Dependencias como parámetros

Añade esta prueba al archivo:

```python
# from practice/m04/dependencies-as-parameters/solution/test_alerts.py
def test_an_alert_that_failed_is_tried_again():
    history = FakeHistory()
    messages = []

    def broken(subject, text):
        raise ConnectionRefusedError("server is down")

    def send(subject, text):
        messages.append((subject, text))

    assert notify(make_stock(), broken, history, DAY) == []
    assert notify(make_stock(), send, history, DAY) == ["MOU-001"]
    assert messages == [("Products to restock: 1", "MOU-001")]
```

```text
$ python practice/check.py m04/dependencies-as-parameters --solution
Tests that pass on the correct code: 2
caught  alert-recorded-before-sending: an alert that failed is recorded as sent
Planted defects caught: 1 of 1
This does not prove that the suite is complete.
```

La primera llamada devuelve una lista vacía, porque no se envió nada. La segunda devuelve `["MOU-001"]`, porque la alerta que falló no se registró. Con el defecto, el historial ya tenía el producto, y la segunda llamada devolvía una lista vacía: el comprador no se enteraría del ratón ese día.

Una buena respuesta comprueba el segundo intento. Comprobar solo el primero no basta, porque devuelve una lista vacía con y sin el defecto.

## Fakes escritos a mano

En el paso 1, el verificador dice que la suite debe pasar primero con el código correcto. La prueba nueva está bien y el programa está bien. El fake no.

El fake corregido guarda pares:

```python
# from practice/m04/hand-written-fakes/solution/test_history.py
class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.sent

    def record(self, sku, day):
        self.sent.add((sku, day))
```

Y la prueba del día siguiente es esta:

```python
# from practice/m04/hand-written-fakes/solution/test_history.py
def test_the_product_is_sent_again_on_the_next_day():
    history = FakeHistory()
    assert notify(make_stock(), ignore, history, THURSDAY) == ["MOU-001"]
    assert notify(make_stock(), ignore, history, FRIDAY) == ["MOU-001"]
```

```text
$ python practice/check.py m04/hand-written-fakes --solution
Tests that pass on the correct code: 2
caught  alert-repeats: the same product is sent again on the same day
caught  m04-alert-records-day-as-text: the alert is recorded with the day as text
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Con el defecto, `record` recibe el texto `"2026-01-15"` y `was_sent` recibe una fecha. El fake nuevo compara el par completo, no lo encuentra, y la segunda llamada envía el producto otra vez. El fake antiguo descartaba el día y no podía notarlo.

## Reemplazar valores con monkeypatch

El valor es `"ana@example.com"`, que se queda en `STOCKROOM_BUYER`. En orden inverso, la prueba del comprador por defecto lo encuentra ahí. La `send_mail` reemplazada también se queda en el módulo hasta el final de la ejecución, aunque aquí eso no hace fallar ninguna prueba.

```python
# from practice/m04/monkeypatch/solution/test_buyer.py
@pytest.fixture
def mails(monkeypatch):
    sent = []

    def send_mail(recipient, subject, text):
        sent.append(recipient)

    monkeypatch.setattr(alerts, "send_mail", send_mail)
    return sent


def test_without_configuration_the_default_buyer_receives_it(mails, monkeypatch):
    monkeypatch.delenv("STOCKROOM_BUYER", raising=False)
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["buyer@example.com"]


def test_the_configured_buyer_receives_the_alert(mails, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]
```

```text
$ python practice/check.py m04/monkeypatch --solution
Tests that pass on the correct code: 2
caught  alert-ignores-buyer: the configured buyer is ignored
caught  m04-buyer-is-required: without a configured buyer the alert stops with an error
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Una buena respuesta usa `delenv` en la primera prueba. Solo con el `setenv` de la otra prueba, el orden deja de importar, pero el resultado seguiría dependiendo de las variables de la computadora.

## Objetos mock y verificación de llamadas

```python
# from practice/m04/mock-objects/solution/test_message.py
def test_the_low_products_are_sent():
    send = Mock()
    history = Mock()
    history.was_sent.return_value = False
    notify(make_stock(), send, history, DAY)
    send.assert_called_once_with("Products to restock: 2", "KEY-001\nMOU-001")


def test_a_failed_message_is_not_recorded():
    send = Mock(side_effect=ConnectionRefusedError("server is down"))
    history = Mock()
    history.was_sent.return_value = False
    notify(make_stock(), send, history, DAY)
    send.assert_called_once()
    history.record.assert_not_called()
```

```text
$ python practice/check.py m04/mock-objects --solution
Tests that pass on the correct code: 2
caught  m04-alert-lists-only-first: the message lists only the first product
caught  alert-recorded-before-sending: an alert that failed is recorded as sent
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

En la segunda prueba antigua, `history.was_sent` no estaba configurado. Devolvía un `Mock`, que cuenta como verdadero, así que `notify` creía que las dos alertas ya se habían enviado. Nunca llamaba a `send`, y tampoco se llamaba a `record`, pero no por el motivo que dice el nombre de la prueba. La línea `send.assert_called_once()` impide que vuelva a ocurrir.

## Dónde aplicar el patch y autospec

La línea es `raise RuntimeError("set STOCKROOM_MAIL_HOST to send mail")`, en `stockroom/mail.py`. Un mock nunca habría llegado a ella.

Con el lugar correcto, `m04-send-mail-needs-sender` sigue sin ser encontrado. En ese defecto, `send_mail` exige un argumento más, que `daily_alert` no da. En producción todas las alertas se detendrían con `TypeError`, pero un mock común acepta la llamada antigua. Con `autospec=True`, el mock tiene los parámetros de la función actual y la rechaza:

```python
# from practice/m04/where-to-patch/solution/test_daily_alert.py
def test_the_buyer_receives_the_alert(monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    with patch("stockroom.alerts.send_mail", autospec=True) as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once_with("ana@example.com", "Products to restock: 1", "MOU-001")
```

```text
$ python practice/check.py m04/where-to-patch --solution
Tests that pass on the correct code: 1
caught  alert-ignores-buyer: the configured buyer is ignored
caught  m04-send-mail-needs-sender: send_mail requires a sender, and daily_alert does not give one
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

## Controlar el tiempo y la aleatoriedad

```python
# practice/m04/controlling-time/solution/test_reference.py
from datetime import date

from stockroom.references import new_reference


class FixedChoice:
    def __init__(self, number):
        self.number = number

    def randrange(self, stop):
        return self.number


def test_reference_has_the_date_and_four_digits():
    reference = new_reference(lambda: date(2026, 1, 5), FixedChoice(42))
    assert reference == "ORD-20260105-0042"
```

```text
$ python practice/check.py m04/controlling-time --solution
Tests that pass on the correct code: 1
caught  reference-drops-zeros: a small number loses its zeros on the left
caught  m04-reference-swaps-day-and-month: the reference has the day before the month
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

El 1 de enero y 4271 no encontrarían ninguno de los dos. El mes y el día son ambos 01, así que cambiar el orden da el mismo texto, y 4271 ya tiene cuatro dígitos. Una buena respuesta tiene un mes distinto del día y un número menor que 1000. El 5 de enero da 0105 en un orden y 0501 en el otro, y 42 necesita dos ceros.

## Cuando hay demasiados mocks

El mock del inventario siempre responde `["MOU-001"]`. La regla real nunca se ejecuta, así que nada en ella puede hacer fallar la prueba.

```python
# practice/m04/too-many-mocks/solution/test_alerts.py
from datetime import date

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock

DAY = date(2026, 1, 15)


class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.sent

    def record(self, sku, day):
        self.sent.add((sku, day))


def test_a_product_at_its_reorder_point_is_sent_once_a_day():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=5, reorder_point=5),
    ])
    history = FakeHistory()
    messages = []

    def send(subject, text):
        messages.append((subject, text))

    notify(stock, send, history, DAY)
    notify(stock, send, history, DAY)
    assert messages == [("Products to restock: 1", "MOU-001")]
```

```text
$ python practice/check.py m04/too-many-mocks --solution
Tests that pass on the correct code: 1
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  alert-repeats: the same product is sent again on the same day
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Quedan dos dobles. La lista con `send` ocupa el lugar del servidor de correo, que está fuera del programa. El fake ocupa el lugar de un historial que viviría en una base de datos, y hace falta porque la prueba llama a `notify` dos veces. El inventario es real, porque es rápido y vive en memoria.

Una buena respuesta también explica qué desapareció: la prueba ya no dice que se llamó a `to_restock` o a `was_sent`. Si dejan de llamarse y los mensajes siguen bien, no se rompió nada.

[Volver a la guía](../../../docs/localized/README.es.md)
