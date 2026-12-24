# Respostas do M04

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respostas das atividades guiadas do M04. Tente cada atividade antes. Quando a pergunta é aberta, o texto diz o que uma boa resposta precisa ter.

## Tipos de dublês

1. Um stub: ele só precisa responder 12.
2. Um spy ou um mock. O teste precisa saber como a função foi chamada.
3. Um fake: o que uma chamada salva, outra precisa encontrar.
4. Nenhum. `decide_order` é uma regra pura, então o teste a chama diretamente.

Uma boa resposta diz o que o teste quer saber, não só o tipo de dublê.

Com `NothingSent()`, o teste falha com `assert ['MOU-001'] == []`. O stub sempre responde que não houve alerta, então a segunda chamada de `notify` envia o produto de novo. O programa está correto, mas um stub não tem memória.

## Dependências como parâmetros

Acrescente este teste ao arquivo:

```python
# from practice/m04/dependencies-as-parameters/solution/test_alerts.py
def test_an_alert_that_failed_is_tried_again():
    history = FakeHistory()
    messages = []

    def broken(subject, text):
        raise ConnectionRefusedError("server is down")

    def send(subject, text):
        messages.append((subject, text))

    assert notify(make_stock(), broken, history, DAY) == []
    assert notify(make_stock(), send, history, DAY) == ["MOU-001"]
    assert messages == [("Products to restock: 1", "MOU-001")]
```

```text
$ python practice/check.py m04/dependencies-as-parameters --solution
Tests that pass on the correct code: 2
caught  alert-recorded-before-sending: an alert that failed is recorded as sent
Planted defects caught: 1 of 1
This does not prove that the suite is complete.
```

A primeira chamada devolve uma lista vazia, porque nada foi enviado. A segunda devolve `["MOU-001"]`, porque o alerta que falhou não foi registrado. Com o defeito, o histórico já tinha o produto, e a segunda chamada devolvia uma lista vazia: o comprador não saberia do mouse naquele dia.

Uma boa resposta confere a segunda tentativa. Conferir só a primeira não basta, porque ela devolve uma lista vazia com ou sem o defeito.

## Fakes escritos à mão

Na etapa 1, o verificador diz que a suíte precisa primeiro passar no código correto. O teste novo está certo e o programa está certo. O fake não está.

O fake corrigido guarda pares:

```python
# from practice/m04/hand-written-fakes/solution/test_history.py
class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.sent

    def record(self, sku, day):
        self.sent.add((sku, day))
```

E o teste do dia seguinte é este:

```python
# from practice/m04/hand-written-fakes/solution/test_history.py
def test_the_product_is_sent_again_on_the_next_day():
    history = FakeHistory()
    assert notify(make_stock(), ignore, history, THURSDAY) == ["MOU-001"]
    assert notify(make_stock(), ignore, history, FRIDAY) == ["MOU-001"]
```

```text
$ python practice/check.py m04/hand-written-fakes --solution
Tests that pass on the correct code: 2
caught  alert-repeats: the same product is sent again on the same day
caught  m04-alert-records-day-as-text: the alert is recorded with the day as text
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Com o defeito, `record` recebe o texto `"2026-01-15"` e `was_sent` recebe uma data. O fake novo compara o par inteiro, não o encontra, e a segunda chamada envia o produto de novo. O fake antigo jogava o dia fora e não conseguia perceber.

## Substituir valores com monkeypatch

O valor é `"ana@example.com"`, que continua em `STOCKROOM_BUYER`. Na ordem inversa, o teste do comprador padrão o encontra ali. A `send_mail` trocada também continua no módulo até o fim da execução, embora aqui isso não faça nenhum teste falhar.

```python
# from practice/m04/monkeypatch/solution/test_buyer.py
@pytest.fixture
def mails(monkeypatch):
    sent = []

    def send_mail(recipient, subject, text):
        sent.append(recipient)

    monkeypatch.setattr(alerts, "send_mail", send_mail)
    return sent


def test_without_configuration_the_default_buyer_receives_it(mails, monkeypatch):
    monkeypatch.delenv("STOCKROOM_BUYER", raising=False)
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["buyer@example.com"]


def test_the_configured_buyer_receives_the_alert(mails, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]
```

```text
$ python practice/check.py m04/monkeypatch --solution
Tests that pass on the correct code: 2
caught  alert-ignores-buyer: the configured buyer is ignored
caught  m04-buyer-is-required: without a configured buyer the alert stops with an error
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Uma boa resposta usa `delenv` no primeiro teste. Só com o `setenv` do outro teste, a ordem deixa de importar, mas o resultado ainda dependeria das variáveis do computador.

## Objetos mock e verificação de chamadas

