# Manter e remover testes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decidir quando atualizar, unir ou excluir um teste e explicar a decisão

## Pré-requisitos

[A suíte no CI](../suite-in-ci/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Testes são código, e cada um custa alguma coisa: tempo para executar, tempo para ler e trabalho sempre que o programa muda. Uma suíte precisa de cuidado, e às vezes o melhor cuidado é remover um teste.

Quando um teste incomodar, primeiro descubra por que ele existe. Depois escolha:

- **Atualizar**, quando a regra mudou de propósito. O teste tem razão em falhar, porque registra a regra antiga. Confirme a regra nova, mude a expectativa e fique com o teste.
- **Unir**, quando outro teste confere a mesma regra com o mesmo tipo de entrada. Fique com o mais claro, ou junte os casos se cada um acrescenta algo.
- **Excluir**, quando a regra não existe mais, ou quando o teste não encontra nenhum defeito que outro já não encontre.
- **Nenhuma das três**, quando você não sabe por que ele falha. Uma falha sem explicação é informação. Investigue primeiro.

Antes e depois de unir ou excluir, plante defeitos. Se os mesmos forem encontrados, você tem evidência de que nenhuma proteção se perdeu. Ela só vale para os defeitos que você plantou, então leia a regra também.

Escreva o motivo na mensagem do commit. "Remove tests" não diz nada. "Remove the test of six units: the one of five checks the same rule" pode ser revisado.

## Exemplos

Três testes de `receive`, escritos em dias diferentes:

```python
# practice/m08/test-maintenance/example/test_before.py
from stockroom.rules import Product, receive


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_receive():
    assert receive(cable(10), 5).quantity == 15


def test_receive_other_amount():
    assert receive(cable(10), 6).quantity == 16


def test_receive_returns_a_product():
    assert isinstance(receive(cable(10), 5), Product)
```

| Teste | Qual defeito só ele encontra? | Decisão |
|---|---|---|
| `test_receive` | Nenhum que o segundo não encontre | Ficar com um dos dois, com um nome melhor |
| `test_receive_other_amount` | Nenhum. 5 e 6 unidades são o mesmo tipo de entrada | Unir com o primeiro |
| `test_receive_returns_a_product` | Nenhum. Sem um produto, `.quantity` no primeiro teste falharia | Excluir |

Resta um teste, com o nome da regra:

```python
# from practice/m08/test-maintenance/example/test_after.py
def test_received_units_are_added():
    assert receive(cable(10), 5).quantity == 15
```

## Resultados esperados

```text
$ python -m pytest -q practice/m08/test-maintenance/example/test_before.py
...                                                                      [100%]
3 passed in 0.01s
```

```text
$ python -m pytest -q practice/m08/test-maintenance/example/test_after.py
.                                                                        [100%]
1 passed in 0.01s
```

O número de testes caiu de 3 para 1. A proteção não caiu. Com o defeito plantado `receive-ignores-amount`, em que `receive` sempre soma uma unidade, os dois primeiros testes do arquivo antigo falham juntos, o terceiro passa, e o teste do arquivo novo também falha.

Dois testes parecidos nem sempre são repetidos. Para `needs_restock`, 3 e 4 unidades com ponto de reposição 4 são casos diferentes, porque só um deles está no limite.

## Erros comuns

Excluir um teste porque ele falha. Trocar o valor esperado pelo obtido sem perguntar se a regra mudou mesmo: isso transforma um defeito em regra. Guardar tudo "por garantia", até ninguém mais ler a suíte. Excluir muitos testes em um só commit, junto com uma mudança no programa.

## Segurança

Remova testes em um commit só deles. Se surgir uma dúvida mais tarde, o histórico mostra o que o teste conferia e por que saiu, e um comando o traz de volta.

## Atividade guiada

No passado, o Stockroom guardava as últimas unidades na prateleira: um pedido do estoque inteiro era recusado. A regra mudou de propósito, e hoje `decide_order` diz:

```python
# from stockroom/orders.py
def decide_order(product, amount, *, paid, backorder_allowed):
    """Return "ship", "hold", "backorder" or "reject".

    With enough stock, a paid order ships and an unpaid one is held.
    Without enough stock, the order waits as a backorder when that is allowed
    and is rejected when it is not. Payment does not matter in that case.
    """
    _require_whole_number("amount", amount, minimum=1)
    if amount <= product.quantity:
        return "ship" if paid else "hold"
    return "backorder" if backorder_allowed else "reject"
```

Ninguém cuidou da suíte:

```python
# practice/m08/test-maintenance/start/test_decisions.py
from stockroom.orders import decide_order
from stockroom.rules import Product


def decide(amount, paid=True, backorder_allowed=False):
    """Decide an order for a cable with 10 units in stock."""
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    return decide_order(cable, amount, paid=paid, backorder_allowed=backorder_allowed)


def test_paid_order():
    assert decide(3) == "ship"


def test_paid_order_with_four_units():
    assert decide(4) == "ship"


def test_the_last_unit_stays_on_the_shelf():
    assert decide(10) == "reject"


def test_the_decision_is_text():
    assert isinstance(decide(3), str)


def test_an_unpaid_order_is_held():
    assert decide(3, paid=False) == "hold"


def test_an_order_above_the_stock_can_wait():
    assert decide(11, backorder_allowed=True) == "backorder"


def test_an_order_above_the_stock_is_rejected():
    assert decide(11) == "reject"
```

```bash
python practice/check.py m08/test-maintenance
```

1. O verificador para, porque um teste falha no código correto. Atualizar, unir ou excluir? O que se perderia com cada escolha?
2. Decida o que fazer com os outros testes: manter, atualizar, unir ou excluir. Escreva uma frase com o motivo para cada um que você mudar.
3. Execute o verificador até todos os defeitos serem encontrados. Depois apague o teste que você corrigiu no passo 1 e execute-o de novo. O que o verificador diz? Coloque o teste de volta.

Compare com a [resposta](../answers/README.pt-BR.md#manter-e-remover-testes).

## Resumo

Atualize quando a regra mudou, una quando dois testes dizem o mesmo, exclua quando nenhum defeito escaparia. Mostre a evidência e escreva o motivo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: A suíte no CI](../suite-in-ci/README.pt-BR.md)
