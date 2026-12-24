# O que a cobertura não prova

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Mostrar um defeito que sobrevive a uma suíte com cobertura total

## Pré-requisitos

[Cobertura de linhas e desvios](../line-and-branch-coverage/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

A cobertura registra o que foi executado. Ela não registra se um teste perceberia um resultado errado. Por isso uma suíte pode executar todas as linhas e todos os desvios, mostrar 100% e ainda deixar passar um defeito.

São quatro os motivos comuns:

- O teste não confere o resultado, ou confere só uma parte.
- Os valores escolhidos dão o mesmo resultado com e sem o defeito.
- Uma decisão cabe em uma linha, como `"ship" if paid else "hold"`. A ferramenta vê uma linha executada, e não as duas respostas.
- Falta uma regra no código. Uma linha que ninguém escreveu não aparece como ausente.

Cobertura baixa é um aviso confiável: aquele código não foi testado. Cobertura alta não prova o contrário.

## Exemplos

Esta suíte testa `days_left`, que divide o estoque pelas unidades que saem por dia:

```python
# practice/m07/what-coverage-misses/example/test_forecast.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_days_left():
    assert days_left(CABLE, 5) == 2


def test_daily_use_must_be_positive():
    with pytest.raises(ValueError, match="greater than 0"):
        days_left(CABLE, 0)


def test_daily_use_must_be_a_number():
    with pytest.raises(TypeError, match="must be a number"):
        days_left(CABLE, "5")
```

```bash
python -m pytest -q --cov=stockroom.forecast --cov-branch --cov-report= practice/m07/what-coverage-misses/example
python -m coverage report --show-missing
```

## Resultados esperados

```text
$ python -m pytest -q --cov=stockroom.forecast --cov-branch --cov-report= practice/m07/what-coverage-misses/example
...                                                                      [100%]
3 passed in 0.05s
```

```text
$ python -m coverage report --show-missing
Name                    Stmts   Miss Branch BrPart  Cover   Missing
-------------------------------------------------------------------
stockroom/forecast.py       6      0      4      0   100%
-------------------------------------------------------------------
TOTAL                       6      0      4      0   100%
```

Não falta nada, e mesmo assim a suíte aceita um defeito. Se `/` virasse `//`, que descarta a fração, os três testes passariam, porque 10 dividido por 5 dá um número inteiro:

```pycon
>>> 10 / 5, 10 // 5
(2.0, 2)
>>> 10 / 4, 10 // 4
(2.5, 2)
```

Com um uso diário de 4, o teste esperaria 2.5 e encontraria o defeito. A tabela seria a mesma de antes. O que mudou foi o valor, e a cobertura não olha os valores.

## Erros comuns

Definir uma porcentagem como meta: as pessoas passam a escrever testes que executam código e não conferem nada. Tomar 100% como o fim do trabalho: é a hora de olhar os valores e cada `assert`. Ignorar a cobertura porque ela prova pouco: o que ela mostra como ausente continua ausente. Copiar o resultado do código para o `assert`: assim o teste também concorda com o defeito.

## Segurança

Um número alto pode dar falsa confiança justamente onde um erro custa caro, como em dinheiro ou permissões. Em um relatório, diga quais regras foram conferidas e não apresente a porcentagem como garantia.

## Atividade guiada

`decide_order` tem quatro respostas. Esta suíte testa duas delas:

```python
# practice/m07/what-coverage-misses/start/test_orders.py
from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_paid_order_ships():
    assert decide_order(CABLE, 3, paid=True, backorder_allowed=False) == "ship"


def test_order_above_the_stock_waits():
    assert decide_order(CABLE, 11, paid=True, backorder_allowed=True) == "backorder"
```

Antes de executar, anote a cobertura que você espera. Depois meça e execute o verificador:

```bash
python -m pytest -q --cov=stockroom.orders --cov-branch --cov-report= practice/m07/what-coverage-misses/start
python -m coverage report --show-missing
python practice/check.py m07/what-coverage-misses
```

Compare a tabela com o número de defeitos encontrados. Esta é a parte de `decide_order` que decide:

```python
# from stockroom/orders.py
    if amount <= product.quantity:
        return "ship" if paid else "hold"
    return "backorder" if backorder_allowed else "reject"
```

Explique por que a tabela não mostra as respostas que faltam. Depois escreva os testes que encontram os três defeitos e meça de novo. Compare com a [resposta](../answers/README.pt-BR.md#o-que-a-cobertura-não-prova).

## Resumo

A cobertura mostra o que não foi executado. Só um bom valor e um `assert` completo mostram que um resultado errado seria percebido. A próxima aula mede exatamente isso.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Cobertura de linhas e desvios](../line-and-branch-coverage/README.pt-BR.md) · [Próxima: Avaliar a suíte com defeitos plantados](../planted-defects/README.pt-BR.md)
