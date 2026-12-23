# assert e o relatório de falha

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever asserções simples e ler os valores que o pytest mostra quando elas falham

## Pré-requisitos

[O ciclo diário de testes](../../../modules/m00/daily-test-loop/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Uma asserção é uma afirmação que precisa ser verdadeira. No pytest, você a escreve com o `assert` comum, seguido de qualquer expressão Python.

O pytest prepara as linhas com `assert` dos seus arquivos de teste para que, quando uma falha, o relatório mostre os valores que estão dentro da expressão. Isso se chama introspecção. Ele só consegue mostrar o que está naquela linha. Se você compara antes e guarda `True` ou `False` em uma variável, os valores já se perderam quando o `assert` é executado.

Por isso, escreva a comparação no próprio `assert`: o resultado à esquerda, o valor esperado à direita.

Cuidado com um `assert` que não compara nada. `assert product` só pergunta se o objeto vale como verdadeiro, e qualquer `Product` vale, seja qual for a quantidade.

## Exemplos

Três testes para a mesma regra. O número certo é 7, e os três esperam 8 de propósito:

```python
# practice/m01/assert-and-introspection/example/test_three_reports.py
from stockroom.rules import Product, remove

# The three expectations are wrong on purpose: the lesson compares the reports.


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_result_kept_in_a_variable():
    is_right = remove(make_cable(), 3).quantity == 8
    assert is_right


def test_comparison_in_the_assert():
    left = remove(make_cable(), 3)
    assert left.quantity == 8


def test_whole_product():
    left = remove(make_cable(), 3)
    assert left == Product("CAB-001", "USB cable", quantity=8, reorder_point=4)
```

```bash
python -m pytest -q practice/m01/assert-and-introspection/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m01/assert-and-introspection/example
FFF                                                                      [100%]
=================================== FAILURES ===================================
________________________ test_result_kept_in_a_variable ________________________

    def test_result_kept_in_a_variable():
        is_right = remove(make_cable(), 3).quantity == 8
>       assert is_right
E       assert False

practice/m01/assert-and-introspection/example/test_three_reports.py:13: AssertionError
________________________ test_comparison_in_the_assert _________________________

    def test_comparison_in_the_assert():
        left = remove(make_cable(), 3)
>       assert left.quantity == 8
E       AssertionError: assert 7 == 8
E        +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity

practice/m01/assert-and-introspection/example/test_three_reports.py:18: AssertionError
______________________________ test_whole_product ______________________________

    def test_whole_product():
        left = remove(make_cable(), 3)
>       assert left == Product("CAB-001", "USB cable", quantity=8, reorder_point=4)
E       AssertionError: assert Product(sku='...order_point=4) == Product(sku='...order_point=4)
E         
E         Omitting 3 identical items, use -vv to show
E         Differing attributes:
E         ['quantity']
E         
E         Drill down into differing attribute quantity:
E           quantity: 7 != 8

practice/m01/assert-and-introspection/example/test_three_reports.py:23: AssertionError
=========================== short test summary info ============================
FAILED practice/m01/assert-and-introspection/example/test_three_reports.py::test_result_kept_in_a_variable
FAILED practice/m01/assert-and-introspection/example/test_three_reports.py::test_comparison_in_the_assert
FAILED practice/m01/assert-and-introspection/example/test_three_reports.py::test_whole_product
3 failed in 0.03s
```

Compare as linhas que começam com `E`:

- O primeiro teste diz só `assert False`. Algo está errado, mas você não sabe qual era a quantidade.
- O segundo mostra os dois lados, `7 == 8`, e o produto de onde saiu o 7.
- O terceiro compara o produto inteiro. O pytest omite os 3 campos iguais e diz qual é diferente: `quantity: 7 != 8`.

Compare um campo quando a regra é sobre aquele campo. Compare o objeto inteiro quando a regra é sobre ele todo.

## Erros comuns

Guardar a comparação em uma variável, ou em uma função auxiliar que devolve `True` ou `False`: o relatório perde os valores. Esquecer a comparação, como em `assert left`. Escrever `assert (left.quantity == 7, "message")` com parênteses: isso é um par de valores, que sempre vale como verdadeiro, e o pytest avisa "assertion is always true". Uma mensagem vai sem parênteses, `assert left.quantity == 7, "message"`, e raramente é necessária, porque o pytest já mostra os valores.

## Segurança

O relatório imprime os valores que compara, e em um projeto compartilhado outras pessoas podem lê-lo. Use dados fictícios nos testes, nunca senhas nem dados de pessoas reais.

## Atividade guiada

Este teste tem um `assert` e até uma mensagem, e ele passa:

```python
# practice/m01/assert-and-introspection/start/test_remove.py
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    left = remove(cable, 3)
    assert left, "removing 3 units must leave 7"
```

Execute o verificador:

```bash
python practice/check.py m01/assert-and-introspection
```

```text
$ python practice/check.py m01/assert-and-introspection
Tests that pass on the correct code: 1
MISSED  remove-adds-units: remove adds units instead of taking them
MISSED  remove-ignores-amount: remove always takes one unit
Planted defects caught: 0 of 2
```

A mensagem não confere nada. Diga por que este teste passa com os dois defeitos e mude o `assert` em `practice/m01/assert-and-introspection/start/test_remove.py` até os dois serem encontrados. Depois pense: o que mais você encontraria comparando o produto inteiro, e quanto isso custaria? Compare com a [resposta](../answers/README.pt-BR.md#assert-e-o-relatório-de-falha).

## Resumo

Coloque a comparação na linha do `assert`, e o pytest mostra os dois lados quando ela falha. Um `assert` sem comparação pode ser verdadeiro pelo motivo errado.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Preparar, agir, verificar](../arrange-act-assert/README.pt-BR.md)
