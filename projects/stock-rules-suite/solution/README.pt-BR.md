# Stock Rules Suite: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

Um arquivo para cada função. Os testes de `receive`:

```python
# practice/m09/stock-rules-suite/solution/test_receive.py
import pytest

from stockroom.rules import Product, receive

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_the_amount_and_keeps_the_other_fields():
    expected = Product("CAB-001", "USB cable", quantity=35, reorder_point=4)
    assert receive(CABLE, 25) == expected


def test_receive_accepts_one_unit():
    assert receive(CABLE, 1).quantity == 11


def test_receive_refuses_zero_units():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        receive(CABLE, 0)
```

Os testes de `remove`, que tem dois limites:

```python
# practice/m09/stock-rules-suite/solution/test_remove.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_remove_takes_the_amount_and_keeps_the_other_fields():
    expected = Product("CAB-001", "USB cable", quantity=6, reorder_point=4)
    assert remove(CABLE, 4) == expected


def test_remove_accepts_one_unit():
    assert remove(CABLE, 1).quantity == 9


def test_remove_accepts_the_whole_stock():
    assert remove(CABLE, 10).quantity == 0


def test_remove_refuses_one_unit_above_the_stock():
    message = "CAB-001 has 10 units, cannot remove 11"
    with pytest.raises(InsufficientStock, match=message):
        remove(CABLE, 11)


def test_remove_refuses_zero_units():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        remove(CABLE, 0)
```

E os testes do ponto de reposição:

```python
# practice/m09/stock-rules-suite/solution/test_restock.py
from stockroom.rules import Product, needs_restock


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_one_unit_below_the_reorder_point_needs_restock():
    assert needs_restock(cable(3))


def test_the_reorder_point_itself_needs_restock():
    assert needs_restock(cable(4))


def test_one_unit_above_the_reorder_point_does_not_need_restock():
    assert not needs_restock(cable(5))
```

## Resultado esperado

```text
$ python practice/check.py m09/stock-rules-suite --solution
Tests that pass on the correct code: 11
caught  receive-ignores-amount: receive always adds one unit
caught  m09-receive-refuses-one-unit: receive needs at least two units
caught  m01-receive-accepts-zero: receive accepts zero units
caught  remove-ignores-amount: remove always takes one unit
caught  remove-rejects-last-unit: remove refuses to empty the stock
caught  m09-remove-lets-one-too-many: one unit above the stock is not refused as such
caught  m09-remove-accepts-zero: remove accepts zero units
caught  m09-restock-only-at-the-point: a product below its reorder point is not listed
caught  m09-restock-one-early: one unit above the reorder point needs restock
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
Planted defects caught: 10 of 10
This does not prove that the suite is complete.
```

O seu número de testes pode ser diferente. O que importa é que cada limite tenha dois vizinhos e que você saiba dizer por que cada teste existe.

## Decisões

**Os casos saíram de uma lista.** Esta é a que está por trás da solução, para um produto com 10 unidades e ponto de reposição 4:

| Regra | Caso comum | Limite e seus vizinhos |
|---|---|---|
| `receive`: pelo menos 1 | 25 dá 35 | 0 é recusado, 1 dá 11 |
| `remove`: pelo menos 1 | 4 dá 6 | 0 é recusado, 1 dá 9 |
| `remove`: nunca mais que o estoque | 4 dá 6 | 10 dá 0, 11 é recusado |
| `needs_restock`: no ponto ou abaixo | 3 diz sim | 4 diz sim, 5 diz não |

**Onze unidades, não cinquenta.** Com o defeito `m09-remove-lets-one-too-many`, um pedido de 50 unidades continua sendo recusado do jeito certo. Só o 11 mostra o problema: a verificação de `remove` o deixa passar, e então `Product` recusa uma quantidade de -1 com `ValueError`. Um teste que esperasse qualquer exceção ficaria satisfeito. Este espera `InsufficientStock`, porque quem chama `remove` trata esse erro de outra maneira.

