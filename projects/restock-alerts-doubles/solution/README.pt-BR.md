# Restock Alerts with Test Doubles: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

O fake do histórico e o estoque são compartilhados:

```python
# practice/m09/restock-alerts-doubles/solution/conftest.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


class FakeHistory:
    """Remember the alerts in memory, by product and day, as SqliteHistory does."""

    def __init__(self):
        self.alerts = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.alerts

    def record(self, sku, day):
        self.alerts.add((sku, day))


@pytest.fixture
def history():
    return FakeHistory()


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
```

Os testes de `notify`, sem nenhum mock:

```python
# practice/m09/restock-alerts-doubles/solution/test_notify.py
from datetime import date

import pytest

from stockroom.alerts import notify

THURSDAY = date(2027, 1, 14)
FRIDAY = date(2027, 1, 15)


@pytest.fixture
def messages():
    return []


@pytest.fixture
def send(messages):
    return lambda subject, text: messages.append((subject, text))


def test_the_buyer_receives_one_message_with_the_low_products(
        stock, send, history, messages):
    assert notify(stock, send, history, FRIDAY) == ["KEY-001", "MOU-001"]
    assert messages == [("Products to restock: 2", "KEY-001\nMOU-001")]


def test_nothing_is_sent_when_no_product_is_low(stock, send, history, messages):
    stock.receive("KEY-001", 10)
    stock.receive("MOU-001", 10)
    assert notify(stock, send, history, FRIDAY) == []
    assert messages == []


def test_a_second_call_on_the_same_day_sends_nothing(stock, send, history, messages):
    notify(stock, send, history, FRIDAY)
    assert notify(stock, send, history, FRIDAY) == []
    assert len(messages) == 1


def test_a_product_that_becomes_low_later_is_sent_alone(
        stock, send, history, messages):
    notify(stock, send, history, FRIDAY)
    stock.remove("CAB-001", 6)
    assert notify(stock, send, history, FRIDAY) == ["CAB-001"]
    assert messages[1:] == [("Products to restock: 1", "CAB-001")]


def test_the_products_are_sent_again_on_the_next_day(stock, send, history):
    notify(stock, send, history, THURSDAY)
    assert notify(stock, send, history, FRIDAY) == ["KEY-001", "MOU-001"]


@pytest.mark.parametrize("error", [ConnectionRefusedError, TimeoutError])
def test_a_message_that_failed_is_tried_again(stock, send, history, messages, error):
    def broken_send(subject, text):
        raise error("no answer")

    assert notify(stock, broken_send, history, FRIDAY) == []
    assert notify(stock, send, history, FRIDAY) == ["KEY-001", "MOU-001"]
    assert len(messages) == 1
```

E os testes de `daily_alert`, com os dois únicos:

```python
# practice/m09/restock-alerts-doubles/solution/test_daily_alert.py
from datetime import date
from unittest.mock import Mock, patch

import pytest

from stockroom import alerts

FRIDAY = date(2027, 1, 15)


@pytest.fixture
def send_mail(monkeypatch):
    clock = Mock()
    clock.today.return_value = FRIDAY
    monkeypatch.setattr(alerts, "date", clock)
    with patch("stockroom.alerts.send_mail", autospec=True) as double:
        yield double


def test_the_configured_buyer_receives_the_mail(stock, history, send_mail, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    alerts.daily_alert(stock, history)
    send_mail.assert_called_once_with(
        "ana@example.com", "Products to restock: 2", "KEY-001\nMOU-001")


def test_without_configuration_the_default_buyer_receives_it(
        stock, history, send_mail, monkeypatch):
    monkeypatch.delenv("STOCKROOM_BUYER", raising=False)
    alerts.daily_alert(stock, history)
    send_mail.assert_called_once_with(
        "buyer@example.com", "Products to restock: 2", "KEY-001\nMOU-001")


def test_the_alert_belongs_to_the_day_of_the_clock(stock, history, send_mail):
    alerts.daily_alert(stock, history)
    assert history.was_sent("MOU-001", FRIDAY)
    assert alerts.daily_alert(stock, history) == []
```

## Resultado esperado

```text
$ python practice/check.py m09/restock-alerts-doubles --solution
Tests that pass on the correct code: 10
caught  m09-alert-sent-without-products: a message is sent when there is nothing to restock
caught  m09-alert-counts-every-product: the subject counts all the products of the stock
caught  m09-alert-one-message-each: the buyer receives one message for each product
caught  m09-alert-returns-earlier-ones: the result includes products that were not in the message
caught  m09-alert-records-only-first: only the first product of the message is recorded
caught  m09-alert-handles-only-timeout: a refused connection stops the program
caught  alert-recorded-before-sending: an alert that failed is recorded as sent
caught  alert-ignores-buyer: the configured buyer is ignored
caught  m09-alert-dated-tomorrow: the daily alert is recorded on the next day
Planted defects caught: 9 of 9
This does not prove that the suite is complete.
```

## Decisões

**O que a suíte original provava.** O primeiro teste repetia o código linha por linha. O segundo só sabia que `send` foi chamada. O terceiro substituía a própria `notify`, então nada da mensagem era testado. O único defeito encontrado foi encontrado por acaso: um `Mock` não tem `len()`, e o teste parou com um `TypeError`. Uma falha assim não diz qual regra quebrou.

