# Valores-limite

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Testar os valores no limite e ao lado de cada limite de uma regra

## Pré-requisitos

[Partições de equivalência](../equivalence-partitions/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um limite é o ponto em que um grupo termina e o próximo começa. É ali que as pessoas escrevem `<` em vez de `<=`, ou esquecem de somar 1. Um defeito assim muda a resposta para um único valor, e um caso do meio do grupo nunca o percebe.

Para cada limite, teste dois vizinhos: o último valor de um lado e o primeiro valor do outro. Com números inteiros, eles ficam a uma unidade de distância.

Uma regra pode ter limites que a frase principal não menciona, como a menor quantidade aceita. Procure expressões como "pelo menos", "no máximo", "mais do que" e "até", e cada comparação no código.

## Exemplos

A regra de `remove`: pelo menos uma unidade, e nunca mais do que o estoque. Com 10 unidades há dois limites, um entre 0 e 1 e outro entre 10 e 11. Agora suponha que alguém escreva `amount >= product.quantity` na verificação que recusa, onde o código correto tem `amount > product.quantity`:

| Quantidade | Código correto | Com o defeito |
|---|---|---|
| 0 | `ValueError` | `ValueError` |
| 1 | Restam 9 unidades | Restam 9 unidades |
| 4 | Restam 6 unidades | Restam 6 unidades |
| 10 | Restam 0 unidades | `InsufficientStock` |
| 11 | `InsufficientStock` | `InsufficientStock` |
| 25 | `InsufficientStock` | `InsufficientStock` |

Só a linha do 10 muda. Os casos da aula anterior, 4 e 25, representam bem os seus grupos e não percebem este defeito. Os quatro vizinhos:

```python
# practice/m02/boundary-values/example/test_remove_boundaries.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_zero_units_are_refused():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        remove(CABLE, 0)


def test_one_unit_is_taken():
    assert remove(CABLE, 1).quantity == 9


def test_the_whole_stock_is_taken():
    assert remove(CABLE, 10).quantity == 0


def test_one_unit_above_the_stock_is_refused():
    with pytest.raises(InsufficientStock, match="CAB-001 has 10 units, cannot remove 11"):
        remove(CABLE, 11)
```

## Resultados esperados

```text
$ python -m pytest -q practice/m02/boundary-values/example
....                                                                     [100%]
4 passed in 0.01s
```

Cada teste vigia um lado de um limite. Se um só falhar, você sabe qual comparação ler e em que direção ela se moveu.

## Erros comuns

Testar só o valor no limite: o vizinho do outro lado encontra o erro oposto. Testar uma unidade antes e uma depois e esquecer o próprio limite. Encontrar o limite de cima e esquecer o de baixo. Copiar o limite do código: se o código tem o número errado, o teste também terá.

## Segurança

Alguns limites têm um custo, como o tamanho de um arquivo ou o espaço em disco. Teste a regra com um limite pequeno em vez de encher o disco.

## Atividade guiada

`decide_order`, em `stockroom/orders.py`, diz o que fazer com um pedido. A função recebe mais duas condições, `paid` (pago) e `backorder_allowed` (pode esperar por estoque), que são o assunto de uma aula mais adiante. Aqui elas ficam fixas na função auxiliar `decide`, e a regra vira: o pedido é enviado (`"ship"`) quando há estoque suficiente e rejeitado (`"reject"`) quando não há. Como nas outras regras, a quantidade é de pelo menos uma unidade.

```python
# practice/m02/boundary-values/start/test_order_amount.py
from stockroom.orders import decide_order
from stockroom.rules import Product

MOUSE = Product("MOU-001", "Mouse", quantity=6, reorder_point=2)


def decide(amount):
    return decide_order(MOUSE, amount, paid=True, backorder_allowed=False)


def test_a_small_order_ships():
    assert decide(3) == "ship"


def test_a_large_order_is_rejected():
    assert decide(20) == "reject"
```

Os dois testes passam e não encontram nenhum dos quatro defeitos plantados. Anote os dois limites, troque os testes de `practice/m02/boundary-values/start/test_order_amount.py` pelos quatro vizinhos e execute:

```bash
python practice/check.py m02/boundary-values
```

Olhe a lista de defeitos: qual dos seus testes encontra cada um? Compare com a [resposta](../answers/README.pt-BR.md#valores-limite).

## Resumo

Os defeitos se concentram onde um grupo termina e outro começa. Para cada limite, teste o último valor de um lado e o primeiro do outro.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Partições de equivalência](../equivalence-partitions/README.pt-BR.md) · [Próxima: Testes parametrizados](../parametrization/README.pt-BR.md)
