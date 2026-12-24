# Tipos de dobles

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir stub, fake, spy y mock por la finalidad de cada uno

## Prerrequisitos

[Aislamiento y orden de las pruebas](../../../modules/m03/isolation-and-order/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Hay código que usa algo que una prueba no debería tocar de verdad, como un servidor de correo. Un doble es una función o un objeto que ocupa su lugar durante la prueba.

En Stockroom, `notify` avisa al comprador de los productos que necesitan reposición, una vez al día para cada uno. Recibe dos cosas que están fuera: `send`, una función que entrega el mensaje, y `history`, un objeto que recuerda qué alertas se enviaron.

```python
# from stockroom/alerts.py
def notify(stock, send, history, today):
    """Send one message with the products that had no alert today.

    send receives the subject and the text. When it raises OSError, the alert is
    not recorded, so the next call tries again. Return the SKUs in the message.
    """
    skus = [sku for sku in stock.to_restock() if not history.was_sent(sku, today)]
    if not skus:
        return []
    try:
        send(f"Products to restock: {len(skus)}", "\n".join(skus))
    except OSError as error:
        logger.error("alert not sent for %s: %s", ", ".join(skus), error)
        return []
    for sku in skus:
        history.record(sku, today)
    logger.info("alert sent for %s", ", ".join(skus))
    return skus
```

Los dobles tienen nombres que dicen para qué sirve cada uno:

- Un **stub** da una respuesta fija, para llevar el código por el camino que quieres.
- Un **spy** anota cómo lo llamaron, y la prueba mira las notas después.
- Un **fake** funciona de verdad, pero de una forma más simple, por ejemplo en memoria en lugar de en una base de datos.
- Un **mock** también registra las llamadas, y la prueba le pregunta al propio mock si ocurrió la llamada esperada.

## Ejemplos

Cada prueba necesita algo distinto de sus dobles. `make_stock` devuelve un inventario con un producto por debajo del punto de reposición:

```python
# from practice/m04/kinds-of-doubles/example/test_kinds.py
def make_stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


class NothingSent:
    def was_sent(self, sku, day):
        return False

    def record(self, sku, day):
        pass


class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return sku in self.sent

    def record(self, sku, day):
        self.sent.add(sku)


def ignore(subject, text):
    pass


def test_stub_a_product_without_alert_is_included():
    assert notify(make_stock(), ignore, NothingSent(), DAY) == ["MOU-001"]


def test_spy_the_message_lists_the_product():
    messages = []

    def send(subject, text):
        messages.append((subject, text))

    notify(make_stock(), send, NothingSent(), DAY)
    assert messages == [("Products to restock: 1", "MOU-001")]


def test_fake_the_second_alert_of_the_day_is_empty():
    history = FakeHistory()
    notify(make_stock(), ignore, history, DAY)
    assert notify(make_stock(), ignore, history, DAY) == []


def test_mock_the_message_is_sent_once():
    send = Mock()
    notify(make_stock(), send, NothingSent(), DAY)
    send.assert_called_once_with("Products to restock: 1", "MOU-001")
```

`Mock` viene de la biblioteca estándar, y una lección posterior lo explica. Por ahora, lee solo la última línea de su prueba.

```bash
python -m pytest -q practice/m04/kinds-of-doubles/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m04/kinds-of-doubles/example
....                                                                     [100%]
4 passed in 0.02s
```

`NothingSent` es un stub: siempre responde que no hubo alerta. La función `send` de la segunda prueba es un spy: llena la lista `messages`. `FakeHistory` es un fake, porque la segunda llamada a `notify` ve lo que registró la primera. La función `ignore` no participa en el resultado. Está ahí solo porque `notify` la exige.

## Errores comunes

Elegir el doble por su nombre y no por la pregunta de la prueba: primero decide qué quieres saber. Llamar mock a todos los dobles: quien escucha no sabe si responde, recuerda o comprueba. Reemplazar un código que es rápido y no tiene efectos externos: usa el `Stock` real y las reglas reales.

## Seguridad

Un doble existe para que la prueba no llegue al sistema real. En este módulo ninguna prueba envía mensajes, y todas las direcciones terminan en `example.com`, un dominio reservado para ejemplos.

## Actividad guiada

Di qué tipo de doble sirve para cada prueba, o si no hace falta ninguno:

1. El coste de un pedido usa el precio que da un servicio. La prueba quiere que el precio sea 12.
2. La prueba debe mostrar qué dirección recibió el mensaje.
3. Un pedido se guarda, y después la misma prueba lo vuelve a leer.
4. `decide_order` debe rechazar un pedido que no está pagado.

Después abre `practice/m04/kinds-of-doubles/example/test_kinds.py`. En la prueba del fake, cambia `FakeHistory()` por `NothingSent()`. Antes de ejecutarla, escribe qué va a fallar:

```bash
python -m pytest -q --tb=short practice/m04/kinds-of-doubles/example
```

Al final, deshaz el cambio. Compara con la [respuesta](../answers/README.es.md#tipos-de-dobles).

## Resumen

Un doble ocupa el lugar de algo externo. El stub responde, el spy anota, el fake funciona de una forma más simple y el mock comprueba sus llamadas. Empieza por lo que la prueba quiere saber.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Dependencias como parámetros](../dependencies-as-parameters/README.es.md)
