# Flaky Suite Rescue: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

Estas são as causas. A ordem é aquela em que elas costumam aparecer:

| Causa | Onde | Evidência | Como fazê-la aparecer sempre |
|---|---|---|---|
| Estado compartilhado de que um teste precisa | `HISTORY`: o segundo alerta só fica vazio porque outro teste registrou o primeiro | Falha sozinho, sempre com os mesmos dois SKUs | Executá-lo sozinho |
| Estado compartilhado que um teste suja | `STOCK` e `MESSAGES`: a entrega do mouse muda o que a mensagem contém | O teste da mensagem falha quando vem antes da entrega | Executá-lo sozinho |
| Ordem de um conjunto | `skus_sent` junta os elementos de um conjunto | Os mesmos dois SKUs, às vezes na outra ordem | Fixar `PYTHONHASHSEED`, ou deixar que o verificador faça isso |
| Acaso | `test_a_reference_has_the_date_and_a_number` espera 0791, o quarto número depois da semente de outro teste | Sozinho, o número é outro em quase toda execução | Executá-lo sozinho |
| Relógio | `date.today()` é lido mais de uma vez na mesma verificação | Nenhuma em uma execução normal. Você a encontra lendo | Dar duas datas diferentes, como à meia-noite |

O estado compartilhado escondia a ordem do conjunto. Enquanto a entrega vinha antes, só um SKU estava com estoque baixo, e um conjunto com um elemento só tem uma ordem. Com um estoque novo para cada teste, há dois SKUs, e a segunda causa aparece.

```python
# practice/m09/flaky-suite-rescue/solution/test_alerts.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock

FRIDAY = date(2027, 1, 15)


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.fixture
def history():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteHistory(connection)


@pytest.fixture
def messages():
    return []


@pytest.fixture
def send(messages):
    def send(subject, text):
        messages.append(text)
    return send


def broken_send(subject, text):
    raise ConnectionRefusedError("server is down")


def test_a_delivery_takes_the_mouse_off_the_list(stock):
    stock.receive("MOU-001", 5)
    assert stock.to_restock() == ["KEY-001"]


def test_a_failed_alert_is_not_in_the_history(stock, history):
    notify(stock, broken_send, history, FRIDAY)
    assert not history.was_sent("KEY-001", FRIDAY)


def test_the_message_has_the_low_products(stock, history, messages, send):
    notify(stock, send, history, FRIDAY)
    assert messages == ["KEY-001\nMOU-001"]


def test_the_second_alert_of_the_day_sends_nothing(stock, history, messages, send):
    notify(stock, send, history, FRIDAY)
    messages.clear()
    assert notify(stock, send, history, FRIDAY) == []
    assert messages == []
```

```python
# practice/m09/flaky-suite-rescue/solution/test_references.py
import random
from datetime import date

from stockroom.references import new_reference


def fifth_of_january():
    return date(2027, 1, 5)


class SmallNumber:
    """Chance under control: the choice is always the same small number."""

    def randrange(self, stop):
        return 42


def test_the_same_seed_gives_the_same_reference():
    first = new_reference(fifth_of_january, random.Random(7))
    assert new_reference(fifth_of_january, random.Random(7)) == first


def test_a_reference_has_the_date_and_four_digits():
    assert new_reference(fifth_of_january, SmallNumber()) == "ORD-20270105-0042"
```

`test_two_references_are_different` foi retirado. `new_reference` não promete referências diferentes: ela escolhe um número entre 10.000, então duas podem ser iguais, e o teste falharia mais ou menos uma vez a cada 10.000 execuções. Se a loja precisa de referências únicas, falta essa regra no código, e a equipe precisa saber disso. Um teste que quase sempre passa não a garante.

## Resultado esperado

```text
$ python practice/check.py m09/flaky-suite-rescue --solution
Tests that pass on the correct code: 6
caught  alert-repeats: the same product is sent again on the same day
caught  alert-recorded-before-sending: an alert that failed is recorded as sent
caught  reference-drops-zeros: a small number loses its zeros on the left
caught  m04-reference-swaps-day-and-month: the reference has the day before the month
Planted defects caught: 4 of 4
This does not prove that the suite is complete.
```

São seis testes, um a menos do que antes, e os quatro defeitos continuam sendo encontrados.

## Decisões

**Uma fixture para cada objeto, e nenhuma limpeza entre os testes.** Esvaziar `MESSAGES` no começo de cada teste funcionaria hoje. A próxima pessoa a escrever um teste teria de se lembrar disso. Com fixtures, um teste novo começa limpo sem que ninguém se lembre de nada.

**A mensagem é comparada com o texto exato.** A função `skus_sent` desapareceu junto com o conjunto. `sorted` também acabaria com a instabilidade. Mas a mensagem de `notify` tem uma ordem definida, a dos SKUs, então o teste pode conferir isso também.

**O número pequeno é uma decisão.** Um gerador com a semente 7 também é repetível, mas o primeiro número dele é 5305, que já tem quatro dígitos. A suíte ficaria estável e deixaria de perceber uma referência que perde os zeros. A suíte inicial percebia por sorte, com 0791. `SmallNumber` devolve 42 e diz por que existe.

**A data também é uma decisão.** Em 5 de janeiro, o dia e o mês são diferentes. Em 1º de janeiro, uma referência com os dois trocados pareceria certa. Com a data real, a proteção da suíte sumiria em doze dias de cada ano.

**O teste da semente ficou, com um gerador próprio.** `random.seed(7)` altera o gerador que todo o processo compartilha, e foi assim que um teste decidiu o resultado de outro. `random.Random(7)` pertence a um só teste.

**Recusado: limites maiores, novas tentativas e uma ordem fixa.** Eles mudam a cor e mantêm a causa. Uma ordem fixa também esconderia a próxima dependência.

## Extensões

1. Por exemplo: "O plugin faria o vermelho sumir e deixaria as causas. Quatro das nossas cinco causas dependem de outro teste ou da data, então a mesma falha voltaria em outro momento. Pior: um defeito real que só aparece às vezes também ficaria verde. Sugiro que um teste instável receba um responsável e uma data, e fique separado dos outros até lá. Corrigimos estas cinco causas em uma tarde."
2. Na mesma ordem, nenhuma. O estado compartilhado dá o mesmo resultado em toda execução e esconde a ordem do conjunto, a semente do primeiro teste fixa o acaso, e dez execuções em poucos minutos não chegam à meia-noite. É preciso outra ordem, cada teste sozinho, outros valores de `PYTHONHASHSEED` e, para o relógio, a leitura do código.
3. Uma lista possível: O teste passa sozinho? Ele altera algo no topo do arquivo, ou no processo, que fica para o próximo? De onde vêm a data e os números aleatórios? Ele compara um texto montado a partir de um conjunto? Se a regra quebrar, este valor vai mostrar?

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
