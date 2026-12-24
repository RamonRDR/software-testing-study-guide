# Fixtures nativas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Fixtures que vêm com o pytest. Escreva o nome como parâmetro de um teste ou de uma fixture, sem import.

## `tmp_path`

**Finalidade:** Dá a cada teste uma nova pasta vazia, para código que lê ou escreve arquivos. O pytest guarda as pastas das últimas três execuções, por isso não ponha segredos nela.

**Assinatura:** `tmp_path`, um `pathlib.Path`

**Exemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_saved_stock_can_be_loaded(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([CABLE]), path)
    assert load(path).products() == [CABLE]
```

**Aula:** [Arquivos temporários com tmp_path](../../modules/m03/tmp-path/README.pt-BR.md), [Arquivos e importação de CSV](../../modules/m05/files-and-csv/README.pt-BR.md)

## `tmp_path_factory`

**Finalidade:** Cria pastas temporárias para fixtures de escopo amplo, que não podem usar `tmp_path`. Os testes compartilham os arquivos, por isso nenhum pode alterá-los.

**Assinatura:** `tmp_path_factory.mktemp(basename, numbered=True)`

**Exemplo:**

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

**Aula:** [Arquivos temporários com tmp_path](../../modules/m03/tmp-path/README.pt-BR.md), [Escopo de fixtures](../../modules/m03/fixture-scope/README.pt-BR.md)

## `monkeypatch`

**Finalidade:** Substitui atributos e variáveis de ambiente, e os restaura quando o teste termina. Quando o código recebe a dependência como parâmetro, passe um dublê.

**Assinatura:** `monkeypatch`, com `setattr`, `setenv`, `delenv` e outros métodos

**Exemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_the_configured_buyer_gets_the_mail(monkeypatch):
    sent = []
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    monkeypatch.setattr(alerts, "send_mail", lambda *mail: sent.append(mail[0]))
    alerts.daily_alert(Stock([MOUSE]), NothingSent())
    assert sent == ["ana@example.com"]
```

**Aula:** [Substituir valores com monkeypatch](../../modules/m04/monkeypatch/README.pt-BR.md)

## `capsys`

**Finalidade:** Captura o que o código Python escreve na saída normal e na saída de erros. Não enxerga a saída de outro processo.

**Assinatura:** `capsys`, com `readouterr()`

**Exemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_an_unknown_product_is_an_error(tmp_path, capsys):
    assert main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"]) == 1
    assert "KEY-001 is not in the stock" in capsys.readouterr().err
```

**Aula:** [Testar uma linha de comando](../../modules/m05/command-line-tests/README.pt-BR.md)

## `readouterr`

**Finalidade:** Devolve o texto capturado desde a última chamada e o esvazia. Para verificar `out` e `err` da mesma ação, guarde o resultado de uma única chamada.

**Assinatura:** `capsys.readouterr()`, devolve `(out, err)`

**Exemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_each_reading_starts_empty(capsys):
    print("first")
    assert capsys.readouterr().out == "first\n"
    print("second")
    assert capsys.readouterr().out == "second\n"
```

**Aula:** [Testar uma linha de comando](../../modules/m05/command-line-tests/README.pt-BR.md)

## `capfd`

**Finalidade:** Captura o mesmo que `capsys` e também a saída de outros processos. Um teste não pode usar os dois. Para um processo que você mesmo inicia, `capture_output=True` é mais simples.

**Assinatura:** `capfd`, com `readouterr()`

**Exemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_output_of_another_process(capfd):
    subprocess.run([sys.executable, "-c", "print('label printed')"], check=True, timeout=30)
    assert "label printed" in capfd.readouterr().out
```

**Aula:** [Testar uma linha de comando](../../modules/m05/command-line-tests/README.pt-BR.md)

## `caplog`

**Finalidade:** Reúne os registros de log do teste. Verifique um registro quando alguém depende dele, por exemplo quando o log é o único sinal de um problema.

**Assinatura:** `caplog`, com `text`, `messages` e `records`

**Exemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_a_failed_alert_is_logged(caplog):
    def broken(subject, text):
        raise ConnectionRefusedError("server is down")

    alerts.notify(Stock([MOUSE]), broken, NothingSent(), DAY)
    assert "alert not sent for MOU-001" in caplog.text
```

**Aula:** [Logs e saída capturada](../../modules/m06/logs-and-captured-output/README.pt-BR.md)

## `caplog.set_level`

**Finalidade:** Aceita registros a partir deste nível, até o teste terminar. Sem ele, os registros `INFO` se perdem, porque o Python só guarda de `WARNING` para cima.

**Assinatura:** `caplog.set_level(level, logger=None)`

**Exemplo:**

```python
# from practice/m06/logs-and-captured-output/example/test_alert_log.py
def test_a_sent_alert_is_logged(caplog):
    caplog.set_level(logging.INFO)
    notify(make_stock(), lambda subject, text: None, FakeHistory(), FRIDAY)
    [record] = caplog.records
    assert record.levelno == logging.INFO
    assert "MOU-001" in record.getMessage()
```

**Aula:** [Logs e saída capturada](../../modules/m06/logs-and-captured-output/README.pt-BR.md)

## `caplog.records`

**Finalidade:** Dá cada registro com o seu nível e a sua mensagem. A forma `[record] = ...` também falha quando não há exatamente um registro.

**Assinatura:** `caplog.records`, uma lista de `logging.LogRecord`

**Exemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
def test_a_sent_alert_is_logged(caplog):
    caplog.set_level(logging.INFO)
    alerts.notify(Stock([MOUSE]), lambda subject, text: None, NothingSent(), DAY)
    [record] = caplog.records
    assert record.levelno == logging.INFO
    assert record.getMessage() == "alert sent for MOU-001"
```

**Aula:** [Logs e saída capturada](../../modules/m06/logs-and-captured-output/README.pt-BR.md)

## `request`

**Finalidade:** Diz a uma fixture quem a pediu. O uso mais comum é `request.param`, o valor atual de uma fixture com parâmetros.

**Assinatura:** `request`, com `param`, `node` e outros atributos

**Exemplo:**

```python
# from practice/m10/built-in-fixtures/test_fixtures.py
@pytest.fixture(params=["new", "loaded"])
def stock(request, tmp_path):
    if request.param == "new":
        return Stock([CABLE])
    save(Stock([CABLE]), tmp_path / "stock.json")
    return load(tmp_path / "stock.json")
```

**Aula:** [Fixtures parametrizadas](../../modules/m03/parametrized-fixtures/README.pt-BR.md)

## Executar os exemplos

Todos os exemplos passam:

```text
$ python -m pytest -q practice/m10/built-in-fixtures
..........                                                               [100%]
10 passed in 0.05s
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Opções de fixtures](../fixture-options/README.pt-BR.md) · [Próxima: Objetos mock e verificações](../mock-objects-and-checks/README.pt-BR.md)
