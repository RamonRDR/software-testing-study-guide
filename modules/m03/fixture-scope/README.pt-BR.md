# Escopo de fixtures

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher um escopo pesando velocidade e isolamento

## Pré-requisitos

[Preparação e limpeza com yield](../setup-and-cleanup/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

O escopo de uma fixture diz quanto tempo o valor dela dura. No padrão, `function`, cada teste recebe um novo. Com `scope="module"`, todos os testes de um arquivo compartilham um valor, e com `scope="session"`, todos os testes da execução. O código depois do `yield` passa a ser executado uma única vez, quando termina o último desses testes.

Um escopo maior economiza tempo quando a preparação é lenta. Em troca, você perde isolamento: um teste passa a poder afetar o resultado de outro. Faça duas perguntas, nesta ordem:

1. Um teste pode mudar o valor? Se pode, mantenha `function`.
2. Se não pode, a preparação é lenta a ponto de importar? Se não é, mantenha `function` também.

Um `Product` não pode ser mudado, então os testes podem compartilhá-lo. Um `Stock` muda, então eles não podem.

## Exemplos

Aqui um arquivo inteiro compartilha um estoque:

```python
# practice/m03/fixture-scope/example/test_shared_stock.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture(scope="module")
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_adds_units(stock):
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    cable = stock.get("CAB-001")
    assert cable.quantity == 7
```

No segundo arquivo, só os produtos são compartilhados, e cada teste monta o próprio estoque com eles. Uma fixture pede outra do mesmo jeito que um teste, com um parâmetro:

```python
# from practice/m03/fixture-scope/example/test_shared_products.py
@pytest.fixture(scope="module")
def products():
    return (Product("CAB-001", "USB cable", quantity=10, reorder_point=4),)


@pytest.fixture
def stock(products):
    return Stock(products)
```

A opção `--setup-show` mostra quando cada fixture é preparada (SETUP) e limpa (TEARDOWN). A letra é o escopo: `M` de module, `F` de function.

```bash
python -m pytest -q --tb=short --setup-show practice/m03/fixture-scope/example/test_shared_stock.py
python -m pytest -q --setup-show practice/m03/fixture-scope/example/test_shared_products.py
```

## Resultados esperados

Com o estoque compartilhado, há um SETUP para dois testes. O segundo teste esperava 10 menos 3, mas o primeiro já tinha somado 5, então ele encontrou 12:

```text
$ python -m pytest -q --tb=short --setup-show practice/m03/fixture-scope/example/test_shared_stock.py
    SETUP    M stock
        practice/m03/fixture-scope/example/test_shared_stock.py::test_receive_adds_units (fixtures used: stock) .
        practice/m03/fixture-scope/example/test_shared_stock.py::test_remove_takes_units (fixtures used: stock) F
    TEARDOWN M stock
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m03/fixture-scope/example/test_shared_stock.py:21: in test_remove_takes_units
    assert cable.quantity == 7
E   AssertionError: assert 12 == 7
E    +  where 12 = Product(sku='CAB-001', name='USB cable', quantity=12, reorder_point=4).quantity
=========================== short test summary info ============================
FAILED practice/m03/fixture-scope/example/test_shared_stock.py::test_remove_takes_units
1 failed, 1 passed in 0.02s
```

No segundo arquivo, `products` é preparada uma vez e `stock`, duas:

```text
$ python -m pytest -q --setup-show practice/m03/fixture-scope/example/test_shared_products.py
    SETUP    M products
        SETUP    F stock (fixtures used: products)
        practice/m03/fixture-scope/example/test_shared_products.py::test_receive_adds_units (fixtures used: products, stock) .
        TEARDOWN F stock
        SETUP    F stock (fixtures used: products)
        practice/m03/fixture-scope/example/test_shared_products.py::test_remove_takes_units (fixtures used: products, stock) .
        TEARDOWN F stock
    TEARDOWN M products
2 passed in 0.01s
```

## Erros comuns

Ampliar o escopo para ganhar tempo sem medir: criar um objeto pequeno não custa quase nada. "ScopeMismatch": uma fixture de escopo maior pediu outra de escopo menor, que terminaria cedo demais. Corrigir o número esperado para a versão compartilhada passar: 12 só estaria certo enquanto o outro teste fosse executado antes.

## Segurança

Com um escopo maior, o recurso fica aberto até o último teste que o compartilha. Tenha ainda mais cuidado quando ele é algo fora do teste, como um arquivo.

## Atividade guiada

Este arquivo passa, e mesmo assim o estoque compartilhado esconde um defeito:

```python
# practice/m03/fixture-scope/start/test_restock.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture(scope="module")
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=4, reorder_point=4)])


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 2)
    assert stock.get("CAB-001").quantity == 2


def test_product_at_its_reorder_point_needs_restock(stock):
    assert stock.to_restock() == ["CAB-001"]
```

Execute o verificador. Qual regra passa sem ser conferida, e quantas unidades o segundo teste vê de verdade? Corrija o escopo e execute o verificador de novo:

```bash
python practice/check.py m03/fixture-scope
```

Depois escolha um escopo para cada fixture e diga o motivo:

1. Uma tupla com três produtos.
2. Uma tabela de preços que leva quatro segundos para ser montada e que os testes só leem.
3. Um `Stock` que leva quatro segundos para ser montado e que alguns testes mudam.

Compare com a [resposta](../answers/README.pt-BR.md#escopo-de-fixtures).

## Resumo

Comece com `function`. Amplie o escopo só para algo lento que nenhum teste muda. Um objeto compartilhado que muda pode fazer um teste falhar, ou fazê-lo passar escondendo um defeito.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Preparação e limpeza com yield](../setup-and-cleanup/README.pt-BR.md) · [Próxima: Compartilhar fixtures com conftest.py](../conftest/README.pt-BR.md)
