# Controlar el tiempo y la aleatoriedad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Hacer repetible un código que depende del reloj o del azar

## Prerrequisitos

[Dónde aplicar el patch y autospec](../where-to-patch/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Un código que usa el reloj o el azar da un resultado distinto en cada ejecución. A la prueba le quedan dos opciones malas: comprobar casi nada o repetir el cálculo del código.

La salida es elegir la fecha y el número. `new_reference` lo permite, porque recibe los dos como parámetros:

```python
# from stockroom/references.py
def new_reference(clock=date.today, rng=random):
    """Return a reference such as ORD-20270115-0427."""
    return f"ORD-{clock():%Y%m%d}-{rng.randrange(10_000):04}"
```

En el uso normal, `clock` es `date.today` y `rng` es el módulo `random`. En una prueba, `clock` puede ser cualquier función que devuelva una fecha, y `rng` cualquier objeto con el método `randrange`.

`daily_alert` llama a `date.today()` por su cuenta, así que ahí reemplazas el nombre `date` en el módulo que lo usa. No es posible reemplazar solo `date.today`: Python no permite cambios en ese tipo.

## Ejemplos

La primera prueba pasa las dos dependencias. En la segunda, `clock` es un mock cuyo `today` devuelve siempre el mismo día:

```python
# from practice/m04/controlling-time/example/test_time.py
class FixedChoice:
    def __init__(self, number):
        self.number = number

    def randrange(self, stop):
        return self.number


def test_reference_joins_the_day_and_the_number():
    reference = new_reference(lambda: date(2026, 1, 1), FixedChoice(4271))
    assert reference == "ORD-20260101-4271"


def test_the_alert_is_recorded_on_the_day_of_the_clock(monkeypatch):
    clock = Mock()
    clock.today.return_value = date(2026, 1, 15)
    monkeypatch.setattr(alerts, "date", clock)
    monkeypatch.setattr(alerts, "send_mail", Mock())
    history = Mock()
    history.was_sent.return_value = False
    mouse = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
    alerts.daily_alert(Stock([mouse]), history)
    history.record.assert_called_once_with("MOU-001", date(2026, 1, 15))
```

```bash
python -m pytest -q practice/m04/controlling-time/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m04/controlling-time/example
..                                                                       [100%]
2 passed in 0.01s
```

Las dos pruebas dan el mismo resultado hoy, a medianoche o dentro de cinco años. Los valores esperados están escritos completos, así que puedes comprobarlos leyendo.

## Errores comunes

Llamar a `date.today()` en la prueba y otra vez en el código: si pasa la medianoche entre las dos llamadas, son distintas. Construir el valor esperado con la fórmula del código: un error en la fórmula aparece en los dos lados. Depender solo de `random.Random(7)`, un generador que parte de un número elegido: repite sus resultados, pero quien lee la prueba no sabe por qué el número es 5305. Esperar con `time.sleep`: la suite se vuelve lenta y el resultado sigue dependiendo de la computadora.

## Seguridad

Un número de `random` se puede adivinar. Sirve para la referencia de un pedido, pero no para una contraseña o un código de acceso. Para eso, Python tiene el módulo `secrets`.

## Actividad guiada

Esta prueba acepta cualquier fecha y cualquier grupo de cuatro dígitos:

```python
# practice/m04/controlling-time/start/test_reference.py
import re

from stockroom.references import new_reference


def test_reference_has_a_date_and_four_digits():
    assert re.fullmatch(r"ORD-\d{8}-\d{4}", new_reference())
```

Ejecuta el verificador varias veces:

```bash
python practice/check.py m04/controlling-time
```

`reference-drops-zeros` solo aparece cuando el número tiene menos de cuatro dígitos, lo que ocurre más o menos una vez de cada diez ejecuciones. El otro defecto pone el día antes del mes, y esta prueba nunca puede verlo.

Escribe una prueba con fecha y número fijos, usando la clase `FixedChoice` del ejemplo. Elige bien los valores: ¿el 1 de enero y 4271, como en el ejemplo, encontrarían los dos defectos? Termina cuando el verificador encuentre los dos todas las veces, y compara con la [respuesta](../answers/README.es.md#controlar-el-tiempo-y-la-aleatoriedad).

## Resumen

Controla la fecha y el número, preferiblemente con parámetros. Después elige los valores que muestran el defecto, en lugar de esperar a que aparezcan por azar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Dónde aplicar el patch y autospec](../where-to-patch/README.es.md) · [Siguiente: Cuando hay demasiados mocks](../too-many-mocks/README.es.md)
