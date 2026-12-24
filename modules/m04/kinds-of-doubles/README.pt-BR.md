# Tipos de dublês

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Distinguir stub, fake, spy e mock pela finalidade de cada um

## Pré-requisitos

[Isolamento e ordem dos testes](../../../modules/m03/isolation-and-order/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Alguns códigos usam algo que um teste não deveria acionar de verdade, como um servidor de e-mail. Um dublê é uma função ou um objeto que fica no lugar dele durante o teste.

No Stockroom, `notify` avisa o comprador sobre os produtos que precisam de reposição, uma vez por dia para cada um. Ela recebe duas coisas que ficam do lado de fora: `send`, uma função que entrega a mensagem, e `history`, um objeto que lembra quais alertas foram enviados.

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
```

Os dublês têm nomes que dizem para que cada um serve:

- Um **stub** dá uma resposta fixa, para levar o código pelo caminho que você quer.
- Um **spy** anota como foi chamado, e o teste olha as anotações depois.
- Um **fake** funciona de verdade, mas de um jeito mais simples, por exemplo na memória em vez de em um banco de dados.
- Um **mock** também registra as chamadas, e o teste pergunta ao próprio mock se a chamada esperada aconteceu.

## Exemplos

Cada teste precisa de uma coisa diferente dos seus dublês. `make_stock` devolve um estoque com um produto abaixo do ponto de reposição:

```python
# from practice/m04/kinds-of-doubles/example/test_kinds.py
def make_stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


class NothingSent:
    def was_sent(self, sku, day):
        return False

    def record(self, sku, day):
        pass


class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return sku in self.sent

    def record(self, sku, day):
        self.sent.add(sku)


def ignore(subject, text):
    pass


def test_stub_a_product_without_alert_is_included():
    assert notify(make_stock(), ignore, NothingSent(), DAY) == ["MOU-001"]


def test_spy_the_message_lists_the_product():
    messages = []

    def send(subject, text):
        messages.append((subject, text))

    notify(make_stock(), send, NothingSent(), DAY)
    assert messages == [("Products to restock: 1", "MOU-001")]


def test_fake_the_second_alert_of_the_day_is_empty():
    history = FakeHistory()
    notify(make_stock(), ignore, history, DAY)
    assert notify(make_stock(), ignore, history, DAY) == []


def test_mock_the_message_is_sent_once():
    send = Mock()
    notify(make_stock(), send, NothingSent(), DAY)
    send.assert_called_once_with("Products to restock: 1", "MOU-001")
```

`Mock` vem da biblioteca padrão, e uma aula mais adiante o explica. Por enquanto, leia só a última linha do teste dele.

```bash
python -m pytest -q practice/m04/kinds-of-doubles/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m04/kinds-of-doubles/example
....                                                                     [100%]
4 passed in 0.02s
```

`NothingSent` é um stub: sempre responde que não houve alerta. A função `send` do segundo teste é um spy: ela preenche a lista `messages`. `FakeHistory` é um fake, porque a segunda chamada de `notify` vê o que a primeira registrou. A função `ignore` não participa do resultado. Ela só está ali porque `notify` a exige.

## Erros comuns

Escolher o dublê pelo nome, e não pela pergunta do teste: primeiro decida o que você quer saber. Chamar todo dublê de mock: quem ouve não sabe se ele responde, lembra ou confere. Substituir um código que é rápido e não tem efeito externo: use o `Stock` real e as regras reais.

## Segurança

Um dublê existe para que o teste não chegue à coisa real. Neste módulo nenhum teste envia mensagens, e todos os endereços terminam em `example.com`, um domínio reservado para exemplos.

## Atividade guiada

Diga que tipo de dublê serve para cada teste, ou se nenhum é necessário:

1. O custo de um pedido usa o preço que vem de um serviço. O teste quer que o preço seja 12.
2. O teste precisa mostrar qual endereço recebeu a mensagem.
3. Um pedido é salvo, e depois o mesmo teste o lê de volta.
4. `decide_order` deve recusar um pedido que não foi pago.

Depois abra `practice/m04/kinds-of-doubles/example/test_kinds.py`. No teste do fake, troque `FakeHistory()` por `NothingSent()`. Antes de executar, escreva o que vai falhar:

```bash
python -m pytest -q --tb=short practice/m04/kinds-of-doubles/example
```

No fim, desfaça a mudança. Compare com a [resposta](../answers/README.pt-BR.md#tipos-de-dublês).

## Resumo

Um dublê fica no lugar de algo externo. O stub responde, o spy anota, o fake funciona de um jeito mais simples, e o mock confere as chamadas. Comece pelo que o teste quer saber.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Dependências como parâmetros](../dependencies-as-parameters/README.pt-BR.md)