**O ponto de reposição tem três testes.** Dois vizinhos, 4 e 5, bastam para o limite. A quantidade 3 representa todos os produtos abaixo do ponto, e é o caso comum desta regra. Um defeito que aceita só o número exato, `==` no lugar de `<=`, passa com 4 e 5 e falha com 3.

**Um teste para cada operação compara o produto inteiro.** Os testes originais olhavam só a quantidade. Comparar com um `Product` completo verifica a última regra da lista em uma linha. Os testes de limite continuam olhando só a quantidade, porque esse é o assunto deles, e uma falha ali é mais curta de ler.

**O produto `CABLE` é compartilhado pelos testes de um arquivo.** Isso é seguro porque um `Product` não pode ser mudado: cada operação devolve um novo. Com um objeto que muda, cada teste precisaria do seu.

**Alternativas recusadas:**

- Um teste longo para cada função. A primeira falha esconderia as outras, e o relatório diria menos.
- Um cálculo no valor esperado, como `CABLE.quantity + 25`. Ele repete o código, e quem comete o mesmo erro duas vezes vê um teste verde.
- Mais casos comuns, como 2, 3 e 7. Eles pertencem ao mesmo grupo do 4, então somam tempo e nenhuma proteção.
- Testes com texto ou `None` como quantidade. Eles são úteis, mas não estão nas regras deste projeto. O próximo projeto trata de validação.

## Extensões

**1. Testes parametrizados.** Os três casos do ponto de reposição têm a mesma ação e o mesmo tipo de verificação, então cabem em um teste. A recusa de zero unidades é igual para as duas operações e também cabe:

```python
# practice/m09/stock-rules-suite/extension/test_unit_cases.py
import pytest

from stockroom.rules import Product, needs_restock, receive, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize("operation", [receive, remove])
def test_zero_units_are_refused(operation):
    with pytest.raises(ValueError, match="amount must be at least 1"):
        operation(CABLE, 0)


@pytest.mark.parametrize(("quantity", "expected"), [
    pytest.param(3, True, id="one below"),
    pytest.param(4, True, id="at the point"),
    pytest.param(5, False, id="one above"),
])
def test_restock_around_the_reorder_point(quantity, expected):
    product = Product("CAB-001", "USB cable", quantity, reorder_point=4)
    assert needs_restock(product) is expected
```

Mantenha a recusa de 11 unidades separada da recusa de 0: o erro é diferente, e o motivo também. Um teste parametrizado que precisa de um `if` para decidir o que verificar é, na verdade, dois testes.

**2. Um defeito plantado por você.** Faça a cópia ao lado da pasta do guia e trabalhe só nela:

```bash
python -c "import shutil; shutil.copytree('.', '../../planted')"
cd ../../planted
python -m pytest -q practice/m09/stock-rules-suite/start
```

Na cópia, o fim de `receive` fica assim:

```python
return replace(product, quantity=product.quantity + amount, reorder_point=0)
```

Com verificações só da quantidade, todos os testes passam. A comparação com o produto inteiro falha, porque o resultado tem ponto de reposição 0 onde se esperava 4. No uso real, este produto sairia da lista de reposição assim que alguém recebesse uma entrega. Ao terminar, volte à pasta `stockroom` do guia e apague `planted`.

**3. A propriedade.**

```python
# practice/m09/stock-rules-suite/extension/test_round_trip.py
from stockroom.rules import Product, receive, remove


def test_removing_what_was_received_returns_the_same_product():
    for stock in range(4):
        product = Product("CAB-001", "USB cable", stock, reorder_point=4)
        for amount in range(1, 6):
            assert remove(receive(product, amount), amount) == product
```

A propriedade nunca consegue encontrar um defeito que erra do mesmo jeito nos dois sentidos, nem um que esteja fora das duas funções. Os três defeitos de `needs_restock` são invisíveis para ela. Também são os dois que aceitam zero e o que deixa passar uma unidade a mais, porque o laço só usa quantidades que as duas funções precisam aceitar. Uma propriedade complementa os exemplos com resultado exato. Ela não os substitui.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
