# Testes de regressão

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever um teste que falha antes da correção e passa depois dela

## Pré-requisitos

[Reduzir o caso que falha](../reducing-the-case/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Uma regressão é algo que funcionava e deixou de funcionar depois de uma mudança. Um defeito corrigido também pode voltar, por exemplo quando alguém simplifica o código sem saber por que ele foi escrito daquele jeito. Um teste de regressão fica na suíte para perceber isso.

Escreva-o nesta ordem:

1. Escreva o teste a partir do caso reduzido, antes de mexer no código.
2. Execute-o e veja-o falhar, pelo motivo do relato.
3. Corrija o código.
4. Execute-o de novo e veja-o passar, junto com o resto da suíte.

O passo 2 é o que as pessoas pulam. Um teste escrito depois da correção nunca falhou, então pode ser que ele nem detecte o defeito.

Dê ao teste o nome da regra, e não o número do relato. Daqui a um ano, o número não vai dizer nada.

## Exemplos

Esta é a regra de entrega da aula sobre reproduzir um defeito. O primeiro teste já existia, e o segundo reproduz o relato do pedido feito em uma quinta-feira:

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

Esta é a função corrigida. `test_after_the_fix.py` a contém com os mesmos dois testes:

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

Antes da correção, o teste novo falha pelo motivo do relato, uma entrega no sábado, 16 de janeiro:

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

Depois dela, os dois passam:

```text
$ python -m pytest -q practice/m06/regression-tests/example/test_after_the_fix.py
..                                                                       [100%]
2 passed in 0.02s
```

O primeiro teste continua importante. Uma correção que soma dois dias a qualquer fim de semana resolveria o sábado e quebraria o domingo, e o pedido de sexta perceberia.

## Erros comuns

Escrever a correção primeiro e confiar em um teste que sempre esteve verde. Mudar o teste junto com o código até os dois concordarem. Copiar o caso completo do relato quando o reduzido mostra a mesma regra. Apagar o teste depois de um tempo porque "isso foi corrigido há muito": é justamente aí que ele é útil.

## Segurança

Não escreva nomes de clientes, links de relatos privados nem dados reais no teste ou no nome dele. A regra basta para explicá-lo.

## Atividade guiada

Dois relatos antigos sobre os alertas foram corrigidos no Stockroom:

1. "O teclado estava com estoque baixo na sexta e recebi o alerta. No sábado ele continuava com estoque baixo, e não houve alerta."
2. "O servidor de e-mail estava fora do ar quando o alerta foi enviado. Ele voltou no mesmo dia, mas o alerta nunca chegou."

Alguém escreveu um teste para cada relato depois da correção, e nunca os viu falhar:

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

O verificador traz de volta os dois defeitos, e os dois passam sem ser encontrados. Cada teste para antes do passo em que o defeito aparece. Complete os dois e dê a eles o nome da regra. Depois veja cada defeito fazer o teste certo falhar:

```bash
python practice/check.py m06/regression-tests --show history-ignores-day
python practice/check.py m06/regression-tests --show alert-recorded-before-sending
```

Compare com a [resposta](../answers/README.pt-BR.md#testes-de-regressão).

## Resumo

Veja o teste falhar antes da correção e passar depois dela. Mantenha-o na suíte com o nome da regra, para que o defeito não volte em silêncio.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Reduzir o caso que falha](../reducing-the-case/README.pt-BR.md) · [Próxima: Encontrar o commit com git bisect](../bisecting-history/README.pt-BR.md)
