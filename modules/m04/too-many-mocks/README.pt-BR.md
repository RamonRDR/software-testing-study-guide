# Quando há mocks demais

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconhecer testes presos à implementação e reescrevê-los em torno do comportamento

## Pré-requisitos

[Controlar tempo e aleatoriedade](../controlling-time/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um teste cheio de mocks pode repetir o código linha por linha: chame isto, depois aquilo, com estes argumentos. Um teste assim está preso à implementação e erra nos dois sentidos:

- Ele falha quando alguém reorganiza o código e o resultado continua igual.
- Ele passa quando uma parte real tem um defeito, porque o mock responde no lugar dela.

Pergunte o que alguém que usa a função perceberia. O teste deve dar uma entrada e conferir esse resultado visível. Use os objetos reais quando são rápidos e não têm efeito externo, como `Stock` e as regras. Guarde os dublês para a fronteira do programa: e-mail, rede, relógio.

Se um teste ainda precisa de muitos dublês, talvez a função tenha tarefas demais. Pense em separar a decisão da comunicação antes de escrever mais um mock.

## Exemplos

Duas versões de uma função devolvem os nomes dos produtos que precisam de reposição. As duas estão corretas. Cada teste é executado com ambas:

```python
# from practice/m04/too-many-mocks/example/test_versions.py
CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def first_version(stock):
    """Return the names of the products that need restock."""
    return [stock.get(sku).name for sku in stock.to_restock()]


def second_version(stock):
    """The same result, reading the products only once."""
    return [p.name for p in stock.products() if needs_restock(p)]


@pytest.mark.parametrize("low_names", [first_version, second_version])
def test_with_a_mock(low_names):
    stock = Mock()
    stock.to_restock.return_value = ["MOU-001"]
    stock.get.return_value = MOUSE
    assert low_names(stock) == ["Mouse"]
    stock.to_restock.assert_called_once_with()
    stock.get.assert_called_once_with("MOU-001")


@pytest.mark.parametrize("low_names", [first_version, second_version])
def test_with_a_real_stock(low_names):
    assert low_names(Stock([CABLE, MOUSE])) == ["Mouse"]
```

```bash
python -m pytest -q --tb=short practice/m04/too-many-mocks/example
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m04/too-many-mocks/example
.F..                                                                     [100%]
=================================== FAILURES ===================================
_______________________ test_with_a_mock[second_version] _______________________
practice/m04/too-many-mocks/example/test_versions.py:28: in test_with_a_mock
    assert low_names(stock) == ["Mouse"]
           ^^^^^^^^^^^^^^^^
practice/m04/too-many-mocks/example/test_versions.py:20: in second_version
    return [p.name for p in stock.products() if needs_restock(p)]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: 'Mock' object is not iterable
=========================== short test summary info ============================
FAILED practice/m04/too-many-mocks/example/test_versions.py::test_with_a_mock[second_version]
1 failed, 3 passed in 0.03s
```

Com o mock, a segunda versão falha porque chama `products()` em vez de `to_restock()`. Quem usa a função não veria diferença nenhuma. Com um `Stock` real, as duas versões passam, e o teste ainda tem um produto que deve ficar de fora.

## Erros comuns

Substituir por regra todas as classes, menos a testada: substitua só o que é lento, incerto ou externo. Consertar um teste assim com mais um `return_value`: ele vai quebrar de novo na próxima mudança. Ir para o outro extremo e proibir mocks: para uma mensagem que não deve ser enviada, conferir a chamada é exatamente o certo.

## Segurança

Ao trocar um dublê pelo objeto real, confira primeiro se ele não alcança o lado de fora. `Stock` vive na memória. `send_mail` não, então o lugar dela continua com um dublê.

## Atividade guiada

Este teste imita tudo o que está em volta de `notify` e confere quatro chamadas:

```python
# from practice/m04/too-many-mocks/start/test_alerts.py
def test_notify():
    stock = Mock()
    stock.to_restock.return_value = ["MOU-001"]
    history = Mock()
    history.was_sent.return_value = False
    send = Mock()
    notify(stock, send, history, DAY)
    stock.to_restock.assert_called_once_with()
    history.was_sent.assert_called_once_with("MOU-001", DAY)
    send.assert_called_once()
    history.record.assert_called_once_with("MOU-001", DAY)
```

Execute o verificador. Por que o teste não consegue ver a regra do ponto de reposição?

```bash
python practice/check.py m04/too-many-mocks
```

Reescreva-o em torno do que o comprador percebe: um produto exatamente no ponto de reposição aparece em uma mensagem, e só uma vez por dia. Use um `Stock` real com dois produtos, um fake para o histórico e uma lista para as mensagens. Termine quando o verificador encontrar os dois defeitos.

Quais dublês você manteve, e por quê? Compare com a [resposta](../answers/README.pt-BR.md#quando-há-mocks-demais).

## Resumo

Confira o que os outros percebem, não os passos do código. Use objetos reais dentro do programa e dublês na fronteira. O próximo módulo testa de verdade as partes que mexem com arquivos, bancos de dados e comandos.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Controlar tempo e aleatoriedade](../controlling-time/README.pt-BR.md)
