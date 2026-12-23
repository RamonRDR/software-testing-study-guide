# Entradas inválidas e casos negativos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Verificar que uma entrada inválida é recusada com o erro documentado

## Pré-requisitos

[Tabelas de decisão](../decision-tables/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um caso negativo entrega ao código algo que ele precisa recusar. O resultado esperado não é "quebra": é o erro documentado, com o tipo e a mensagem.

Três hábitos tornam os casos negativos úteis:

- **Uma coisa inválida de cada vez.** O código para no primeiro problema que encontra. Se a entrada tem dois, a segunda verificação nunca é alcançada, e pode sumir sem que nenhum teste falhe.
- **O erro vem da regra.** No Stockroom, um valor do tipo errado gera `TypeError`, e um valor que quebra a regra gera `ValueError`. Se a documentação não diz, decida e escreva antes do teste.
- **Um vizinho válido.** Uma função que recusa tudo passa em todos os testes negativos. Mantenha pelo menos um caso que precisa ser aceito.

## Exemplos

Quantidades que `receive` precisa recusar, todas com o mesmo produto. O erro e a mensagem também são parâmetros do caso:

```python
# practice/m02/negative-cases/example/test_receive_refuses.py
import pytest

from stockroom.rules import Product, receive

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "error", "message"), [
    pytest.param(0, ValueError, "amount must be at least 1", id="zero"),
    pytest.param(-5, ValueError, "amount must be at least 1", id="negative"),
    pytest.param("5", TypeError, "amount must be a whole number", id="text"),
    pytest.param(None, TypeError, "amount must be a whole number", id="missing"),
    pytest.param(True, TypeError, "amount must be a whole number", id="yes or no"),
])
def test_invalid_amount_is_refused(amount, error, message):
    with pytest.raises(error, match=message):
        receive(CABLE, amount)


def test_the_same_product_accepts_a_valid_amount():
    assert receive(CABLE, 5).quantity == 15
```

Cada caso tem um só problema, e cada grupo de entradas inválidas está ali. `True` tem um caso próprio porque o Python o trata como o número 1. Sem a verificação, o estoque receberia uma unidade.

## Resultados esperados

```text
$ python -m pytest -q practice/m02/negative-cases/example
......                                                                   [100%]
6 passed in 0.02s
```

Cinco recusas e uma aceitação. Sem a mensagem, o teste aceitaria qualquer `ValueError`, mesmo o de outra verificação.

## Erros comuns

Vários valores inválidos em uma chamada: o teste prova só a primeira verificação. Esperar `Exception`: um erro de digitação no teste também gera uma exceção, e o teste passaria. Executar o código para descobrir qual erro esperar: isso confirma o que o código faz, não o que deveria fazer. Testar só entradas do tipo errado e esquecer as que têm o tipo certo e um valor impossível.

## Segurança

Mensagens de erro podem parar em logs e telas. Uma mensagem deve ajudar a corrigir a entrada sem repetir senhas ou dados pessoais, e os seus exemplos inválidos também precisam ser inventados.

## Atividade guiada

Este teste dá a `Product` quatro valores inválidos de uma vez, e passa:

```python
# practice/m02/negative-cases/start/test_product.py
import pytest

from stockroom.rules import Product


def test_invalid_product_is_refused():
    with pytest.raises(ValueError):
        Product("cab-001", "   ", quantity=-1, reorder_point=-1)
```

Ele não encontra os quatro defeitos plantados. Por quê? Em `practice/m02/negative-cases/start/test_product.py`, escreva um caso para cada problema: um SKU em minúsculas, um nome só com espaços, uma quantidade de -1 e um ponto de reposição de -1. Em cada caso, os outros três campos precisam ser válidos. As mensagens estão em `stockroom/rules.py`; confira se cada uma diz o mesmo que a regra. Acrescente um teste para um produto válido e execute:

```bash
python practice/check.py m02/negative-cases
```

Compare com a [resposta](../answers/README.pt-BR.md#entradas-inválidas-e-casos-negativos).

## Resumo

Um caso negativo tem um problema, um erro documentado e um vizinho válido. Assim, cada verificação do código tem um teste que percebe quando ela some.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Tabelas de decisão](../decision-tables/README.pt-BR.md) · [Próxima: Estado depois de uma falha](../state-after-failure/README.pt-BR.md)
