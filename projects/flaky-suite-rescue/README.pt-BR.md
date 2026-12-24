# Flaky Suite Rescue

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Tornar uma suíte instável repetível em qualquer ordem e explicar cada causa

## Nível

Senior. Reserve de duas a três horas.

## Pré-requisitos

[Testes instáveis](../../modules/m07/flaky-tests/README.pt-BR.md) e [Testes que dependem da ordem](../../modules/m07/order-dependence/README.pt-BR.md). Você também usa [Isolamento e ordem dos testes](../../modules/m03/isolation-and-order/README.pt-BR.md), [Controlar tempo e aleatoriedade](../../modules/m04/controlling-time/README.pt-BR.md) e [Avaliar a suíte com defeitos plantados](../../modules/m07/planted-defects/README.pt-BR.md). Tenha o ambiente ativo e o terminal na pasta `stockroom`.

## Cenário

Em uma equipe fictícia, a suíte dos alertas e das referências está sempre verde quando alguém a executa no próprio computador. As execuções automáticas mudam a ordem dos testes todos os dias. Ali ela falha com frequência, e nem sempre nos mesmos testes, então as pessoas a iniciam de novo até passar. Na semana passada, um defeito real esperou dois dias, porque todos pensaram que o vermelho era o de sempre.

Você precisa devolver à equipe uma suíte em que se possa confiar. A equipe também pede uma explicação por escrito, porque quer parar de escrever testes assim. "É instável" não é uma explicação: para cada causa, as pessoas precisam saber o que mudou entre as execuções e como você confirmou isso.

Estes são os dois arquivos:

```python
# practice/m09/flaky-suite-rescue/start/test_alerts.py
import sqlite3
from datetime import date

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock

STOCK = Stock([
    Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
])
HISTORY = SqliteHistory(sqlite3.connect(":memory:"))
MESSAGES = []


def send(subject, text):
    MESSAGES.append(text)


def broken_send(subject, text):
    raise ConnectionRefusedError("server is down")


def skus_sent():
    """Return each SKU of the messages once, for the comparison."""
    return ", ".join({sku for text in MESSAGES for sku in text.splitlines()})


def test_a_delivery_takes_the_mouse_off_the_list():
    STOCK.receive("MOU-001", 5)
    assert STOCK.to_restock() == ["KEY-001"]


def test_a_failed_alert_is_not_in_the_history():
    notify(STOCK, broken_send, HISTORY, date.today())
    assert not HISTORY.was_sent("KEY-001", date.today())


def test_the_message_has_the_low_products():
    notify(STOCK, send, HISTORY, date.today())
    assert skus_sent() == "KEY-001"


def test_the_second_alert_of_the_day_sends_nothing():
    assert notify(STOCK, send, HISTORY, date.today()) == []
```

```python
# practice/m09/flaky-suite-rescue/start/test_references.py
import random
from datetime import date

from stockroom.references import new_reference


def test_the_same_seed_gives_the_same_reference():
    random.seed(7)
    first = new_reference()
    random.seed(7)
    assert new_reference() == first


def test_two_references_are_different():
    assert new_reference() != new_reference()


def test_a_reference_has_the_date_and_a_number():
    assert new_reference() == f"ORD-{date.today():%Y%m%d}-0791"
```

## Requisitos

1. Encontre todas as causas de instabilidade nos dois arquivos. Algumas podem não falhar em nenhuma das suas execuções, e corrigir uma pode revelar outra.
2. Para cada causa, escreva quatro coisas nas suas notas: a causa, a evidência, como você a fez aparecer sempre e a correção.
3. Corrija as causas nos testes. Os módulos do Stockroom estão certos, então não os altere.
4. Nenhum teste lê a data real nem depende de uma escolha aleatória desconhecida.
5. Todo teste passa sozinho, na ordem dos arquivos e na ordem inversa, com qualquer ordem dos conjuntos.
6. O resgate não perde proteção. A suíte continua percebendo um alerta repetido no mesmo dia, um alerta que falhou e foi registrado como enviado, uma referência com menos de quatro dígitos e uma referência com o dia e o mês trocados.
7. Se você retirar um teste, escreva o motivo. Tentar de novo, pular e fixar a ordem dos testes não são correções.

