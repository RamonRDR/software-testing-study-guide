# Respostas do M01

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respostas das atividades guiadas do M01. Tente cada atividade antes. Quando a pergunta é aberta, o texto diz o que uma boa resposta precisa ter.

## assert e o relatório de falha

```python
# practice/m01/assert-and-introspection/solution/test_remove.py
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    left = remove(cable, 3)
    assert left.quantity == 7
```

```text
$ python practice/check.py m01/assert-and-introspection --solution
Tests that pass on the correct code: 1
caught  remove-adds-units: remove adds units instead of taking them
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

A linha original perguntava se `left` vale como verdadeiro. `remove` devolve um `Product` com ou sem os defeitos, então a resposta era sempre sim. O texto depois da vírgula só aparece quando o `assert` falha.

Comparar o produto inteiro, `assert left == Product("CAB-001", "USB cable", quantity=7, reorder_point=4)`, também encontraria um `remove` que muda o nome ou o ponto de reposição. O custo é que o teste passa a depender de todos os campos: um campo novo em `Product` pode obrigar você a mudá-lo. As duas respostas passam no verificador. Uma boa resposta diz de qual regra o teste trata.

## Preparar, agir, verificar

A preparação é a criação do `Stock`, e a ação é `remove_all`. As verificações estavam no lugar errado, antes da ação, então só confirmavam os números que o próprio teste tinha acabado de escrever. Depois da ação, nada era comparado.

```python
# practice/m01/arrange-act-assert/solution/test_remove_all.py
from stockroom.rules import Product
from stockroom.stock import Stock


def test_remove_all_takes_from_each_product():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])

    stock.remove_all({"CAB-001": 4, "MOU-001": 2})

    assert stock.get("CAB-001").quantity == 6
    assert stock.get("MOU-001").quantity == 1
```

```text
$ python practice/check.py m01/arrange-act-assert --solution
Tests that pass on the correct code: 1
caught  remove-ignores-amount: remove always takes one unit
caught  m01-remove-all-stops-early: remove_all changes only the first product
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

10 menos 4 é 6, e 3 menos 2 é 1. O teste precisa conferir os dois produtos: o primeiro fica certo mesmo quando `remove_all` esquece o resto. As duas linhas de `assert` ficam juntas porque conferem o resultado de uma única ação.

## Nomes que explicam o comportamento

O pytest encontra só um teste. As duas funções se chamam `test_remove`, então a segunda substituiu a primeira, e a conferência com 10 unidades nunca foi executada. É por isso que `remove-rejects-last-unit` não é encontrado.

```python
# practice/m01/test-names/solution/test_remove.py
from stockroom.rules import Product, remove


def test_remove_can_empty_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0


def test_remove_takes_the_amount_from_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
```

```text
$ python practice/check.py m01/test-names --solution
Tests that pass on the correct code: 2
caught  remove-rejects-last-unit: remove refuses to empty the stock
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Outros nomes também estão certos se disserem a situação e o resultado. `test_remove_10` e `test_remove_3` satisfariam o verificador, mas não diriam a você qual regra quebrou.

## Escolher quais testes executar

1. O node ID escolhe exatamente um teste:

```text
$ python -m pytest -q tests/test_rules.py::test_remove_can_empty_the_stock
.                                                                        [100%]
1 passed in 0.01s
```

2. Um caminho e uma expressão podem ser usados juntos:

```text
$ python -m pytest -q --collect-only -k "remove and not all" tests/test_stock.py
tests/test_stock.py::test_receive_and_remove_change_one_product
tests/test_stock.py::test_unknown_product[remove]
tests/test_stock.py::test_failed_remove_changes_nothing

3/11 tests collected (8 deselected) in 0.01s
```

3. Um comando aceita mais de um caminho:

```text
$ python -m pytest -q --collect-only -k restock tests/test_rules.py tests/test_stock.py
tests/test_rules.py::test_restock_at_or_below_the_reorder_point[3-True]
tests/test_rules.py::test_restock_at_or_below_the_reorder_point[4-True]
tests/test_rules.py::test_restock_at_or_below_the_reorder_point[5-False]
tests/test_stock.py::test_to_restock_lists_only_low_products

4/39 tests collected (35 deselected) in 0.01s
```

O `-k stock` também procura no nome do arquivo. `test_unknown_product` está em `test_stock.py`, então é escolhido, junto com todos os outros testes daquele arquivo. Se você quer só nomes de funções, olhe a lista antes e escolha um pedaço mais preciso.

## Testar exceções

```python
# practice/m01/testing-exceptions/solution/test_errors.py
import pytest

from stockroom.rules import InsufficientStock, Product, receive, remove


def test_receive_refuses_zero_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(ValueError, match="amount must be at least 1"):
        receive(cable, 0)


def test_remove_refuses_more_than_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(InsufficientStock, match="has 10 units, cannot remove 11"):
        remove(cable, 11)
