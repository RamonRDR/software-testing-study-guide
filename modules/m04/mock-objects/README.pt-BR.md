# Objetos mock e verificação de chamadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Configurar um mock e verificar só as chamadas que fazem parte do contrato

## Pré-requisitos

[Substituir valores com monkeypatch](../monkeypatch/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

`Mock`, do módulo `unittest.mock` da biblioteca padrão, cria um objeto que aceita qualquer chamada e se lembra dela. Você não precisa escrever uma classe para cada dublê. Você configura duas coisas:

- `history.was_sent.return_value = False` escolhe o que a chamada devolve.
- `Mock(side_effect=error)` faz a chamada gerar esse erro.

Depois o teste pergunta ao mock sobre as chamadas. `assert_called_once_with(...)` exige exatamente uma chamada com esses argumentos, e `assert_not_called()` exige nenhuma.

O que você não configurou também responde: a chamada devolve outro `Mock`, e em um `if` ele conta como verdadeiro. Por isso, um mock não configurado pode levar o código pelo caminho errado sem nenhum aviso.

```pycon
>>> from unittest.mock import Mock
>>> history = Mock()
>>> bool(history.was_sent("MOU-001"))
True
>>> history.was_sent.return_value = False
>>> history.was_sent("MOU-001")
False
```

Confira só as chamadas que fazem parte do contrato, isto é, aquilo com que os outros contam. Para `notify`, são a mensagem enviada e o alerta registrado. Quantas vezes ela consultou o histórico é um detalhe.

## Exemplos

Aqui os dois dublês são mocks, e `make_stock` devolve o estoque com 3 mouses que você já conhece:

```python
# from practice/m04/mock-objects/example/test_calls.py
def test_the_message_is_sent_and_recorded():
    send = Mock()
    history = Mock()
    history.was_sent.return_value = False
    notify(make_stock(), send, history, DAY)
    send.assert_called_once_with("Products to restock: 1", "MOU-001")
    history.record.assert_called_once_with("MOU-001", DAY)


def test_nothing_is_sent_twice_on_one_day():
    send = Mock()
    history = Mock()
    history.was_sent.return_value = True
    notify(make_stock(), send, history, DAY)
    send.assert_not_called()
```

```bash
python -m pytest -q practice/m04/mock-objects/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m04/mock-objects/example
..                                                                       [100%]
2 passed in 0.01s
```

O primeiro teste diz exatamente qual mensagem deve ser enviada e o que deve ser registrado. Ele não fala de `was_sent`, que é só o meio de chegar lá. O segundo teste muda uma resposta do histórico e exige que nada seja enviado.

## Erros comuns

Escrever `assert send.assert_called_once` sem parênteses: isso é o próprio método, que é sempre verdadeiro, então o teste nunca falha. Conferir só `send.called`: isso diz que houve uma chamada, não que ela foi a certa. Conferir todas as chamadas: o teste passa a falhar quando alguém reorganiza o código sem mudar o resultado. Usar um mock onde basta um valor real: um `Product` é mais fácil de ler do que a imitação dele.

## Segurança

Um mock esconde as consequências de uma chamada. Se o código apaga um arquivo por meio de um mock, o teste passa e o arquivo continua lá. Isso é seguro, mas não prova que a exclusão real funciona.

## Atividade guiada

Os dois testes de `practice/m04/mock-objects/start` passam, e nenhum encontra o seu defeito:

```python
# from practice/m04/mock-objects/start/test_message.py
def make_stock():
    return Stock([
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_the_low_products_are_sent():
    send = Mock()
    history = Mock()
    history.was_sent.return_value = False
    notify(make_stock(), send, history, DAY)
    assert send.called


def test_a_failed_message_is_not_recorded():
    send = Mock()
    history = Mock()
    notify(make_stock(), send, history, DAY)
    history.record.assert_not_called()
```

```bash
python practice/check.py m04/mock-objects
```

1. O primeiro teste aceita qualquer mensagem. Exija a mensagem exata. Os dois SKUs são separados por uma quebra de linha, escrita como `\n` dentro do texto.
2. O segundo teste promete uma mensagem que falhou, mas o `send` dele nunca falha. E o que `history.was_sent` responde aqui? Configure os dois mocks e exija também que tenha havido uma tentativa de envio.

Execute o verificador de novo e compare com a [resposta](../answers/README.pt-BR.md#objetos-mock-e-verificação-de-chamadas).

## Resumo

Configure o que o mock responde e depois confira as chamadas com que os outros contam. Uma resposta que você não escolheu conta como verdadeira e pode fazer um teste passar pelo motivo errado.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Substituir valores com monkeypatch](../monkeypatch/README.pt-BR.md) · [Próxima: Onde aplicar o patch e autospec](../where-to-patch/README.pt-BR.md)
