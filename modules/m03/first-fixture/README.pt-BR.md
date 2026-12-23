# Sua primeira fixture

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Mover uma preparação repetida para uma fixture e pedi-la pelo nome

## Pré-requisitos

[Invariantes e raciocínio por propriedades](../../../modules/m02/invariants-and-properties/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Muitos testes começam com a mesma preparação. Quando ela é copiada de teste em teste, as cópias vão ficando diferentes, e ninguém percebe qual diferença era intencional.

Uma fixture é uma função que prepara algo para um teste. Você a marca com `@pytest.fixture`, e o teste a pede escrevendo o nome dela como parâmetro. Antes de executar o teste, o pytest chama a fixture e passa o valor devolvido para esse parâmetro.

Por padrão, cada teste recebe um valor novo. Isso importa aqui, porque um `Stock` guarda vários produtos e muda no próprio lugar: `stock.receive` modifica o próprio objeto, ao contrário da função `receive` das regras.

```pycon
>>> from stockroom.rules import Product
>>> from stockroom.stock import Stock
>>> stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
>>> stock.receive("CAB-001", 5)
>>> stock.get("CAB-001").quantity
15
```

Se dois testes usassem o mesmo estoque, o primeiro mudaria o que o segundo vê.

## Exemplos

Os dois testes pedem `stock`. Nenhum deles chama a fixture: basta o nome do parâmetro.

```python
# practice/m03/first-fixture/example/test_stock_fixture.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_adds_units(stock):
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7
```

```bash
python -m pytest -q practice/m03/first-fixture/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m03/first-fixture/example
..                                                                       [100%]
2 passed in 0.01s
```

O primeiro teste deixa o estoque dele com 15 unidades. Mesmo assim, o segundo começa com 10 e termina com 7, porque o pytest chamou a fixture de novo para ele.

## Erros comuns

"fixture 'stok' not found": o parâmetro não tem o mesmo nome de nenhuma fixture. O pytest mostra um ERROR, não uma falha, porque o teste nem começou. "Fixture "stock" called directly": você escreveu `stock()` dentro do teste; escreva `stock` como parâmetro. Levar para a fixture um valor que explica o resultado: se quem lê precisa dele para entender o `assert`, deixe-o no teste.

## Segurança

Uma fixture executa código de verdade antes de cada teste que a pede. Aqui ela só cria objetos na memória. Nunca prepare um teste com dados de pessoas ou clientes reais.

## Atividade guiada

Os três testes de `practice/m03/first-fixture/start` copiam a mesma preparação. O último usa `decide_order`, que diz o que acontece com um pedido: um pedido pago é enviado quando há estoque suficiente.

```python
# practice/m03/first-fixture/start/test_stock.py
from stockroom.orders import decide_order
from stockroom.rules import Product
from stockroom.stock import Stock


def test_receive_adds_units():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_takes_units():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7


def test_order_for_all_ten_units_ships():
    stock = Stock([Product("CAB-001", "USB cable", quantity=12, reorder_point=4)])
    cable = stock.get("CAB-001")
    assert decide_order(cable, 10, paid=True, backorder_allowed=False) == "ship"
```

Execute o verificador e veja qual defeito passa sem ser encontrado:

```bash
python practice/check.py m03/first-fixture
```

Mova a preparação para uma única fixture chamada `stock`, com 10 unidades, e faça os três testes pedi-la. Execute o verificador de novo. Qual cópia era diferente, e por que ela escondia um defeito? Compare com a [resposta](../answers/README.pt-BR.md#sua-primeira-fixture).

## Resumo

Uma fixture dá um só lugar e um nome a uma preparação. O teste a pede com um parâmetro e, por padrão, recebe um valor novo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Preparação e limpeza com yield](../setup-and-cleanup/README.pt-BR.md)
