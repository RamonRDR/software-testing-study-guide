# Tabelas de decisão

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Cobrir as combinações de condições que mudam um resultado

## Pré-requisitos

[Testes parametrizados](../parametrization/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Alguns resultados dependem de várias condições juntas. Testar cada condição sozinha não basta, porque o defeito pode estar em uma combinação.

Uma tabela de decisão lista as combinações. As primeiras colunas são as condições, a última é o resultado, e cada linha é um caso. Com três condições de sim ou não, há 2 × 2 × 2 = 8 linhas.

Muitas vezes, uma condição não importa em algumas linhas. Um hífen marca isso, e linhas com o mesmo resultado podem ser unidas. A tabela fica mais curta e mais fácil de discutir com quem decide a regra. Mas o hífen também é uma promessa: "esta condição não muda nada aqui". Se quebrar essa promessa custaria caro, teste a linha com os dois valores.

## Exemplos

A regra completa de `decide_order`. Um "backorder" é um pedido que espera a chegada de mais estoque:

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

Em forma de tabela, com as decisões enviar, segurar, esperar e rejeitar:

| Estoque suficiente | Pago | Pode esperar | Decisão |
|---|---|---|---|
| sim | sim | - | `"ship"` |
| sim | não | - | `"hold"` |
| não | - | sim | `"backorder"` |
| não | - | não | `"reject"` |

Oito combinações viraram quatro linhas. No teste, cada hífen precisa de um valor, e aqui ele é sempre `True`:

```python
# practice/m02/decision-tables/example/test_four_rules.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "decision"), [
    pytest.param(10, True, True, "ship", id="enough, paid"),
    pytest.param(10, False, True, "hold", id="enough, unpaid"),
    pytest.param(11, True, True, "backorder", id="short, backorder allowed"),
    pytest.param(11, True, False, "reject", id="short, no backorder"),
])
def test_decision(amount, paid, backorder_allowed, decision):
    assert decide_order(CABLE, amount, paid=paid,
                        backorder_allowed=backorder_allowed) == decision
```

As quantidades 10 e 11 são os dois vizinhos do limite do estoque, então cada linha também testa o limite.

## Resultados esperados

```text
$ python -m pytest -q practice/m02/decision-tables/example
....                                                                     [100%]
4 passed in 0.02s
```

Cada decisão aparece uma vez. Agora leia de novo a terceira linha. Ela diz que o pagamento não importa quando falta estoque, mas o teste só experimentou um pedido pago. Se alguém escrevesse que o pedido também precisa estar pago para esperar, estes quatro testes continuariam passando.

## Erros comuns

Mudar uma condição de cada vez a partir de um único pedido: os resultados que exigem duas mudanças nunca aparecem. Unir linhas porque o código faz assim: una porque a regra diz. Deixar de fora uma combinação que "não pode acontecer" sem anotar o motivo. Fazer uma tabela com dez condições: com tantas linhas, divida a regra antes.

## Segurança

A cada condição a mais, o número de linhas dobra. Se não der para testar todas, anote quais ficaram de fora, para que ninguém leia a tabela como completa.

## Atividade guiada

Esta suíte parte de um pedido e muda uma condição de cada vez:

```python
# practice/m02/decision-tables/start/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "decision"), [
    # Start from one order and change one condition at a time.
    pytest.param(10, True, True, "ship", id="starting order"),
    pytest.param(10, False, True, "hold", id="not paid"),
    pytest.param(10, True, False, "ship", id="no backorder"),
    pytest.param(11, True, True, "backorder", id="not enough stock"),
])
def test_decision(amount, paid, backorder_allowed, decision):
    assert decide_order(CABLE, amount, paid=paid,
                        backorder_allowed=backorder_allowed) == decision
```

Qual decisão ela nunca vê? Em `practice/m02/decision-tables/start/test_orders.py`, troque os casos pelas oito combinações, sem unir linhas. Tire cada decisão esperada da tabela acima, não do código. Depois execute:

```bash
python practice/check.py m02/decision-tables
```

Qual das suas linhas encontra o defeito que exige pagamento para o pedido esperar? Compare com a [resposta](../answers/README.pt-BR.md#tabelas-de-decisão).

## Resumo

Quando as condições agem juntas, escreva a tabela antes dos testes. Una linhas só onde a regra diz que uma condição não importa, e teste essa afirmação onde um erro custaria caro.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Testes parametrizados](../parametrization/README.pt-BR.md) · [Próxima: Entradas inválidas e casos negativos](../negative-cases/README.pt-BR.md)