## Como começar

Os arquivos estão em `practice/m09/flaky-suite-rescue/start`. Primeiro veja o problema: a suíte passa.

```bash
python -m pytest -q practice/m09/flaky-suite-rescue/start
```

Agora execute só o último teste dos alertas:

```text
$ python -m pytest -q --tb=short practice/m09/flaky-suite-rescue/start/test_alerts.py::test_the_second_alert_of_the_day_sends_nothing
F                                                                        [100%]
=================================== FAILURES ===================================
________________ test_the_second_alert_of_the_day_sends_nothing ________________
practice/m09/flaky-suite-rescue/start/test_alerts.py:48: in test_the_second_alert_of_the_day_sends_nothing
    assert notify(STOCK, send, HISTORY, date.today()) == []
E   AssertionError: assert ['KEY-001', 'MOU-001'] == []
E     
E     Left contains 2 more items, first extra item: 'KEY-001'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED practice/m09/flaky-suite-rescue/start/test_alerts.py::test_the_second_alert_of_the_day_sends_nothing
1 failed in 0.02s
```

Ele falha sempre, então isto já é uma reprodução confiável. Qual teste o ajudava quando o arquivo inteiro era executado?

Faça o mesmo com cada um dos sete testes e anote o resultado. Um teste que passa sozinho não é inocente: ele pode deixar algo para os outros ou falhar só em alguns dias. Depois leia o código de cada teste e pergunte de onde vem cada valor. Se vem do relógio, do acaso, de um conjunto ou de outro teste, é um suspeito.

Corrija uma causa por vez e execute tudo de novo antes da próxima. Se um teste começar a falhar depois de uma correção, leia a mensagem antes de desfazê-la.

## Confira seu trabalho

```bash
python practice/check.py m09/flaky-suite-rescue
```

O verificador executa a suíte na ordem dos arquivos e depois do último teste ao primeiro. Com os arquivos como estão, ele para ali e diz `some tests fail or are skipped in reverse order`. Quando isso está corrigido, ele planta quatro defeitos e depois executa a suíte com três valores de `PYTHONHASHSEED`, a variável que decide a ordem dos textos em um conjunto. Se o último passo falhar, a mensagem é `the suite passes in some runs and fails in others`.

O verificador não consegue ver tudo. Um teste que lê o relógio passa hoje e vai falhar à meia-noite, ou em um certo dia do ano. Procure `today` e `random` nos seus arquivos e explique cada um que restou. Depois compare com a [solução](solution/README.pt-BR.md).

## Rubrica

| Critério | Ainda não | Bom | Muito bom |
|---|---|---|---|
| Diagnóstico | "É instável", sem uma causa | Cada causa tem evidência de uma execução | Cada causa foi levada a falhar sempre antes da correção |
| Estado compartilhado | Cada teste limpa o que o anterior deixou | Cada teste recebe seus próprios dados de fixtures | Você sabe dizer, para cada objeto compartilhado, qual teste o alterava e qual dependia dele |
| Relógio e acaso | O valor só é lido mais cedo, ou a semente só mudou de lugar | A data e a escolha aleatória vêm do teste | Os valores escolhidos podem revelar um defeito, e você sabe dizer qual |
| Proteção | Um teste ficou mais fraco para ser estável | Os defeitos plantados continuam sendo encontrados | Cada verificação retirada ou alterada tem um motivo escrito |
| Explicação | Lista mudanças no código | Liga causa, evidência e correção | Com ela, um colega encontraria a mesma causa em outra suíte |

## Extensões

1. Alguém sugere um plugin que repete até três vezes cada teste que falha. Escreva a resposta que você daria à equipe, em no máximo cinco frases.
2. Quais das causas você encontraria com dez execuções na mesma ordem? Quais não encontraria, e o que faria no caso delas?
3. Escreva uma lista curta, com quatro ou cinco perguntas, para a revisão de testes novos nessa equipe.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