```python
# from practice/m04/mock-objects/solution/test_message.py
def test_the_low_products_are_sent():
    send = Mock()
    history = Mock()
    history.was_sent.return_value = False
    notify(make_stock(), send, history, DAY)
    send.assert_called_once_with("Products to restock: 2", "KEY-001\nMOU-001")


def test_a_failed_message_is_not_recorded():
    send = Mock(side_effect=ConnectionRefusedError("server is down"))
    history = Mock()
    history.was_sent.return_value = False
    notify(make_stock(), send, history, DAY)
    send.assert_called_once()
    history.record.assert_not_called()
```

```text
$ python practice/check.py m04/mock-objects --solution
Tests that pass on the correct code: 2
caught  m04-alert-lists-only-first: the message lists only the first product
caught  alert-recorded-before-sending: an alert that failed is recorded as sent
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

No segundo teste antigo, `history.was_sent` não estava configurado. Ele devolvia um `Mock`, que conta como verdadeiro, então `notify` acreditava que os dois alertas já tinham sido enviados. Ela nunca chamava `send`, e `record` também não era chamado, mas não pelo motivo que está no nome do teste. A linha `send.assert_called_once()` impede que isso aconteça de novo.

## Onde aplicar o patch e autospec

A linha é `raise RuntimeError("set STOCKROOM_MAIL_HOST to send mail")`, em `stockroom/mail.py`. Um mock nunca chegaria a ela.

Com o lugar correto, `m04-send-mail-needs-sender` ainda passa sem ser encontrado. Nesse defeito, `send_mail` exige mais um argumento, que `daily_alert` não passa. Em produção todo alerta pararia com `TypeError`, mas um mock comum aceita a chamada antiga. Com `autospec=True`, o mock tem os parâmetros da função atual e a recusa:

```python
# from practice/m04/where-to-patch/solution/test_daily_alert.py
def test_the_buyer_receives_the_alert(monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    with patch("stockroom.alerts.send_mail", autospec=True) as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once_with("ana@example.com", "Products to restock: 1", "MOU-001")
```

```text
$ python practice/check.py m04/where-to-patch --solution
Tests that pass on the correct code: 1
caught  alert-ignores-buyer: the configured buyer is ignored
caught  m04-send-mail-needs-sender: send_mail requires a sender, and daily_alert does not give one
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

## Controlar tempo e aleatoriedade

```python
# practice/m04/controlling-time/solution/test_reference.py
from datetime import date

from stockroom.references import new_reference


class FixedChoice:
    def __init__(self, number):
        self.number = number

    def randrange(self, stop):
        return self.number


def test_reference_has_the_date_and_four_digits():
    reference = new_reference(lambda: date(2026, 1, 5), FixedChoice(42))
    assert reference == "ORD-20260105-0042"
```

```text
$ python practice/check.py m04/controlling-time --solution
Tests that pass on the correct code: 1
caught  reference-drops-zeros: a small number loses its zeros on the left
caught  m04-reference-swaps-day-and-month: the reference has the day before the month
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

1º de janeiro e 4271 não encontrariam nenhum dos dois. O mês e o dia são ambos 01, então mudar a ordem dá o mesmo texto, e 4271 já tem quatro dígitos. Uma boa resposta tem um mês diferente do dia e um número menor que 1000. O dia 5 de janeiro dá 0105 em uma ordem e 0501 na outra, e 42 precisa de dois zeros.

## Quando há mocks demais

O mock do estoque sempre responde `["MOU-001"]`. A regra real nunca é executada, então nada nela pode fazer o teste falhar.

```python
# practice/m04/too-many-mocks/solution/test_alerts.py
from datetime import date

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock

DAY = date(2026, 1, 15)


class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.sent

    def record(self, sku, day):
        self.sent.add((sku, day))


def test_a_product_at_its_reorder_point_is_sent_once_a_day():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=5, reorder_point=5),
    ])
    history = FakeHistory()
    messages = []

    def send(subject, text):
        messages.append((subject, text))

    notify(stock, send, history, DAY)
    notify(stock, send, history, DAY)
    assert messages == [("Products to restock: 1", "MOU-001")]
```

```text
$ python practice/check.py m04/too-many-mocks --solution
Tests that pass on the correct code: 1
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  alert-repeats: the same product is sent again on the same day
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Dois dublês ficam. A lista com `send` ocupa o lugar do servidor de e-mail, que está fora do programa. O fake ocupa o lugar de um histórico que ficaria em um banco de dados, e é necessário porque o teste chama `notify` duas vezes. O estoque é real, porque é rápido e vive na memória.

Uma boa resposta também explica o que desapareceu: o teste não diz mais que `to_restock` ou `was_sent` foram chamados. Se eles deixarem de ser chamados e as mensagens continuarem certas, nada quebrou.

[Voltar ao guia](../../../docs/localized/README.pt-BR.md)
