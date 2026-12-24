# Restock Alerts with Test Doubles

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Testar o serviço de alertas de reposição com dublês e sem excesso de mocks

## Nível

Mid-level. Reserve de 2 a 4 horas.

## Pré-requisitos

As aulas do M04, principalmente [Fakes escritos à mão](../../modules/m04/hand-written-fakes/README.pt-BR.md), [Onde aplicar o patch e autospec](../../modules/m04/where-to-patch/README.pt-BR.md), [Controlar tempo e aleatoriedade](../../modules/m04/controlling-time/README.pt-BR.md) e [Quando há mocks demais](../../modules/m04/too-many-mocks/README.pt-BR.md). O ambiente está ativo e o terminal está na pasta `stockroom`.

## Cenário

Toda manhã, o Stockroom avisa o comprador sobre os produtos que precisam de reposição. No último mês houve três reclamações: um dia o comprador recebeu a mesma mensagem muitas vezes, em outro o servidor de e-mail estava fora do ar e ninguém foi avisado, e uma vez chegou uma mensagem sem nenhum produto.

Em cada caso, o código foi corrigido às pressas, e em cada caso os testes passavam antes e depois. A equipe deixou de confiar neles. Pior: sempre que alguém arruma `stockroom/alerts.py`, os testes falham, embora o comprador receba exatamente o mesmo e-mail.

Você vai trocar essa suíte por uma que fale do comprador. Ela deve falhar quando o comprador perceberia algo, e continuar verde quando só o interior do código muda. Nenhum e-mail de verdade pode sair do computador.

## Requisitos

A suíte prova que:

1. O comprador recebe uma única mensagem, com todos os produtos no ponto de reposição ou abaixo dele e nenhum outro. O assunto diz quantos são, e o texto tem um SKU em cada linha.
2. Quando nenhum produto precisa de reposição, nada é enviado.
3. Cada produto aparece em uma mensagem uma vez por dia. Um produto cujo estoque fica baixo mais tarde no mesmo dia é enviado sozinho, e no dia seguinte todos os que estão com estoque baixo são enviados de novo.
4. `notify` devolve os SKUs que estão na mensagem daquela chamada.
5. Quando o e-mail não pode ser enviado, o programa não para, e a próxima chamada tenta de novo. Isso vale para qualquer `OSError`, como uma conexão recusada ou um tempo esgotado.
6. `daily_alert` escreve para o comprador de `STOCKROOM_BUYER`, ou para `buyer@example.com` quando não há nenhum, e registra o alerta com a data do relógio.

E na sua forma:

7. O estoque é um `Stock` real. O histórico é um fake escrito por você. Um mock aparece só onde o programa encontra o lado de fora.
8. Os testes não dependem da data de hoje nem das variáveis do seu computador.
9. A suíte passa no código original e encontra os nove defeitos plantados. Você muda apenas os arquivos de `practice/m09/restock-alerts-doubles/start`.

## Como começar

O código testado:

```python
# from stockroom/alerts.py
def notify(stock, send, history, today):
    """Send one message with the products that had no alert today.

    send receives the subject and the text. When it raises OSError, the alert is
    not recorded, so the next call tries again. Return the SKUs in the message.
    """
    skus = [sku for sku in stock.to_restock() if not history.was_sent(sku, today)]
    if not skus:
        return []
    try:
        send(f"Products to restock: {len(skus)}", "\n".join(skus))
    except OSError as error:
        logger.error("alert not sent for %s: %s", ", ".join(skus), error)
        return []
    for sku in skus:
        history.record(sku, today)
    logger.info("alert sent for %s", ", ".join(skus))
    return skus


def daily_alert(stock, history):
    """Notify the buyer named in STOCKROOM_BUYER by e-mail."""
    buyer = os.environ.get("STOCKROOM_BUYER", "buyer@example.com")

    def send(subject, text):
        send_mail(buyer, subject, text)

    return notify(stock, send, history, date.today())
```

E a suíte em que a equipe não confia. Nela, `ANY` é igual a qualquer valor, e `assert_called_with` verifica só a última chamada:

