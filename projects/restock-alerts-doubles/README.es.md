# Restock Alerts with Test Doubles

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Probar el servicio de alertas de reposición con dobles y sin exceso de mocks

## Nivel

Mid-level. Reserva de 2 a 4 horas.

## Prerrequisitos

Las lecciones de M04, sobre todo [Fakes escritos a mano](../../modules/m04/hand-written-fakes/README.es.md), [Dónde aplicar el patch y autospec](../../modules/m04/where-to-patch/README.es.md), [Controlar el tiempo y la aleatoriedad](../../modules/m04/controlling-time/README.es.md) y [Cuando hay demasiados mocks](../../modules/m04/too-many-mocks/README.es.md). El entorno está activo y la terminal está en la carpeta `stockroom`.

## Escenario

Cada mañana, Stockroom avisa al comprador de los productos que necesitan reposición. En el último mes hubo tres quejas: un día el comprador recibió el mismo mensaje muchas veces, otro día el servidor de correo estaba caído y nadie recibió aviso, y una vez llegó un mensaje sin ningún producto.

Cada vez se corrigió el código a toda prisa, y cada vez las pruebas pasaban antes y después. El equipo dejó de confiar en ellas. Peor aún: siempre que alguien ordena `stockroom/alerts.py`, las pruebas fallan, aunque el comprador reciba exactamente el mismo correo.

Vas a cambiar esa suite por una que hable del comprador. Debe fallar cuando el comprador notaría algo, y seguir en verde cuando solo cambia el interior del código. Ningún correo real puede salir de la computadora.

## Requisitos

La suite demuestra que:

1. El comprador recibe un único mensaje, con todos los productos en su punto de reposición o por debajo y ningún otro. El asunto dice cuántos son, y el texto tiene un SKU en cada línea.
2. Cuando ningún producto necesita reposición, no se envía nada.
3. Cada producto aparece en un mensaje una vez al día. Uno que pasa a necesitar reposición más tarde el mismo día se envía solo, y al día siguiente se envían de nuevo todos los que la necesitan.
4. `notify` devuelve los SKU que están en el mensaje de esa llamada.
5. Cuando el correo no se puede enviar, el programa no se detiene, y la siguiente llamada lo intenta de nuevo. Esto vale para cualquier `OSError`, como una conexión rechazada o un tiempo agotado.
6. `daily_alert` escribe al comprador de `STOCKROOM_BUYER`, o a `buyer@example.com` cuando no hay ninguno, y registra la alerta con la fecha del reloj.

Y en su forma:

7. El inventario es un `Stock` real. El historial es un fake escrito por ti. Un mock aparece solo donde el programa se encuentra con el exterior.
8. Las pruebas no dependen de la fecha de hoy ni de las variables de tu computadora.
9. La suite pasa con el código original y detecta los nueve defectos plantados. Cambias solo los archivos de `practice/m09/restock-alerts-doubles/start`.

## Cómo empezar

El código que se prueba:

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


def daily_alert(stock, history):
    """Notify the buyer named in STOCKROOM_BUYER by e-mail."""
    buyer = os.environ.get("STOCKROOM_BUYER", "buyer@example.com")

    def send(subject, text):
        send_mail(buyer, subject, text)

    return notify(stock, send, history, date.today())
```

Y la suite en la que el equipo no confía. En ella, `ANY` es igual a cualquier valor, y `assert_called_with` comprueba solo la última llamada:

```python
# practice/m09/restock-alerts-doubles/start/test_alerts.py
from datetime import date
from unittest.mock import ANY, Mock

from stockroom import alerts

FRIDAY = date(2027, 1, 15)


def make_mocks():
    stock = Mock()
    stock.to_restock.return_value = ["MOU-001"]
    history = Mock()
    history.was_sent.return_value = False
    return stock, Mock(), history


def test_notify_calls_everything():
    stock, send, history = make_mocks()
    alerts.notify(stock, send, history, FRIDAY)
    stock.to_restock.assert_called_with()
    history.was_sent.assert_called_with("MOU-001", FRIDAY)
    send.assert_called_with(ANY, "MOU-001")
    history.record.assert_called_with("MOU-001", FRIDAY)


