# Logs e saída capturada

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar saída capturada e logs como evidência, e testar os registros de log importantes

## Pré-requisitos

[Depurar com pdb](../debugging-with-pdb/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Enquanto um teste é executado, o pytest guarda o que o código imprime e o que ele escreve no log. Se o teste passa, você não vê nada. Se falha, o relatório mostra os dois, nas seções "Captured stdout call" e "Captured log call". Eles são evidências do que aconteceu antes da falha.

Um `print` que você põe para investigar é temporário. Um log faz parte do programa: cada registro tem um nível, como `INFO` ou `ERROR`, o nome da parte que o escreveu e uma mensagem. Quem cuida do programa lê o log quando nenhum teste está sendo executado.

A maioria dos registros não precisa de teste. Teste um registro quando alguém depende dele, o que acontece principalmente quando o log é o único sinal de um problema. É o caso de `notify`. Ela devolve uma lista vazia quando não há nada para enviar, e também quando a mensagem não pôde ser enviada:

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

Só o log distingue as duas situações.

## Exemplos

Neste teste o servidor de e-mail está sempre fora do ar. A expectativa está errada de propósito, para você ver as evidências:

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

O segundo teste confere um registro. `caplog` é uma fixture do pytest que recolhe os registros de log. `caplog.records` é a lista, `levelno` é o nível, e `getMessage()` devolve o texto completo:

```python
# from practice/m06/logs-and-captured-output/example/test_alert_log.py
def test_a_sent_alert_is_logged(caplog):
    caplog.set_level(logging.INFO)
    notify(make_stock(), lambda subject, text: None, FakeHistory(), FRIDAY)
    [record] = caplog.records
    assert record.levelno == logging.INFO
    assert "MOU-001" in record.getMessage()
```

`notify` escreve este registro com o nível `INFO`. Por padrão, o Python ignora os níveis abaixo de `WARNING`, então o teste pede `INFO` com `caplog.set_level`.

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

O `assert` só diz que a lista está vazia. A saída capturada diz que o servidor foi chamado, então havia um produto para enviar. O log diz por que não funcionou: "server is down".

```text
$ python -m pytest -q practice/m06/logs-and-captured-output/example/test_alert_log.py
.                                                                        [100%]
1 passed in 0.01s
```

`[record] = caplog.records` também confere algo: falha se não houver nenhum registro ou se houver mais de um.

## Erros comuns

Deixar um `print` no código depois da investigação. Esperar um registro `INFO` sem `caplog.set_level`: a lista vem vazia. Comparar o texto completo de uma mensagem: uma pequena mudança na redação quebraria o teste, então confira o nível e os dados de que alguém precisa.

## Segurança

Um log fica guardado por muito tempo e é lido por muita gente. Não escreva nele senhas nem dados pessoais, e também não os imprima para investigar, porque o relatório de um teste que falha os mostra.

## Atividade guiada

Este teste passa, mas confere só o valor devolvido:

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

Três defeitos passam sem ser encontrados. Escreva mais um teste, para o log de um alerta que falhou. Decida o que uma pessoa precisa encontrar ali: qual deve ser a gravidade do registro, que produto ele cita e o que mais. Este teste precisa de `caplog.set_level`? Compare com a [resposta](../answers/README.pt-BR.md#logs-e-saída-capturada).

## Resumo

Quando um teste falha, leia a saída capturada e o log antes de mudar o código. Quando um registro é o único sinal de um problema, teste o nível e os dados dele.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Depurar com pdb](../debugging-with-pdb/README.pt-BR.md) · [Próxima: Reproduzir um defeito](../reproducing-a-defect/README.pt-BR.md)
