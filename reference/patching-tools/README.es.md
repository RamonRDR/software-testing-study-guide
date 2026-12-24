# Herramientas de patch

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Formas de reemplazar un valor solo durante una prueba, cuando el código no lo recibe como parámetro.

## `monkeypatch.setattr`

**Finalidad:** Reemplaza un atributo de un módulo u objeto hasta que termina la prueba. Usa el módulo que llama al nombre. Un nombre que no existe provoca un error.

**Firma:** `monkeypatch.setattr(target, name, value, raising=True)`

**Ejemplo:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_the_text_of_the_mail(monkeypatch):
    texts = []
    monkeypatch.setattr(alerts, "send_mail", lambda to, subject, text: texts.append(text))
    alerts.daily_alert(make_stock(), NothingSent())
    assert texts == ["MOU-001"]
```

**Lección:** [Reemplazar valores con monkeypatch](../../modules/m04/monkeypatch/README.es.md)

## `monkeypatch.setenv`

**Finalidad:** Define una variable de entorno durante la prueba. El valor debe ser texto. El código que leyó la variable al importarse no ve el cambio.

**Firma:** `monkeypatch.setenv(name, value, prepend=None)`

**Ejemplo:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_the_configured_buyer(mails, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]
```

**Lección:** [Reemplazar valores con monkeypatch](../../modules/m04/monkeypatch/README.es.md)

## `monkeypatch.delenv`

**Finalidad:** Elimina una variable de entorno durante la prueba. Con `raising=False`, también funciona en una computadora donde la variable no existe.

**Firma:** `monkeypatch.delenv(name, raising=True)`

**Ejemplo:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_mail_needs_a_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)
    with pytest.raises(RuntimeError, match="set STOCKROOM_MAIL_HOST"):
        send_mail("ana@example.com", "subject", "text")
```

**Lección:** [Reemplazar valores con monkeypatch](../../modules/m04/monkeypatch/README.es.md)

## `patch`

**Finalidad:** Pone un mock en el lugar de un nombre dentro del bloque `with`. Escribe el módulo que usa el nombre, no el que lo define, o se ejecuta la función real.

**Firma:** `patch(target, new=DEFAULT, spec=None, create=False, spec_set=None, autospec=None, new_callable=None, *, unsafe=False, **kwargs)`

**Ejemplo:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_one_mail_is_sent():
    with patch("stockroom.alerts.send_mail") as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once()
```

**Lección:** [Dónde aplicar el patch y autospec](../../modules/m04/where-to-patch/README.es.md)

## `autospec`

**Finalidad:** Hace que el mock rechace las llamadas que la función real rechazaría. Comprueba los parámetros, no si los valores tienen sentido.

**Firma:** `patch(target, autospec=True)`

**Ejemplo:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_a_call_without_subject_is_refused():
    with patch("stockroom.alerts.send_mail", autospec=True):
        with pytest.raises(TypeError, match="missing a required argument: 'subject'"):
            alerts.send_mail("ana@example.com")
```

**Lección:** [Dónde aplicar el patch y autospec](../../modules/m04/where-to-patch/README.es.md)

## `patch.object`

**Finalidad:** Hace lo mismo que `patch`, pero recibe el propio módulo u objeto y el nombre del atributo. La regla sobre el lugar es la misma.

**Firma:** `patch.object(target, attribute, new=DEFAULT, spec=None, create=False, spec_set=None, autospec=None, new_callable=None, *, unsafe=False, **kwargs)`

**Ejemplo:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_nothing_low_sends_nothing():
    with patch.object(alerts, "send_mail", autospec=True) as mail:
        alerts.daily_alert(Stock(), NothingSent())
    mail.assert_not_called()
```

**Lección:** [Dónde aplicar el patch y autospec](../../modules/m04/where-to-patch/README.es.md)

## `patch.dict`

**Finalidad:** Cambia elementos de un diccionario, como `os.environ`, solo dentro del bloque. Con `clear=True`, antes vacía el diccionario, incluidas las variables que el sistema necesita.

**Firma:** `patch.dict(in_dict, values=(), clear=False, **kwargs)`

**Ejemplo:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_the_buyer_only_inside_the_block(mails):
    with patch.dict(os.environ, {"STOCKROOM_BUYER": "ana@example.com"}):
        alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]
```

**Lección:** [Reemplazar valores con monkeypatch](../../modules/m04/monkeypatch/README.es.md)

## Ejecutar los ejemplos

Todos los ejemplos pasan:

```text
$ python -m pytest -q practice/m10/patching-tools
.......                                                                  [100%]
7 passed in 0.02s
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Objetos mock y verificaciones](../mock-objects-and-checks/README.es.md) · [Siguiente: Patrones de integración](../integration-patterns/README.es.md)