```

```text
$ python practice/check.py m01/testing-exceptions --solution
Tests that pass on the correct code: 2
caught  m01-receive-accepts-zero: receive accepts zero units
caught  m01-remove-loses-its-error: remove no longer raises InsufficientStock
caught  m01-error-shows-wrong-stock: the InsufficientStock message shows the wrong stock
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

No primeiro teste, `CAB-1` não é um SKU válido. `Product` gerou `ValueError` dentro do bloco, e `receive` nunca foi chamado. Com um produto válido fora do bloco e o `match`, só a recusa da quantidade faz o teste passar.

No segundo, `Exception` aceitava tudo. Com o defeito `m01-remove-loses-its-error`, `remove` tenta criar um produto com -1 unidade, e `Product` gera `ValueError`. É uma exceção, mas não a que a regra promete. O `match` encontra o último defeito, em que a mensagem mostra o estoque errado.

Um `match` mais curto serve se incluir o 10, que é o número que esse defeito muda.

## Comparar números e coleções

O primeiro teste aceitaria 2, ou até 3.4, porque `abs=1` permite uma diferença de um dia. O segundo aceitaria `["MOU-001", "KEY-001"]`, na ordem errada, e também uma lista com um SKU repetido.

```python
# practice/m01/comparing-values/solution/test_reports.py
from stockroom.forecast import days_left
from stockroom.rules import Product
from stockroom.stock import Stock


def test_days_left_keeps_the_fraction():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert days_left(cable, 4) == 2.5


def test_restock_list_is_in_sku_order():
    stock = Stock([
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    ])
    assert stock.to_restock() == ["KEY-001", "MOU-001"]
```

```text
$ python practice/check.py m01/comparing-values --solution
Tests that pass on the correct code: 2
caught  days-left-rounds: days_left drops the fraction of a day
caught  m01-products-keep-entry-order: products come in the order in which they were added
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Aqui `pytest.approx` não é necessário: 10 dividido por 4 é exatamente 2.5, e o computador consegue guardar esse número sem aproximação. `pytest.approx(2.5)`, com a tolerância padrão, também é uma boa resposta, e é mais segura se alguém mudar os números depois.

No segundo teste, os produtos são adicionados com o mouse primeiro de propósito. Se já estivessem na ordem dos SKUs, uma função que não ordena daria o mesmo resultado.

## Marcadores, skip e xfail

Sem o `skip`, o primeiro teste falha com `assert True is False`. A regra diz que um produto no ponto de reposição precisa de reposição, então o código está certo e a expectativa está errada.

Sem o `xfail`, o segundo falha com um `AttributeError`: o teste diz `quantty` em vez de `quantity`. O motivo do marcador era falso. `remove` esvazia o estoque, sim, e o `xfail` aceitou um erro de digitação como se fosse o problema conhecido. Com `raises=AssertionError`, isso teria sido percebido.

```python
# practice/m01/markers-skip-xfail/solution/test_hidden.py
from stockroom.rules import Product, needs_restock, remove


def test_product_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True


def test_remove_can_empty_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0
```

```text
$ python practice/check.py m01/markers-skip-xfail --solution
Tests that pass on the correct code: 2
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  remove-rejects-last-unit: remove refuses to empty the stock
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Nenhum dos problemas estava no Stockroom e, enquanto os testes estavam silenciados, as duas regras ficaram sem proteção. Apagar os testes também tiraria os marcadores, mas aí o verificador não encontraria nenhum teste.

## Ler relatórios e códigos de saída

1. **0.** Todos os testes das regras passam.
2. **0.** O único teste foi pulado.
3. **5.** A expressão tem um erro de digitação, `supplyer`, então todos os testes ficaram de fora.
4. **4.** O arquivo se chama `test_outcomes.py`, e o caminho não existe.

```text
$ python -m pytest -q -ra practice/m01/reading-reports/example/test_all_skipped.py
s                                                                        [100%]
=========================== short test summary info ============================
SKIPPED [1] practice/m01/reading-reports/example/test_all_skipped.py:7: fails, look at it later
1 skipped in 0.01s
```

```text
$ python -m pytest -q -k supplyer practice/m01/reading-reports/example/test_outcomes.py
5 deselected in 0.01s
```

```text
$ python -m pytest -q practice/m01/reading-reports/example/test_outcome.py
no tests ran in 0.00s
ERROR: file or directory not found: practice/m01/reading-reports/example/test_outcome.py
```

O segundo comando dá 0 sem conferir nenhuma regra. O relatório mostra isso: a letra é `s`, e a última linha diz "1 skipped" e não tem "passed". O teste até espera 8, que está errado, e ninguém percebe enquanto ele é pulado.

Uma boa resposta olha o número de testes que passaram, não só a ausência de falhas.

[Voltar ao guia](../../../docs/localized/README.pt-BR.md)
