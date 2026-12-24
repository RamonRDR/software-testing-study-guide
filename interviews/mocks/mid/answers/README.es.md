# Simulacro de entrevista Mid-level: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Otras respuestas pueden ser igual de buenas. Usa la rúbrica para valorar lo que tiene la tuya.

## Etapa 1: Apertura (5 minutos)

Una tienda dijo que algunas alertas de reposición no llegaban. No podíamos repetirlo, así que comparé los días con y sin alertas. En los días malos, el log tenía un error del servidor de correo por la mañana. Eso me dio la entrada que faltaba: una entrega que falla. Escribí una prueba con un `send` que genera `OSError` y una segunda llamada el mismo día. Falló, porque el código registraba la alerta antes de enviarla, y la segunda llamada la encontraba como ya enviada. La corrección movió una línea. La prueba se quedó, con el nombre de la regla: una alerta que falló se intenta de nuevo. Aprendí a preguntar primero qué fue distinto en el día malo.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Describe el camino hasta la causa, con evidencia y no suerte
- Muestra cómo hizo que el fallo se repitiera
- Deja una prueba de regresión y dice qué regla protege
- Separa lo que se sabía de lo que se suponía

## Etapa 2: Conceptos (8 minutos)

Uno: `os.environ` pertenece a todo el proceso. Si mi prueba escribe en él y nadie lo deshace, la siguiente ve mi valor y puede fallar o pasar por el motivo equivocado. `monkeypatch` devuelve el valor antiguo al final, incluso cuando la prueba falla.

Dos: de un mock que acepta cualquier cosa. Un `Mock` común aceptaría `send_mail("ana@example.com")` sin el asunto y el texto, y la prueba pasaría mientras el programa falla. Con `autospec=True`, esa llamada genera `TypeError`, como haría la función real.

Tres: leo primero el traceback, porque muchas veces muestra la línea y el valor. Abro `pdb` cuando los valores finales están mal y no veo cómo llegó ahí el código, por ejemplo en un bucle. Antes de imprimir un valor, digo lo que espero.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Explica el efecto en otras pruebas, también después de un fallo
- Explica que un mock común acepta llamadas que la función real rechaza
- Usa el traceback y el depurador para necesidades distintas
- Da un ejemplo en al menos dos respuestas

## Etapa 3: Lectura de una prueba que falla (10 minutos)

El patch está en el lugar equivocado. `alerts.py` tiene su propio nombre para la función, `stockroom.alerts.send_mail`, y ese nombre sigue apuntando a la real. Definir la variable `STOCKROOM_MAIL_HOST` sería una corrección peligrosa: la prueba podría enviar un mensaje de verdad.

Hay más problemas. El archivo `alerts.db` se queda en la carpeta, así que, después de una ejecución buena, la segunda del mismo día no enviaría nada. La conexión nunca se cierra. El comprador depende de la computadora donde se ejecuta la prueba. Y `send_mail.called` acepta cualquier destinatario y cualquier texto.

```python
import sqlite3
from contextlib import closing
from unittest.mock import patch

from stockroom.alerts import daily_alert
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock

MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def test_the_buyer_receives_the_products_to_restock(monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")

    with closing(sqlite3.connect(":memory:")) as connection:
        with patch("stockroom.alerts.send_mail", autospec=True) as send_mail:
            daily_alert(Stock([MOUSE]), SqliteHistory(connection))

    send_mail.assert_called_once_with("ana@example.com", "Products to restock: 1", "MOU-001")
```

La fecha todavía viene del reloj, pero no cambia este resultado, porque la base está vacía y la función se ejecuta una sola vez.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Explica por qué se llamó a la función real
- Encuentra el archivo compartido y lo que causa en una segunda ejecución
- Nota la variable de entorno o la comprobación débil
- Escribe una prueba que comprueba destinatario, asunto y texto sin un servidor real

## Etapa 4: Pruebas en papel (14 minutos)

Mis casos, con punto de reposición 4: de 10 a 4 avisa, porque en el propio punto ya hace falta reposición. De 6 a 5 no avisa. De 4 a 3 tampoco, porque el producto ya necesitaba reposición. Un rechazo no avisa a nadie y no cambia nada. Un aviso que falla devuelve `False`, y las unidades salen de todos modos. El inventario es el real, porque es rápido. Solo `send` necesita un doble: el método `append` de una lista, o una función que genera `OSError`.

