# Simulacro de entrevista Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nivel:** Mid-level

**Cómo usar.** Reserva 45 minutos, con un reloj y sin otro material. Haz las etapas en orden y detén cada una cuando se acabe su tiempo. Si puedes, pide a una persona que lea las preguntas. Evalúate solo al final.

`mock-mid` · Dificultad: media

## Etapa 1: Apertura (5 minutos)

Háblame de un defecto difícil de encontrar. ¿Cómo llegaste a la causa, y qué quedó en la suite después?

## Etapa 2: Conceptos (8 minutos)

Responde a cada pregunta en dos o tres minutos. Uno: ¿por qué usar `monkeypatch.setenv` en lugar de escribir en `os.environ` en la prueba? Dos: ¿de qué te protege `autospec=True`? Tres: ¿cuándo abres el depurador `pdb` en lugar de leer el traceback?

## Etapa 3: Lectura de una prueba que falla (10 minutos)

`daily_alert` avisa al comprador de los productos que necesitan reposición, una vez al día para cada uno. Esta prueba falla con `RuntimeError: set STOCKROOM_MAIL_HOST to send mail`, un mensaje de la `send_mail` real. Explica por qué. Después busca los demás problemas y escribe la prueba otra vez.

```python
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def test_alert():
    history = SqliteHistory(sqlite3.connect("alerts.db"))
    with patch("stockroom.mail.send_mail") as send_mail:
        daily_alert(Stock([MOUSE]), history)
    assert send_mail.called


# From stockroom/alerts.py:
#     from stockroom.mail import send_mail
#
#     def daily_alert(stock, history):
#         buyer = os.environ.get("STOCKROOM_BUYER", "buyer@example.com")
#
#         def send(subject, text):
#             send_mail(buyer, subject, text)
#
#         return notify(stock, send, history, date.today())
```

## Etapa 4: Pruebas en papel (14 minutos)

Escribe en papel las pruebas de esta función. Puedes usar `Stock` y `Product` de Stockroom, donde `stock.remove` genera `InsufficientStock` cuando no hay unidades suficientes. Empieza por una lista de casos y solo después escribe código.

```python
def remove_and_warn(stock, sku, amount, send):
    """Take units from one product, and warn when it becomes low.

    send receives the SKU. It is called only when this removal takes the
    product from above its reorder point to the point or below it.
    When send raises OSError, the units stay out of the stock.
    A refused removal warns nobody.
    Return True if a warning was delivered, and False if not.
    """
```

## Etapa 5: Una situación en el trabajo (5 minutos)

Es viernes por la tarde. Un colega corrigió un defecto en una línea y quiere entregarlo sin prueba: "Lo comprobé a mano, y el cliente está esperando." ¿Qué dices y haces?

## Etapa 6: Tus preguntas (3 minutos)

¿Qué quieres saber sobre nuestras pruebas y nuestra forma de trabajar?

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Respuestas](answers/README.es.md)
