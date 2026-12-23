# Partições de equivalência

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Agrupar entradas que devem se comportar igual e escolher um caso de cada grupo

## Pré-requisitos

[Da regra aos casos de teste](../from-rule-to-cases/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Não dá para testar todas as quantidades. Nem é preciso: muitas entradas seguem o mesmo caminho e recebem o mesmo tipo de resposta. Um conjunto de entradas que devem se comportar igual se chama partição de equivalência, ou simplesmente grupo.

Se uma entrada do grupo funciona, as outras provavelmente também funcionam. Por isso, escolha um caso de cada grupo, em vez de vários do mesmo. Dez testes em um grupo custam dez vezes mais e encontram quase os mesmos defeitos.

Procure os grupos na regra, em três lugares:

- as entradas válidas;
- as entradas inválidas, um grupo para cada motivo de recusa;
- os resultados: duas entradas válidas que dão tipos diferentes de resposta são de grupos diferentes.

## Exemplos

Com 10 unidades em estoque, as quantidades que alguém pode passar para `remove` formam quatro grupos:

| Grupo | Algumas entradas | Resultado esperado | Caso escolhido |
|---|---|---|---|
| De 1 até o estoque | 1, 2, 4, 9, 10 | As unidades são retiradas | 4 |
| Mais do que o estoque | 11, 25, 5000 | `InsufficientStock` | 25 |
| Menos de 1 | 0, -3, -100 | `ValueError` | -3 |
| Não é um número inteiro | 2.5, `"4"`, `None` | `TypeError` | 2.5 |

Um teste para cada grupo:

```python
# practice/m02/equivalence-partitions/example/test_remove_groups.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_an_amount_in_stock_is_taken():
    assert remove(CABLE, 4).quantity == 6


def test_an_amount_above_the_stock_is_refused():
    with pytest.raises(InsufficientStock, match="CAB-001 has 10 units, cannot remove 25"):
        remove(CABLE, 25)


def test_an_amount_below_one_is_refused():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        remove(CABLE, -3)


def test_an_amount_that_is_not_a_whole_number_is_refused():
    with pytest.raises(TypeError, match="amount must be a whole number"):
        remove(CABLE, 2.5)
```

## Resultados esperados

```text
$ python -m pytest -q practice/m02/equivalence-partitions/example
....                                                                     [100%]
4 passed in 0.02s
```

Agora imagine uma suíte que retira 1, 2, 4 e 9 unidades. Ela também tem quatro testes que passam, mas todos no primeiro grupo. Se alguém apagasse a comparação com o estoque, aquela suíte continuaria passando. Aqui, o segundo teste falharia.

## Erros comuns

Escolher as primeiras entradas que vêm à cabeça: quase sempre são válidas e do mesmo grupo. Colocar todas as entradas inválidas em um grupo só: cada motivo de recusa é uma verificação separada no código. Tratar os grupos como certeza: eles são a sua leitura da regra. Se duas entradas de um grupo dão tipos diferentes de resposta, divida-o.

## Segurança

Um caso para cada grupo é uma escolha que aceita algum risco. Onde um erro custa caro, teste mais de uma entrada do grupo.

## Atividade guiada

`days_left` diz quantos dias o estoque dura:

```python
# from stockroom/forecast.py
def days_left(product, daily_use):
    """Return how many days the stock lasts when daily_use units leave each day."""
    if isinstance(daily_use, bool) or not isinstance(daily_use, (int, float)):
        raise TypeError("daily_use must be a number")
    if not daily_use > 0:
        raise ValueError("daily_use must be greater than 0")
    return product.quantity / daily_use
```

A pasta start tem três testes para essa função, com 10 unidades em estoque:

```python
# practice/m02/equivalence-partitions/start/test_days_left.py
from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_one_unit_a_day():
    assert days_left(CABLE, 1) == 10


def test_two_units_a_day():
    assert days_left(CABLE, 2) == 5


def test_five_units_a_day():
    assert days_left(CABLE, 5) == 2
```

Anote os grupos de `daily_use` e olhe também para os resultados. Em qual grupo estão os três testes? Em `practice/m02/equivalence-partitions/start/test_days_left.py`, mantenha um deles e acrescente um teste para cada grupo que falta. Depois execute:

```bash
python practice/check.py m02/equivalence-partitions
```

Compare com a [resposta](../answers/README.pt-BR.md#partições-de-equivalência).

## Resumo

Entradas que devem se comportar igual formam um grupo, e um caso o representa. Procure grupos nas entradas válidas, em cada motivo de recusa e nos tipos de resultado.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Da regra aos casos de teste](../from-rule-to-cases/README.pt-BR.md) · [Próxima: Valores-limite](../boundary-values/README.pt-BR.md)
