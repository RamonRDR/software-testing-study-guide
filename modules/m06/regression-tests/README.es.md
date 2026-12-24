# Pruebas de regresión

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir una prueba que falla antes de la corrección y pasa después

## Prerrequisitos

[Reducir el caso que falla](../reducing-the-case/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Una regresión es algo que funcionaba y dejó de funcionar después de un cambio. Un defecto corregido también puede volver, por ejemplo cuando alguien simplifica el código sin saber por qué se escribió así. Una prueba de regresión se queda en la suite para notarlo.

Escríbela en este orden:

1. Escribe la prueba a partir del caso reducido, antes de tocar el código.
2. Ejecútala y mírala fallar, por el motivo del informe.
3. Corrige el código.
4. Ejecútala de nuevo y mírala pasar, junto con el resto de la suite.

El paso 2 es el que la gente se salta. Una prueba escrita después de la corrección nunca ha fallado, así que quizá ni siquiera detecte el defecto.

Dale a la prueba el nombre de la regla, y no el número del informe. Dentro de un año, el número no dirá nada.

## Ejemplos

Esta es la regla de entrega de la lección sobre reproducir un defecto. La primera prueba ya existía, y la segunda reproduce el informe del pedido hecho un jueves:

```python
# practice/m06/regression-tests/example/test_before_the_fix.py
from datetime import date, timedelta


def delivery_day(today):
    """Two days after the order. A weekend moves it to Monday."""
    day = today + timedelta(days=2)
    if day.weekday() > 5:
        day += timedelta(days=1)
    return day


def test_order_on_friday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 15)) == date(2027, 1, 18)


def test_order_on_thursday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 14)) == date(2027, 1, 18)
```

Esta es la función corregida. `test_after_the_fix.py` la contiene con las mismas dos pruebas:

```python
# from practice/m06/regression-tests/example/test_after_the_fix.py
def delivery_day(today):
    """Two days after the order. A weekend moves it to Monday."""
    day = today + timedelta(days=2)
    while day.weekday() >= 5:
        day += timedelta(days=1)
    return day
```

```bash
python -m pytest -q --tb=short practice/m06/regression-tests/example/test_before_the_fix.py
python -m pytest -q practice/m06/regression-tests/example/test_after_the_fix.py
```

## Resultados esperados

Antes de la corrección, la prueba nueva falla por el motivo del informe, una entrega el sábado 16 de enero:

```text
$ python -m pytest -q --tb=short practice/m06/regression-tests/example/test_before_the_fix.py
.F                                                                       [100%]
=================================== FAILURES ===================================
___________________ test_order_on_thursday_arrives_on_monday ___________________
practice/m06/regression-tests/example/test_before_the_fix.py:18: in test_order_on_thursday_arrives_on_monday
    assert delivery_day(date(2027, 1, 14)) == date(2027, 1, 18)
E   assert datetime.date(2027, 1, 16) == datetime.date(2027, 1, 18)
E    +  where datetime.date(2027, 1, 16) = delivery_day(datetime.date(2027, 1, 14))
E    +    where datetime.date(2027, 1, 14) = date(2027, 1, 14)
E    +  and   datetime.date(2027, 1, 18) = date(2027, 1, 18)
=========================== short test summary info ============================
FAILED practice/m06/regression-tests/example/test_before_the_fix.py::test_order_on_thursday_arrives_on_monday
1 failed, 1 passed in 0.02s
```

Después de ella, las dos pasan:

```text
$ python -m pytest -q practice/m06/regression-tests/example/test_after_the_fix.py
..                                                                       [100%]
2 passed in 0.02s
```

La primera prueba sigue siendo importante. Una corrección que suma dos días a cualquier fin de semana resolvería el sábado y rompería el domingo, y el pedido del viernes lo notaría.

## Errores comunes

Escribir primero la corrección y confiar en una prueba que siempre estuvo en verde. Cambiar la prueba junto con el código hasta que los dos coincidan. Copiar el caso completo del informe cuando el reducido muestra la misma regla. Borrar la prueba después de un tiempo porque "eso se corrigió hace mucho": es justo entonces cuando resulta útil.

## Seguridad

No escribas nombres de clientes, enlaces a informes privados ni datos reales en la prueba o en su nombre. La regla basta para explicarla.

## Actividad guiada

Dos informes antiguos sobre las alertas se corrigieron en Stockroom:

1. "El viernes quedaban pocos teclados y recibí la alerta. El sábado seguían quedando pocos, y no hubo alerta."
2. "El servidor de correo estaba caído cuando se envió la alerta. Volvió el mismo día, pero la alerta nunca llegó."

Alguien escribió una prueba para cada informe después de la corrección, y nunca las vio fallar:

```python
# from practice/m06/regression-tests/start/test_alert_reports.py
@pytest.fixture
def history():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteHistory(connection)


def make_stock():
    return Stock([Product("KEY-001", "Keyboard", quantity=1, reorder_point=2)])


def working_send(subject, text):
    pass


def broken_send(subject, text):
    raise ConnectionRefusedError("server is down")


def test_report_1_no_alert_on_the_next_day(history):
    assert notify(make_stock(), working_send, history, FRIDAY) == ["KEY-001"]


def test_report_2_no_alert_after_the_server_came_back(history):
    assert notify(make_stock(), broken_send, history, FRIDAY) == []
```

```bash
python practice/check.py m06/regression-tests
```

El verificador trae de vuelta los dos defectos, y los dos quedan sin encontrar. Cada prueba se detiene antes del paso en que aparece el defecto. Completa las dos y dales el nombre de la regla. Después mira cómo cada defecto hace fallar la prueba que le corresponde:

```bash
python practice/check.py m06/regression-tests --show history-ignores-day
python practice/check.py m06/regression-tests --show alert-recorded-before-sending
```

Compara con la [respuesta](../answers/README.es.md#pruebas-de-regresión).

## Resumen

Comprueba que la prueba falla antes de la corrección y pasa después. Mantenla en la suite con el nombre de la regla, para que el defecto no vuelva en silencio.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Reducir el caso que falla](../reducing-the-case/README.es.md) · [Siguiente: Encontrar el commit con git bisect](../bisecting-history/README.es.md)
