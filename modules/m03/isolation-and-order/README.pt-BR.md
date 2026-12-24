# Isolamento e ordem dos testes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar e remover estado compartilhado entre testes

## Pré-requisitos

[Fixtures parametrizadas](../parametrized-fixtures/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um teste isolado dá o mesmo resultado sozinho, com os outros e em qualquer ordem. Quando os testes compartilham algo que muda, um deles pode depender do que outro fez antes. A suíte passa até alguém executar um único teste, remover um deles ou mudar a ordem.

O que é compartilhado costuma passar despercebido:

- um objeto ou dicionário criado no começo do arquivo;
- uma fixture de escopo maior cujo valor muda;
- um atributo de classe;
- um arquivo em um lugar fixo.

O pytest executa os testes de um arquivo de cima para baixo e não tem uma opção própria para inverter. Mas, quando você escreve node IDs na linha de comando, ele os executa na ordem em que você escreveu.

## Exemplos

Este arquivo tem um único estoque, criado quando o arquivo é importado:

```python
# practice/m03/isolation-and-order/example/test_order.py
from stockroom.rules import Product
from stockroom.stock import Stock

STOCK = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_adds_units():
    STOCK.receive("CAB-001", 5)
    cable = STOCK.get("CAB-001")
    assert cable.quantity == 15


def test_remove_takes_units():
    STOCK.remove("CAB-001", 3)
    cable = STOCK.get("CAB-001")
    assert cable.quantity == 12
```

Execute-o normalmente e depois com os dois testes na ordem contrária:

```bash
python -m pytest -q practice/m03/isolation-and-order/example/test_order.py
python -m pytest -q --tb=short practice/m03/isolation-and-order/example/test_order.py::test_remove_takes_units practice/m03/isolation-and-order/example/test_order.py::test_receive_adds_units
```

## Resultados esperados

Na ordem do arquivo, tudo parece bem:

```text
$ python -m pytest -q practice/m03/isolation-and-order/example/test_order.py
..                                                                       [100%]
2 passed in 0.01s
```

Na ordem contrária, os dois falham:

```text
$ python -m pytest -q --tb=short practice/m03/isolation-and-order/example/test_order.py::test_remove_takes_units practice/m03/isolation-and-order/example/test_order.py::test_receive_adds_units
FF                                                                       [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m03/isolation-and-order/example/test_order.py:17: in test_remove_takes_units
    assert cable.quantity == 12
E   AssertionError: assert 7 == 12
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
___________________________ test_receive_adds_units ____________________________
practice/m03/isolation-and-order/example/test_order.py:11: in test_receive_adds_units
    assert cable.quantity == 15
E   AssertionError: assert 12 == 15
E    +  where 12 = Product(sku='CAB-001', name='USB cable', quantity=12, reorder_point=4).quantity
=========================== short test summary info ============================
FAILED practice/m03/isolation-and-order/example/test_order.py::test_remove_takes_units
FAILED practice/m03/isolation-and-order/example/test_order.py::test_receive_adds_units
2 failed in 0.02s
```

O número 12 era a pista. O teste diz que retira 3 unidades, mas nada nele explica o 12: são 10, mais as 5 do outro teste, menos 3. O conserto é dar a cada teste o próprio estoque, com uma fixture de escopo `function`, e esperar 7.

## Erros comuns

Fixar a ordem para a suíte passar: a dependência continua lá, só que escondida. Desfazer a mudança no fim do teste: isso não é executado se o teste falhar. Copiar para o `assert` o número da falha: primeiro descubra quem mudou os dados. Olhar só o teste que falhou: muitas vezes quem mudou o estado compartilhado passou.

## Segurança

Quando os testes compartilham algo real, como um arquivo ou um banco de dados, a ordem também pode decidir o que é apagado. Isole isso primeiro.

## Atividade guiada

Este arquivo passa na ordem dele, mas compartilha duas coisas entre os testes:

```python
# practice/m03/isolation-and-order/start/test_orders.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

ORDER = {"CAB-001": 2, "MOU-001": 1}


@pytest.fixture(scope="module")
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove_all_takes_the_units(stock):
    stock.remove_all(ORDER)
    assert stock.get("CAB-001").quantity == 8


def test_refused_order_changes_nothing(stock):
    ORDER["MOU-001"] = 4
    with pytest.raises(InsufficientStock):
        stock.remove_all(ORDER)
    assert stock.get("CAB-001").quantity == 8
```

Neste exercício o verificador também executa a suíte do último teste para o primeiro. Execute os três comandos:

```bash
python -m pytest -q practice/m03/isolation-and-order/start
python -m pytest -q --tb=short practice/m03/isolation-and-order/start/test_orders.py::test_refused_order_changes_nothing practice/m03/isolation-and-order/start/test_orders.py::test_remove_all_takes_the_units
python practice/check.py m03/isolation-and-order
```

Encontre as duas coisas compartilhadas e dê a cada teste os próprios dados. Um número esperado também precisa mudar. Termine quando o verificador aceitar a suíte. Por que não basta corrigir o escopo da fixture? Compare com a [resposta](../answers/README.pt-BR.md#isolamento-e-ordem-dos-testes).

## Resumo

Se um teste só passa depois de outro, eles compartilham estado. Execute-o sozinho e em outra ordem, encontre o que muda e dê a cada teste os próprios dados. O próximo módulo mostra o que fazer quando o código depende de algo que um teste não consegue criar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Fixtures parametrizadas](../parametrized-fixtures/README.pt-BR.md)