def test_notify_catches_the_error():
    stock, send, history = make_mocks()
    send.side_effect = TimeoutError
    alerts.notify(stock, send, history, FRIDAY)
    send.assert_called()


def test_daily_alert(monkeypatch):
    stock, send, history = make_mocks()
    notify = Mock()
    monkeypatch.setattr(alerts, "notify", notify)
    alerts.daily_alert(stock, history)
    notify.assert_called_once()
```

1. Ejecuta el verificador, como en la sección siguiente. Se detecta un solo defecto. Mira el motivo:

```bash
python practice/check.py m09/restock-alerts-doubles --show m09-alert-counts-every-product
```

2. ¿Alguna prueba notó que el asunto estaba mal? Anota qué demuestra de verdad cada una de las tres pruebas.
3. Haz una lista de lo que rodea a `notify` y `daily_alert`: el inventario, el historial, la función que envía, la variable, la fecha. Para cada cosa, decide si el objeto real es rápido y se queda dentro del programa. Solo entonces elige un doble.
4. Escribe el fake del historial. Compáralo con `SqliteHistory`, en `stockroom/database.py`: ¿qué dos cosas distingue el real?
5. Prueba primero `notify`. Lo recibe todo como parámetro, así que no necesita patch. Una lista y una función pequeña bastan para reunir los mensajes.
6. Termina con `daily_alert`, y prueba allí solo lo que añade: el comprador, la función de correo y la fecha.

## Comprueba tu trabajo

```bash
python practice/check.py m09/restock-alerts-doubles
```

Si un defecto queda sin encontrar, piensa en el comprador: ¿qué día, y con qué productos, lo notaría esa persona? Varios defectos solo aparecen con dos productos por reponer, o en la segunda llamada.

El verificador no puede ver si:

- usas más mocks de los que necesitas. Una suite llena de ellos también puede detectar los nueve defectos;
- las pruebas sobrevivirían a un cambio que mantiene el comportamiento, que era la otra queja del equipo. La tercera extensión prueba exactamente esto;
- tu fake coincide con el historial real.

La rúbrica tiene una fila para el primer punto. Al final, compara con la [solución](solution/README.es.md).

## Rúbrica

| Criterio | Por mejorar | Bien | Excelente |
|---|---|---|---|
| Exceso de mocks | Mocks en lugar del inventario o del historial, o pruebas que comprueban el orden de las llamadas internas | Mocks solo para la función de correo y el reloj | Para cada doble, quien lo escribió puede decir qué saldría mal con el objeto real |
| Qué se comprueba | Llamadas a `was_sent`, `record` o `to_restock` | Los mensajes, el valor devuelto y lo que hace la siguiente llamada | Los nombres de las pruebas se le pueden leer al comprador |
| Fake del historial | Ignora el día o el producto, o decide por sí mismo cuándo enviar | Recuerda el producto y el día | Tiene solo las líneas que exige el contrato real, y se comprobó que coincide con él |
| Datos | Un producto por reponer, siempre el mismo | Dos productos por reponer y uno que no lo necesita | Todo defecto de cantidad es visible: contar 1, 2 o 3 da resultados distintos |
| Tiempo y entorno | El resultado cambia a medianoche o con las variables de la computadora | Fechas fijas, y variables controladas con `monkeypatch` | La preparación está en un solo lugar, y nada queda cambiado después de la prueba |

## Extensiones

1. Después de la lección [Contratos entre capas](../../modules/m05/contract-between-layers/README.es.md), ejecuta las mismas pruebas con tu fake y con `SqliteHistory`. ¿Qué protegen esas pruebas?
2. `notify` trata solo `OSError`. ¿Qué debe ocurrir cuando `send` tiene un error de programación? Escribe una prueba y di qué defecto encontraría que el verificador no tiene.
3. En una copia del proyecto, escribe la primera línea de `notify` de otra manera, leyendo `stock.products()` y usando `needs_restock`. Ejecuta la suite original y la tuya. ¿Qué concluyes?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