**Um dublê para cada fronteira, e nenhum por dentro.**

| Dependência | Nos testes | Motivo |
|---|---|---|
| `Stock` e as regras | Os reais | Ficam na memória, são rápidos e decidem quem precisa de reposição |
| Histórico | Um fake | A regra "uma vez por dia" precisa de memória entre duas chamadas |
| `send`, em `notify` | Uma função que preenche uma lista | Só importa o que foi enviado |
| `send_mail`, em `daily_alert` | Um patch com `autospec` | Ela alcançaria a rede, e os parâmetros dela precisam ser respeitados |
| Data | Um mock com um dia fixo | O resultado mudaria todo dia |

**Os produtos foram escolhidos para separar os defeitos.** Há três produtos, e dois estão com estoque baixo. Com um só, uma mensagem para cada produto e um registro só do primeiro pareceriam certos. O cabo, que não está com estoque baixo, mostra uma contagem errada.

**A segunda chamada é onde a memória aparece.** A suíte nunca pergunta se `record` foi chamado. Ela chama `notify` de novo e olha o que o comprador recebe. Isso encontra um alerta que não foi registrado, um registrado só em parte e um registrado antes de uma falha, sempre com a mesma pergunta.

**Dois tipos de falha.** `ConnectionRefusedError` e `TimeoutError` são ambos `OSError`. Só com o tempo esgotado, o defeito `m09-alert-handles-only-timeout` passaria, e é a conexão recusada que acontece quando o servidor está fora do ar.

**Aqui um mock é a melhor ferramenta.** `daily_alert` cria sozinha a função `send`, então não há parâmetro para usar. A chamada a `send_mail` é o resultado visível: o destinatário, o assunto e o texto saem do programa ali. Por isso `assert_called_once_with` é o certo para esta chamada, e seria errado para `history.record`.

**Alternativas recusadas:**

- `SqliteHistory` em memória no lugar do fake. Funcionaria e é rápido. O fake foi escolhido porque esta suíte trata dos alertas, e uma falha no banco deve aparecer em outra. A primeira extensão junta os dois.
- Verificar o log da falha. É um bom teste, e ele está na aula [Logs e saída capturada](../../../modules/m06/logs-and-captured-output/README.pt-BR.md).
- Mudar `daily_alert` para receber o comprador e o relógio. Isso eliminaria os dois patches, mas este projeto não muda o código.

## Extensões

**1. Os mesmos testes para os dois históricos.**

```python
# practice/m09/restock-alerts-doubles/extension/test_two_histories.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.database import SqliteHistory

THURSDAY = date(2027, 1, 14)
FRIDAY = date(2027, 1, 15)


class FakeHistory:
    def __init__(self):
        self.alerts = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.alerts

    def record(self, sku, day):
        self.alerts.add((sku, day))


@pytest.fixture(params=["fake", "sqlite"])
def history(request):
    if request.param == "fake":
        yield FakeHistory()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteHistory(connection)


def test_an_alert_counts_for_one_product_and_one_day(history):
    history.record("MOU-001", FRIDAY)
    assert history.was_sent("MOU-001", FRIDAY)
    assert not history.was_sent("MOU-001", THURSDAY)
    assert not history.was_sent("CAB-001", FRIDAY)


def test_recording_twice_changes_nothing(history):
    history.record("MOU-001", FRIDAY)
    history.record("MOU-001", FRIDAY)
    assert history.was_sent("MOU-001", FRIDAY)
```

Eles protegem o fake. Se alguém mudar `SqliteHistory`, por exemplo para registrar um alerta por semana, os casos do fake e os do SQLite deixam de concordar, e sabemos que os testes de `notify` passaram a acreditar em algo que não é mais verdade.

**2. Um erro de programação precisa aparecer.**

```python
# practice/m09/restock-alerts-doubles/extension/test_programming_error.py
from datetime import date

import pytest

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock


class NothingSent:
    def was_sent(self, sku, day):
        return False


def test_an_error_that_is_not_of_the_mail_is_not_hidden():
    def wrong_send(subject):
        """This function forgot the text, so the call raises TypeError."""

    stock = Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])
    with pytest.raises(TypeError):
        notify(stock, wrong_send, NothingSent(), date(2027, 1, 15))
```

A função esqueceu um parâmetro, então a chamada gera `TypeError`. Se `notify` tivesse `except Exception`, o erro viraria uma linha no log, o comprador não receberia nada, e pareceria um problema do servidor de e-mail. Os nove defeitos não incluem este. O teste acima o encontra.

**3. Uma mudança que mantém o comportamento.** Esta é a primeira linha de `notify` no projeto:

```python
# from stockroom/alerts.py
    skus = [sku for sku in stock.to_restock() if not history.was_sent(sku, today)]
```

E na cópia, com `from stockroom.rules import needs_restock` no começo do arquivo:

```python
    skus = [p.sku for p in stock.products()
            if needs_restock(p) and not history.was_sent(p.sku, today)]
```

O resultado é o mesmo para qualquer estoque. Na suíte original, dois dos três testes falham, porque o mock só conhece `to_restock`. Na solução, todos passam. É a outra queixa da equipe, reproduzida: um teste que falha sem defeito ensina as pessoas a ignorar as falhas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