```python
# practice/m09/restock-alerts-doubles/start/test_alerts.py
from datetime import date
from unittest.mock import ANY, Mock

from stockroom import alerts

FRIDAY = date(2027, 1, 15)


def make_mocks():
    stock = Mock()
    stock.to_restock.return_value = ["MOU-001"]
    history = Mock()
    history.was_sent.return_value = False
    return stock, Mock(), history


def test_notify_calls_everything():
    stock, send, history = make_mocks()
    alerts.notify(stock, send, history, FRIDAY)
    stock.to_restock.assert_called_with()
    history.was_sent.assert_called_with("MOU-001", FRIDAY)
    send.assert_called_with(ANY, "MOU-001")
    history.record.assert_called_with("MOU-001", FRIDAY)


def test_notify_catches_the_error():
    stock, send, history = make_mocks()
    send.side_effect = TimeoutError
    alerts.notify(stock, send, history, FRIDAY)
    send.assert_called()


def test_daily_alert(monkeypatch):
    stock, send, history = make_mocks()
    notify = Mock()
    monkeypatch.setattr(alerts, "notify", notify)
    alerts.daily_alert(stock, history)
    notify.assert_called_once()
```

1. Execute o verificador, como na próxima seção. Um único defeito é encontrado. Olhe o motivo:

```bash
python practice/check.py m09/restock-alerts-doubles --show m09-alert-counts-every-product
```

2. Algum teste percebeu que o assunto estava errado? Anote o que cada um dos três testes prova de verdade.
3. Liste o que está em volta de `notify` e `daily_alert`: o estoque, o histórico, a função que envia, a variável, a data. Para cada um, decida se o objeto real é rápido e fica dentro do programa. Só então escolha um dublê.
4. Escreva o fake do histórico. Compare-o com `SqliteHistory`, em `stockroom/database.py`: que duas coisas o real distingue?
5. Teste `notify` primeiro. Ela recebe tudo como parâmetro, então não precisa de patch. Uma lista e uma função pequena bastam para guardar as mensagens.
6. Termine com `daily_alert`, e teste ali só o que ela acrescenta: o comprador, a função de e-mail e a data.

## Confira seu trabalho

```bash
python practice/check.py m09/restock-alerts-doubles
```

Se um defeito passar, pense no comprador: em que dia, e com quais produtos, essa pessoa o perceberia? Vários defeitos só aparecem com dois produtos com estoque baixo, ou na segunda chamada.

O verificador não consegue ver se:

- você usa mais mocks do que precisa. Uma suíte cheia deles também pode encontrar os nove defeitos;
- os testes sobreviveriam a uma mudança que mantém o comportamento, que era a outra queixa da equipe. A terceira extensão testa exatamente isso;
- o seu fake concorda com o histórico real.

A rubrica tem uma linha para o primeiro ponto. No fim, compare com a [solução](solution/README.pt-BR.md).

## Rubrica

| Critério | Precisa melhorar | Bom | Excelente |
|---|---|---|---|
| Excesso de mocks | Mocks no lugar do estoque ou do histórico, ou testes que verificam a ordem das chamadas internas | Mocks só para a função de e-mail e o relógio | Para cada dublê, quem escreveu sabe dizer o que daria errado com o objeto real |
| O que é verificado | Chamadas a `was_sent`, `record` ou `to_restock` | As mensagens, o valor devolvido e o que a próxima chamada faz | Os nomes dos testes podem ser lidos para o comprador |
| Fake do histórico | Ignora o dia ou o produto, ou decide sozinho quando enviar | Lembra o produto e o dia | Tem só as linhas que o contrato real exige, e a concordância com o real foi conferida |
| Dados | Um produto com estoque baixo, sempre o mesmo | Dois produtos com estoque baixo e um que não está | Todo defeito de quantidade é visível: contar 1, 2 ou 3 dá resultados diferentes |
| Tempo e ambiente | O resultado muda à meia-noite ou com as variáveis do computador | Datas fixas, e variáveis controladas por `monkeypatch` | A preparação está em um só lugar, e nada continua mudado depois do teste |

## Extensões

1. Depois da aula [Contratos entre camadas](../../modules/m05/contract-between-layers/README.pt-BR.md), execute os mesmos testes com o seu fake e com `SqliteHistory`. O que esses testes protegem?
2. `notify` trata só `OSError`. O que deve acontecer quando `send` tem um erro de programação? Escreva um teste e diga que defeito ele encontraria que o verificador não tem.
3. Em uma cópia do projeto, escreva a primeira linha de `notify` de outro jeito, lendo `stock.products()` e usando `needs_restock`. Execute a suíte original e a sua. O que você conclui?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
