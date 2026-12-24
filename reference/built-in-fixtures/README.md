# Built-in Fixtures

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Fixtures that come with pytest. Write the name as a parameter of a test or of a fixture, with no import.

## `tmp_path`

**Purpose:** Gives each test a new empty folder, for code that reads or writes files. pytest keeps the folders of the last three runs, so do not put secrets there.

**Signature:** `tmp_path`, a `pathlib.Path`

**Example:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_saved_stock_can_be_loaded(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([CABLE]), path)
    assert load(path).products() == [CABLE]
```

**Lesson:** [Temporary Files with tmp_path](../../modules/m03/tmp-path/README.md), [Files and CSV Import](../../modules/m05/files-and-csv/README.md)

## `tmp_path_factory`

**Purpose:** Creates temporary folders for fixtures with a wide scope, which cannot use `tmp_path`. The tests share the files, so none of them may change them.

**Signature:** `tmp_path_factory.mktemp(basename, numbered=True)`

**Example:**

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

**Lesson:** [Temporary Files with tmp_path](../../modules/m03/tmp-path/README.md), [Fixture Scope](../../modules/m03/fixture-scope/README.md)

## `monkeypatch`

**Purpose:** Replaces attributes and environment variables, and restores them when the test ends. When the code receives the dependency as a parameter, pass a double instead.

**Signature:** `monkeypatch`, with `setattr`, `setenv`, `delenv` and other methods

**Example:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_the_configured_buyer_gets_the_mail(monkeypatch):
    sent = []
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    monkeypatch.setattr(alerts, "send_mail", lambda *mail: sent.append(mail[0]))
    alerts.daily_alert(Stock([MOUSE]), NothingSent())
    assert sent == ["ana@example.com"]
```

**Lesson:** [Replacing Values with monkeypatch](../../modules/m04/monkeypatch/README.md)

## `capsys`

**Purpose:** Captures what the Python code writes to the normal output and to the error stream. It does not see the output of another process.

**Signature:** `capsys`, with `readouterr()`

**Example:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_an_unknown_product_is_an_error(tmp_path, capsys):
    assert main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"]) == 1
    assert "KEY-001 is not in the stock" in capsys.readouterr().err
```

**Lesson:** [Testing a Command Line](../../modules/m05/command-line-tests/README.md)

## `readouterr`

**Purpose:** Returns the text captured since the last call and empties it. To check `out` and `err` of the same action, keep the result of a single call.

**Signature:** `capsys.readouterr()`, returns `(out, err)`

**Example:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_each_reading_starts_empty(capsys):
    print("first")
    assert capsys.readouterr().out == "first\n"
    print("second")
    assert capsys.readouterr().out == "second\n"
```

**Lesson:** [Testing a Command Line](../../modules/m05/command-line-tests/README.md)

## `capfd`

**Purpose:** Captures the same as `capsys` and also the output of other processes. A test cannot use both. For a process that you start yourself, `capture_output=True` is simpler.

**Signature:** `capfd`, with `readouterr()`

**Example:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_output_of_another_process(capfd):
    subprocess.run([sys.executable, "-c", "print('label printed')"], check=True, timeout=30)
    assert "label printed" in capfd.readouterr().out
```

**Lesson:** [Testing a Command Line](../../modules/m05/command-line-tests/README.md)

## `caplog`

**Purpose:** Collects the log records of the test. Check a record when somebody depends on it, for example when the log is the only sign of a problem.

**Signature:** `caplog`, with `text`, `messages` and `records`

**Example:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_a_failed_alert_is_logged(caplog):
    def broken(subject, text):
        raise ConnectionRefusedError("server is down")

    alerts.notify(Stock([MOUSE]), broken, NothingSent(), DAY)
    assert "alert not sent for MOU-001" in caplog.text
```

**Lesson:** [Logs and Captured Output](../../modules/m06/logs-and-captured-output/README.md)

## `caplog.set_level`

**Purpose:** Accepts records from this level on, until the test ends. Without it, `INFO` records are lost, because Python keeps only `WARNING` and above.

**Signature:** `caplog.set_level(level, logger=None)`

**Example:**

```python
# from practice/m06/logs-and-captured-output/example/test_alert_log.py
def test_a_sent_alert_is_logged(caplog):
    caplog.set_level(logging.INFO)
    notify(make_stock(), lambda subject, text: None, FakeHistory(), FRIDAY)
    [record] = caplog.records
    assert record.levelno == logging.INFO
    assert "MOU-001" in record.getMessage()
```

**Lesson:** [Logs and Captured Output](../../modules/m06/logs-and-captured-output/README.md)

## `caplog.records`

**Purpose:** Gives each record with its level and message. The form `[record] = ...` also fails when there is not exactly one record.

**Signature:** `caplog.records`, a list of `logging.LogRecord`

**Example:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_a_sent_alert_is_logged(caplog):
    caplog.set_level(logging.INFO)
    alerts.notify(Stock([MOUSE]), lambda subject, text: None, NothingSent(), DAY)
    [record] = caplog.records
    assert record.levelno == logging.INFO
    assert record.getMessage() == "alert sent for MOU-001"
```

**Lesson:** [Logs and Captured Output](../../modules/m06/logs-and-captured-output/README.md)

## `request`

**Purpose:** Tells a fixture who asked for it. Its most common use is `request.param`, the current value of a fixture with parameters.

**Signature:** `request`, with `param`, `node` and other attributes

**Example:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
@pytest.fixture(params=["new", "loaded"])
def stock(request, tmp_path):
    if request.param == "new":
        return Stock([CABLE])
    save(Stock([CABLE]), tmp_path / "stock.json")
    return load(tmp_path / "stock.json")
```

**Lesson:** [Parametrized Fixtures](../../modules/m03/parametrized-fixtures/README.md)

## Run the examples

All the examples pass:

```text
$ python -m pytest -q practice/m10/built-in-fixtures
..........                                                               [100%]
10 passed in 0.05s
```

## Navigation

[Guide](../../README.md) · [Previous: Fixture Options](../fixture-options/README.md) · [Next: Mock Objects and Checks](../mock-objects-and-checks/README.md)
