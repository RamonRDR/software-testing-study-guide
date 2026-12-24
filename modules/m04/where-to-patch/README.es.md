# Dónde aplicar el patch y autospec

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aplicar el patch en el nombre donde se consulta y rechazar llamadas que el objeto real rechazaría

## Prerrequisitos

[Objetos mock y verificación de llamadas](../mock-objects/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

`patch`, también de `unittest.mock`, hace dos cosas a la vez: pone un mock en el lugar de un nombre y devuelve el original al final del bloque `with`. El nombre se escribe como texto, con el módulo delante.

¿Qué módulo? `alerts.py` empieza con esta línea:

```python
from stockroom.mail import send_mail
```

Crea un segundo nombre, `stockroom.alerts.send_mail`, para la misma función. Ese es el nombre que usa `daily_alert`. Si reemplazas el nombre en `stockroom.mail`, el de `stockroom.alerts` sigue refiriéndose a la función real. La regla es aplicar el patch en el nombre del módulo que lo usa.

Hay una segunda trampa. Un mock común acepta cualquier argumento, incluso los que la función real rechazaría. Con `autospec=True`, el mock copia los parámetros de la función real y genera `TypeError` ante una llamada que no encaja.

## Ejemplos

La misma prueba, con el patch en dos lugares. Una fixture con `autouse=True` se ejecuta para cada prueba sin que nadie la pida. Esta garantiza que no haya ningún servidor de correo configurado:

```python
# from practice/m04/where-to-patch/example/test_where.py
@pytest.fixture(autouse=True)
def no_mail_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)


def test_patch_where_the_function_is_defined():
    with patch("stockroom.mail.send_mail") as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once()


def test_patch_where_the_name_is_used():
    with patch("stockroom.alerts.send_mail") as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once()
```

El segundo archivo llama a `send_mail` de una forma imposible, sin asunto y sin texto:

```python
# practice/m04/where-to-patch/example/test_autospec.py
from unittest.mock import patch

import pytest

from stockroom import alerts


def test_a_plain_patch_accepts_an_impossible_call():
    with patch("stockroom.alerts.send_mail") as mail:
        alerts.send_mail("ana@example.com")
    mail.assert_called_once_with("ana@example.com")


def test_autospec_refuses_it_like_the_real_function():
    with patch("stockroom.alerts.send_mail", autospec=True):
        with pytest.raises(TypeError, match="missing a required argument: 'subject'"):
            alerts.send_mail("ana@example.com")
```

```bash
python -m pytest -q --tb=short practice/m04/where-to-patch/example/test_where.py
python -m pytest -q --tb=short practice/m04/where-to-patch/example/test_autospec.py
```

## Resultados esperados

En el primer archivo, el patch en `stockroom.mail` no alcanzó a `daily_alert`. Se llamó a la `send_mail` real, que se detuvo porque no había servidor:

```text
$ python -m pytest -q --tb=short practice/m04/where-to-patch/example/test_where.py
F.                                                                       [100%]
=================================== FAILURES ===================================
___________________ test_patch_where_the_function_is_defined ___________________
practice/m04/where-to-patch/example/test_where.py:30: in test_patch_where_the_function_is_defined
    alerts.daily_alert(make_stock(), NothingSent())
stockroom/alerts.py:38: in daily_alert
    return notify(stock, send, history, date.today())
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
stockroom/alerts.py:21: in notify
    send(f"Products to restock: {len(skus)}", "\n".join(skus))
stockroom/alerts.py:36: in send
    send_mail(buyer, subject, text)
stockroom/mail.py:11: in send_mail
    raise RuntimeError("set STOCKROOM_MAIL_HOST to send mail")
E   RuntimeError: set STOCKROOM_MAIL_HOST to send mail
=========================== short test summary info ============================
FAILED practice/m04/where-to-patch/example/test_where.py::test_patch_where_the_function_is_defined
1 failed, 1 passed in 0.03s
```

En el segundo, las dos pruebas pasan. El patch común aceptó una llamada que fallaría en producción, y `autospec` la rechazó:

```text
$ python -m pytest -q --tb=short practice/m04/where-to-patch/example/test_autospec.py
..                                                                       [100%]
2 passed in 0.01s
```

## Errores comunes

Aplicar el patch en el módulo que define la función, aunque otro haya importado el nombre: se ejecuta la función real. Renunciar a `autospec` porque genera `TypeError`: lee primero el mensaje, ya que la llamada puede estar mal de verdad. Usar `patch` cuando el código recibe la dependencia como parámetro: pasa el doble. Esperar demasiado de `autospec`: comprueba los parámetros, no si los valores tienen sentido.

## Seguridad

Un patch en el lugar equivocado ejecuta la función real. Antes de aplicar un patch en algo que envía, paga o borra, asegúrate de que el entorno de prueba no tenga direcciones ni contraseñas reales, como hace la fixture `no_mail_server`.

## Actividad guiada

La prueba de `practice/m04/where-to-patch/start` tiene el patch en el lugar equivocado:

```python
# from practice/m04/where-to-patch/start/test_daily_alert.py
def test_the_buyer_receives_the_alert(monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    with patch("stockroom.mail.send_mail") as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once_with("ana@example.com", "Products to restock: 1", "MOU-001")
```

Ejecuta el verificador y encuentra, en la salida, la línea que muestra que se ejecutó la función real:

```bash
python practice/check.py m04/where-to-patch
```

Después trabaja en dos pasos, con el verificador después de cada uno:

1. Corrige el lugar del patch. ¿Qué defecto sigue sin encontrarse, y qué pasaría en producción?
2. Añade `autospec=True`.

Compara con la [respuesta](../answers/README.es.md#dónde-aplicar-el-patch-y-autospec).

## Resumen

Aplica el patch en el nombre donde se usa, no donde nació. Usa `autospec=True` para que el mock rechace las llamadas que la función real rechazaría.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Objetos mock y verificación de llamadas](../mock-objects/README.es.md) · [Siguiente: Controlar el tiempo y la aleatoriedad](../controlling-time/README.es.md)
