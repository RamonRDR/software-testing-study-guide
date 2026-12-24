# Reemplazar valores con monkeypatch

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reemplazar atributos y variables de entorno solo durante una prueba

## Prerrequisitos

[Fakes escritos a mano](../hand-written-fakes/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

No todo el código recibe sus dependencias. `daily_alert` llama a `send_mail` directamente y lee el comprador de una variable de entorno, un valor con nombre que el sistema entrega a un programa. Para probarla sin cambiarla, reemplazas esos valores desde fuera.

El peligro es lo que viene después. Un módulo y `os.environ` son compartidos por todas las pruebas de la ejecución, así que un reemplazo que nadie deshace llega a la siguiente prueba.

`monkeypatch` es una fixture de pytest que hace el cambio y lo deshace cuando termina la prueba, aunque haya fallado:

- `monkeypatch.setattr(alerts, "send_mail", replacement)` cambia un atributo de un módulo u objeto.
- `monkeypatch.setenv("NAME", "value")` define una variable de entorno.
- `monkeypatch.delenv("NAME", raising=False)` la elimina, sin error si no existía.

## Ejemplos

En los dos archivos, una fixture reemplaza `send_mail` por un spy que guarda el destinatario:

```python
# from practice/m04/monkeypatch/example/test_by_hand.py
@pytest.fixture
def mails(monkeypatch):
    sent = []

    def send_mail(recipient, subject, text):
        sent.append(recipient)

    monkeypatch.setattr(alerts, "send_mail", send_mail)
    return sent
```

El primer archivo define la variable a mano:

```python
# from practice/m04/monkeypatch/example/test_by_hand.py
def test_the_configured_buyer_receives_the_alert(mails):
    os.environ["STOCKROOM_BUYER"] = "ana@example.com"
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]


def test_without_configuration_the_default_buyer_receives_it(mails):
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["buyer@example.com"]
```

El segundo usa `monkeypatch` también para la variable:

```python
# from practice/m04/monkeypatch/example/test_with_monkeypatch.py
def test_the_configured_buyer_receives_the_alert(mails, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]


def test_without_configuration_the_default_buyer_receives_it(mails, monkeypatch):
    monkeypatch.delenv("STOCKROOM_BUYER", raising=False)
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["buyer@example.com"]
```

```bash
python -m pytest -q --tb=short practice/m04/monkeypatch/example/test_by_hand.py
python -m pytest -q --tb=short practice/m04/monkeypatch/example/test_with_monkeypatch.py
```

## Resultados esperados

En el primer archivo, la primera prueba pasa, y la segunda recibe el comprador que dejó la primera:

```text
$ python -m pytest -q --tb=short practice/m04/monkeypatch/example/test_by_hand.py
.F                                                                       [100%]
=================================== FAILURES ===================================
___________ test_without_configuration_the_default_buyer_receives_it ___________
practice/m04/monkeypatch/example/test_by_hand.py:42: in test_without_configuration_the_default_buyer_receives_it
    assert mails == ["buyer@example.com"]
E   AssertionError: assert ['ana@example.com'] == ['buyer@example.com']
E     
E     At index 0 diff: 'ana@example.com' != 'buyer@example.com'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED practice/m04/monkeypatch/example/test_by_hand.py::test_without_configuration_the_default_buyer_receives_it
1 failed, 1 passed in 0.02s
```

En el segundo archivo, cada prueba decide todo el entorno que necesita:

```text
$ python -m pytest -q --tb=short practice/m04/monkeypatch/example/test_with_monkeypatch.py
..                                                                       [100%]
2 passed in 0.01s
```

## Errores comunes

No usar `delenv` porque la variable no existe en tu computadora: puede existir en otra. "AttributeError: ... has no attribute 'send_mial'": `setattr` rechaza un nombre que no existe, lo que te protege de los errores al escribir. Reemplazar la función que quieres probar: así la prueba solo comprueba el reemplazo. Usar `monkeypatch` cuando la función ya tiene un parámetro: pasa el argumento.

## Seguridad

Reemplaza la función que llega al exterior antes de llamar al código. Si lo olvidas aquí, `send_mail` se detiene con un error, porque `STOCKROOM_MAIL_HOST` no está definida. Un proyecto real puede no tener esa protección.

## Actividad guiada

Estas dos pruebas pasan en el orden del archivo, pero cambian dos cosas y no deshacen ninguna. Una `lambda` es una función pequeña escrita en una línea:

```python
# from practice/m04/monkeypatch/start/test_buyer.py
def test_without_configuration_the_default_buyer_receives_it():
    mails = []
    alerts.send_mail = lambda recipient, subject, text: mails.append(recipient)
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["buyer@example.com"]


def test_the_configured_buyer_receives_the_alert():
    mails = []
    alerts.send_mail = lambda recipient, subject, text: mails.append(recipient)
    os.environ["STOCKROOM_BUYER"] = "ana@example.com"
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]
```

El verificador también ejecuta esta suite desde la última prueba hasta la primera:

```bash
python practice/check.py m04/monkeypatch
```

¿Qué valor pasa de una prueba a la otra? Reescribe los dos cambios con `monkeypatch`. El reemplazo de `send_mail` es igual en las dos pruebas, así que puede convertirse en una fixture. Termina cuando el verificador encuentre los dos defectos, y compara con la [respuesta](../answers/README.es.md#reemplazar-valores-con-monkeypatch).

## Resumen

`monkeypatch` reemplaza un atributo o una variable solo durante la prueba. Úsalo para código que busca sus propias dependencias, y di en cada prueba qué entorno necesita.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Fakes escritos a mano](../hand-written-fakes/README.es.md) · [Siguiente: Objetos mock y verificación de llamadas](../mock-objects/README.es.md)
