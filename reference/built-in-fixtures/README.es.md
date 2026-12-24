# Fixtures integradas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Fixtures que vienen con pytest. Escribe el nombre como parámetro de una prueba o de una fixture, sin import.

## `tmp_path`

**Finalidad:** Da a cada prueba una nueva carpeta vacía, para código que lee o escribe archivos. pytest conserva las carpetas de las tres últimas ejecuciones, así que no pongas secretos en ella.

**Firma:** `tmp_path`, un `pathlib.Path`

**Ejemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_saved_stock_can_be_loaded(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([CABLE]), path)
    assert load(path).products() == [CABLE]
```

**Lección:** [Archivos temporales con tmp_path](../../modules/m03/tmp-path/README.es.md), [Archivos e importación de CSV](../../modules/m05/files-and-csv/README.es.md)

## `tmp_path_factory`

**Finalidad:** Crea carpetas temporales para fixtures de alcance amplio, que no pueden usar `tmp_path`. Las pruebas comparten los archivos, así que ninguna puede cambiarlos.

**Firma:** `tmp_path_factory.mktemp(basename, numbered=True)`

**Ejemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
@pytest.fixture(scope="module")
def saved_file(tmp_path_factory):
    path = tmp_path_factory.mktemp("stock") / "stock.json"
    save(Stock([CABLE, MOUSE]), path)
    return path


def test_loaded_stock_needs_mice(saved_file):
    assert load(saved_file).to_restock() == ["MOU-001"]
```

**Lección:** [Archivos temporales con tmp_path](../../modules/m03/tmp-path/README.es.md), [Alcance de las fixtures](../../modules/m03/fixture-scope/README.es.md)

## `monkeypatch`

**Finalidad:** Reemplaza atributos y variables de entorno, y los restaura cuando termina la prueba. Cuando el código recibe la dependencia como parámetro, pasa un doble.

**Firma:** `monkeypatch`, con `setattr`, `setenv`, `delenv` y otros métodos

**Ejemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_the_configured_buyer_gets_the_mail(monkeypatch):
    sent = []
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    monkeypatch.setattr(alerts, "send_mail", lambda *mail: sent.append(mail[0]))
    alerts.daily_alert(Stock([MOUSE]), NothingSent())
    assert sent == ["ana@example.com"]
```

**Lección:** [Reemplazar valores con monkeypatch](../../modules/m04/monkeypatch/README.es.md)

## `capsys`

**Finalidad:** Captura lo que el código Python escribe en la salida normal y en la salida de errores. No ve la salida de otro proceso.

**Firma:** `capsys`, con `readouterr()`

**Ejemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_an_unknown_product_is_an_error(tmp_path, capsys):
    assert main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"]) == 1
    assert "KEY-001 is not in the stock" in capsys.readouterr().err
```

**Lección:** [Probar una línea de comandos](../../modules/m05/command-line-tests/README.es.md)

## `readouterr`

**Finalidad:** Devuelve el texto capturado desde la última llamada y lo vacía. Para comprobar `out` y `err` de la misma acción, guarda el resultado de una sola llamada.

**Firma:** `capsys.readouterr()`, devuelve `(out, err)`

**Ejemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_each_reading_starts_empty(capsys):
    print("first")
    assert capsys.readouterr().out == "first\n"
    print("second")
    assert capsys.readouterr().out == "second\n"
```

**Lección:** [Probar una línea de comandos](../../modules/m05/command-line-tests/README.es.md)

## `capfd`

**Finalidad:** Captura lo mismo que `capsys` y también la salida de otros procesos. Una prueba no puede usar los dos. Para un proceso que inicias tú, `capture_output=True` es más sencillo.

**Firma:** `capfd`, con `readouterr()`

**Ejemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_output_of_another_process(capfd):
    subprocess.run([sys.executable, "-c", "print('label printed')"], check=True, timeout=30)
    assert "label printed" in capfd.readouterr().out
```

**Lección:** [Probar una línea de comandos](../../modules/m05/command-line-tests/README.es.md)

## `caplog`

**Finalidad:** Reúne los registros de log de la prueba. Comprueba un registro cuando alguien depende de él, por ejemplo cuando el log es la única señal de un problema.

**Firma:** `caplog`, con `text`, `messages` y `records`

**Ejemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_a_failed_alert_is_logged(caplog):
    def broken(subject, text):
        raise ConnectionRefusedError("server is down")

    alerts.notify(Stock([MOUSE]), broken, NothingSent(), DAY)
    assert "alert not sent for MOU-001" in caplog.text
```

**Lección:** [Logs y salida capturada](../../modules/m06/logs-and-captured-output/README.es.md)

## `caplog.set_level`

**Finalidad:** Acepta registros a partir de este nivel, hasta que termina la prueba. Sin él, los registros `INFO` se pierden, porque Python solo conserva los de `WARNING` en adelante.

**Firma:** `caplog.set_level(level, logger=None)`

**Ejemplo:**

```python
# from practice/m06/logs-and-captured-output/example/test_alert_log.py
def test_a_sent_alert_is_logged(caplog):
    caplog.set_level(logging.INFO)
    notify(make_stock(), lambda subject, text: None, FakeHistory(), FRIDAY)
    [record] = caplog.records
    assert record.levelno == logging.INFO
    assert "MOU-001" in record.getMessage()
```

**Lección:** [Logs y salida capturada](../../modules/m06/logs-and-captured-output/README.es.md)

## `caplog.records`

**Finalidad:** Da cada registro con su nivel y su mensaje. La forma `[record] = ...` también falla cuando no hay exactamente un registro.

**Firma:** `caplog.records`, una lista de `logging.LogRecord`

**Ejemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_a_sent_alert_is_logged(caplog):
    caplog.set_level(logging.INFO)
    alerts.notify(Stock([MOUSE]), lambda subject, text: None, NothingSent(), DAY)
    [record] = caplog.records
    assert record.levelno == logging.INFO
    assert record.getMessage() == "alert sent for MOU-001"
```

**Lección:** [Logs y salida capturada](../../modules/m06/logs-and-captured-output/README.es.md)

## `request`

**Finalidad:** Le dice a una fixture quién la pidió. Su uso más común es `request.param`, el valor actual de una fixture con parámetros.

**Firma:** `request`, con `param`, `node` y otros atributos

**Ejemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
@pytest.fixture(params=["new", "loaded"])
def stock(request, tmp_path):
    if request.param == "new":
        return Stock([CABLE])
    save(Stock([CABLE]), tmp_path / "stock.json")
    return load(tmp_path / "stock.json")
```

**Lección:** [Fixtures parametrizadas](../../modules/m03/parametrized-fixtures/README.es.md)

## Ejecutar los ejemplos

Todos los ejemplos pasan:

```text
$ python -m pytest -q practice/m10/built-in-fixtures
..........                                                               [100%]
10 passed in 0.05s
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Opciones de fixtures](../fixture-options/README.es.md) · [Siguiente: Objetos mock y verificaciones](../mock-objects-and-checks/README.es.md)
