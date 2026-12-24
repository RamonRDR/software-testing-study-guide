# Logs y salida capturada

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar salida capturada y logs como evidencia, y probar los registros de log importantes

## Prerrequisitos

[Depurar con pdb](../debugging-with-pdb/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Mientras se ejecuta una prueba, pytest guarda lo que el código imprime y lo que escribe en el log. Si la prueba pasa, no ves nada. Si falla, el informe muestra ambos, en las secciones "Captured stdout call" y "Captured log call". Son evidencia de lo que ocurrió antes del fallo.

Un `print` que añades para investigar es temporal. Un log forma parte del programa: cada registro tiene un nivel, como `INFO` o `ERROR`, el nombre de la parte que lo escribió y un mensaje. Quien cuida del programa lee el log cuando no se está ejecutando ninguna prueba.

La mayoría de los registros no necesita prueba. Prueba un registro cuando alguien depende de él, lo que ocurre sobre todo cuando el log es la única señal de un problema. Es el caso de `notify`. Devuelve una lista vacía cuando no hay nada que enviar, y también cuando el mensaje no se pudo enviar:

```python
# from stockroom/alerts.py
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

Solo el log distingue las dos situaciones.

## Ejemplos

En esta prueba el servidor de correo está siempre caído. La expectativa está equivocada a propósito, para que veas la evidencia:

```python
# from practice/m06/logs-and-captured-output/example/test_alert_evidence.py
def send(subject, text):
    print(f"calling the mail server: {subject}")
    raise ConnectionRefusedError("server is down")


def test_a_low_product_is_sent():
    skus = notify(make_stock(), send, FakeHistory(), FRIDAY)
    # Wrong on purpose: send always fails, and the lesson uses this failure.
    assert skus == ["MOU-001"]
```

La segunda prueba comprueba un registro. `caplog` es una fixture de pytest que recoge los registros de log. `caplog.records` es la lista, `levelno` es el nivel, y `getMessage()` devuelve el texto completo:

```python
# from practice/m06/logs-and-captured-output/example/test_alert_log.py
def test_a_sent_alert_is_logged(caplog):
    caplog.set_level(logging.INFO)
    notify(make_stock(), lambda subject, text: None, FakeHistory(), FRIDAY)
    [record] = caplog.records
    assert record.levelno == logging.INFO
    assert "MOU-001" in record.getMessage()
```

`notify` escribe este registro con el nivel `INFO`. Por defecto, Python ignora los niveles por debajo de `WARNING`, así que la prueba pide `INFO` con `caplog.set_level`.

```bash
python -m pytest -q practice/m06/logs-and-captured-output/example/test_alert_evidence.py
python -m pytest -q practice/m06/logs-and-captured-output/example/test_alert_log.py
```

## Resultados esperados

```text
$ python -m pytest -q practice/m06/logs-and-captured-output/example/test_alert_evidence.py
F                                                                        [100%]
=================================== FAILURES ===================================
__________________________ test_a_low_product_is_sent __________________________

    def test_a_low_product_is_sent():
        skus = notify(make_stock(), send, FakeHistory(), FRIDAY)
        # Wrong on purpose: send always fails, and the lesson uses this failure.
>       assert skus == ["MOU-001"]
E       AssertionError: assert [] == ['MOU-001']
E         
E         Right contains one more item: 'MOU-001'
E         Use -v to get more diff

practice/m06/logs-and-captured-output/example/test_alert_evidence.py:34: AssertionError
----------------------------- Captured stdout call -----------------------------
calling the mail server: Products to restock: 1
------------------------------ Captured log call -------------------------------
ERROR    stockroom.alerts:alerts.py:23 alert not sent for MOU-001: server is down
=========================== short test summary info ============================
FAILED practice/m06/logs-and-captured-output/example/test_alert_evidence.py::test_a_low_product_is_sent
1 failed in 0.02s
```

El `assert` solo dice que la lista está vacía. La salida capturada dice que se llamó al servidor, así que había un producto que enviar. El log dice por qué no funcionó: "server is down".

```text
$ python -m pytest -q practice/m06/logs-and-captured-output/example/test_alert_log.py
.                                                                        [100%]
1 passed in 0.01s
```

`[record] = caplog.records` también comprueba algo: falla si no hay ningún registro o si hay más de uno.

## Errores comunes

Dejar un `print` en el código después de la investigación. Esperar un registro `INFO` sin `caplog.set_level`: la lista llega vacía. Comparar el texto completo de un mensaje: un pequeño cambio en la redacción rompería la prueba, así que comprueba el nivel y los datos que alguien necesita.

## Seguridad

Un log se guarda mucho tiempo y lo lee mucha gente. No escribas en él contraseñas ni datos personales, y tampoco los imprimas para investigar, porque el informe de una prueba que falla los muestra.

## Actividad guiada

Esta prueba pasa, pero comprueba solo el valor devuelto:

```python
# from practice/m06/logs-and-captured-output/start/test_failed_alert.py
def broken_send(subject, text):
    raise ConnectionRefusedError("server is down")


def test_a_failed_alert_returns_no_sku():
    assert notify(make_stock(), broken_send, FakeHistory(), FRIDAY) == []
```

```bash
python practice/check.py m06/logs-and-captured-output
```

Tres defectos pasan sin ser encontrados. Escribe una prueba más, para el log de una alerta que falló. Decide qué necesita encontrar ahí una persona: qué gravedad debe tener el registro, qué producto nombra y qué más. ¿Esta prueba necesita `caplog.set_level`? Compara con la [respuesta](../answers/README.es.md#logs-y-salida-capturada).

## Resumen

Cuando una prueba falla, lee la salida capturada y el log antes de cambiar el código. Cuando un registro es la única señal de un problema, prueba su nivel y sus datos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Depurar con pdb](../debugging-with-pdb/README.es.md) · [Siguiente: Reproducir un defecto](../reproducing-a-defect/README.es.md)