```python
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


def cables(quantity):
    return Stock([Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)])


def broken_send(sku):
    raise OSError("server is down")


def test_the_removal_that_reaches_the_reorder_point_warns_once():
    stock, warned = cables(10), []
    assert remove_and_warn(stock, "CAB-001", 6, warned.append) is True
    assert warned == ["CAB-001"]
    assert stock.get("CAB-001").quantity == 4


@pytest.mark.parametrize("quantity", [
    pytest.param(6, id="still above the point"),
    pytest.param(4, id="already low"),
])
def test_other_removals_warn_nobody(quantity):
    stock, warned = cables(quantity), []
    assert remove_and_warn(stock, "CAB-001", 1, warned.append) is False
    assert warned == []
    assert stock.get("CAB-001").quantity == quantity - 1


def test_a_refused_removal_warns_nobody_and_changes_nothing():
    stock, warned = cables(10), []
    with pytest.raises(InsufficientStock):
        remove_and_warn(stock, "CAB-001", 11, warned.append)
    assert warned == []
    assert stock.get("CAB-001").quantity == 10


def test_the_units_leave_even_if_the_warning_fails():
    stock = cables(10)
    assert remove_and_warn(stock, "CAB-001", 6, broken_send) is False
    assert stock.get("CAB-001").quantity == 4
```

El caso del producto que ya necesitaba reposición es el más fácil de olvidar. Sin él, una función que avisa en cada retirada pasaría.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Cubre los tres puntos de partida: empieza a necesitar reposición, sigue por encima, ya la necesitaba
- Prueba el rechazo, sin aviso y sin cambio
- Prueba la entrega que falla, y comprueba las unidades y el valor devuelto
- Usa el inventario real, y un doble solo para `send`

## Etapa 5: Una situación en el trabajo (5 minutos)

Ofrecería ayuda antes de discutir: "Enséñame cómo lo comprobaste a mano." Esos pasos ya son la prueba, con una entrada y un resultado esperado, así que podemos escribirla juntos en diez minutos. La ejecutamos en el código antiguo, para ver que falla por el motivo del informe, y después en la línea nueva. Si el cliente de verdad pierde dinero cada minuto, acepto que la corrección vaya primero. Pero entonces la tarea de la prueba existe antes de la entrega, con un nombre y el lunes como fecha, y observamos el programa después de la entrega. Una corrección de una línea puede perderse en una línea, cuando alguien la simplifica. La prueba es lo que le cuenta a esa persona por qué la línea está ahí.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Ayuda al colega en lugar de solo negarse
- Quiere ver fallar la prueba en el código antiguo
- Valora la urgencia y no deja ninguna promesa sin nombre y fecha

## Etapa 6: Tus preguntas (3 minutos)

¿Cuánto esperan el resultado de la suite después de un cambio, y qué hacen mientras tanto? ¿Cómo prueban las partes que dependen de otras empresas, como el pago o el correo? Y cuéntenme del último defecto que llegó a un usuario: ¿qué cambiaron después? La tercera respuesta es la que más me interesa, porque muestra si el equipo busca la causa o un culpable.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Pregunta por tiempo, dependencias o defectos que se escaparon, y no por nombres de herramientas
- Explica por qué importa la respuesta
- Usa el tiempo para dos o tres preguntas, con espacio para las respuestas

**Lección:** [Reemplazar valores con monkeypatch](../../../../modules/m04/monkeypatch/README.es.md), [Dónde aplicar el patch y autospec](../../../../modules/m04/where-to-patch/README.es.md), [Cuando hay demasiados mocks](../../../../modules/m04/too-many-mocks/README.es.md), [Una base SQLite aislada](../../../../modules/m05/sqlite-isolation/README.es.md), [Depurar con pdb](../../../../modules/m06/debugging-with-pdb/README.es.md), [Pruebas de regresión](../../../../modules/m06/regression-tests/README.es.md)

## Navegación

[Guía](../../../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
