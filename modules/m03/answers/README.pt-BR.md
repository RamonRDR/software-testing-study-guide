# Respostas do M03

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respostas das atividades guiadas do M03. Tente cada atividade antes. Quando a pergunta é aberta, o texto diz o que uma boa resposta precisa ter.

## Sua primeira fixture

```python
# practice/m03/first-fixture/solution/test_stock.py
import pytest

from stockroom.orders import decide_order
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


def test_order_for_all_ten_units_ships(stock):
    cable = stock.get("CAB-001")
    assert decide_order(cable, 10, paid=True, backorder_allowed=False) == "ship"
```

```text
$ python practice/check.py m03/first-fixture --solution
Tests that pass on the correct code: 3
caught  receive-ignores-amount: receive always adds one unit
caught  remove-ignores-amount: remove always takes one unit
caught  decision-refuses-last-unit: an order for the whole stock does not ship
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

A cópia do terceiro teste tinha 12 unidades. O nome diz que o pedido leva todas as dez unidades, mas com 12 sobravam 2, então uma regra que recusa a última unidade dava a mesma resposta. Com uma única preparação, o pedido é exatamente do tamanho do estoque. Uma boa resposta aponta o 12 e o limite que ele escondia.

## Preparação e limpeza com yield

Troque `return` por `yield` e feche o aparelho depois:

```python
# from practice/m03/setup-and-cleanup/solution/test_scanner.py
@pytest.fixture
def scanner():
    device = Scanner()
    device.open()
    yield device
    device.close()
```

```text
$ python practice/check.py m03/setup-and-cleanup --solution
Tests that pass on the correct code: 2
caught  receive-ignores-amount: receive always adds one unit
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Com `== 16` há 1 falha e 1 teste que passa. O primeiro teste falha por causa do número errado, e o segundo ainda encontra o leitor livre. Se você tivesse escrito `scanner.close()` no fim de cada teste, o verificador também aceitaria, mas esta última experiência terminaria com uma falha e um erro.

## Escopo de fixtures

`restock-ignores-reorder-point` passa sem ser encontrado. O primeiro teste retira 2 das 4 unidades, então o segundo vê 2, e não as 4 que o nome promete. Com 2, tanto `<` quanto `<=` pedem reposição. Sem o escopo compartilhado, ele vê 4 e encontra o defeito:

```python
# from practice/m03/fixture-scope/solution/test_restock.py
@pytest.fixture
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=4, reorder_point=4)])
```

```text
$ python practice/check.py m03/fixture-scope --solution
Tests that pass on the correct code: 2
caught  remove-ignores-amount: remove always takes one unit
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Para as três fixtures:

1. `function`. Compartilhar seria seguro, porque produtos não mudam, mas a preparação não custa quase nada.
2. `module` ou `session`. É lenta, e nenhum teste a muda.
3. `function`, embora seja lenta, porque alguns testes a mudam. Uma boa resposta também pode compartilhar só os dados lentos que não mudam e montar um `Stock` novo com eles, como o exemplo faz com `products`.

## Compartilhar fixtures com conftest.py

Crie `conftest.py` ao lado dos dois arquivos de teste e mova a fixture para ele:

```python
# practice/m03/conftest/solution/conftest.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
```

`test_add.py` fica só com o que usa, e `test_remove_all.py` não muda:

```python
# practice/m03/conftest/solution/test_add.py
import pytest

from stockroom.rules import Product


def test_add_rejects_a_repeated_sku(stock):
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))
```

```text
$ python practice/check.py m03/conftest --solution
Tests that pass on the correct code: 2
caught  add-replaces-product: adding a repeated SKU replaces the product
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

O erro era "fixture 'stock' not found": uma fixture dentro de `test_add.py` não existe para outro arquivo.

Sem `low/conftest.py`, `test_low.py` receberia o `stock` da pasta acima, com 10 cabos. Ele falharia, porque `to_restock()` devolveria uma lista vazia em vez de `["CAB-001"]`.

## Arquivos temporários com tmp_path

```python
# practice/m03/tmp-path/solution/test_storage.py
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save

MOUSE = Product("MOU-001", "Ratón óptico", quantity=8, reorder_point=5)


def test_load_returns_what_was_saved(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([MOUSE]), path)
    assert load(path).products() == [MOUSE]


def test_accents_are_readable_in_the_file(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([MOUSE]), path)
    assert "Ratón óptico" in path.read_text(encoding="utf-8")
```

```text
$ python practice/check.py m03/tmp-path --solution
Tests that pass on the correct code: 2
caught  save-escapes-accents: save writes accented letters as codes
caught  save-loses-reorder-point: save always writes 0 as the reorder point
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Comparar `products()` com a lista completa inclui o ponto de reposição e qualquer campo acrescentado no futuro. Quanto aos acentos, `load` transforma os códigos em letras de novo: o estoque volta correto, embora o arquivo esteja difícil de ler. Só um teste que lê o texto do arquivo vê a diferença.

## Fábricas de dados

```python
# practice/m03/data-factories/solution/test_products.py
from stockroom.forecast import days_left
from stockroom.rules import Product, needs_restock


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


def test_product_at_its_reorder_point_needs_restock():
    assert needs_restock(make_product(quantity=4, reorder_point=4)) is True


def test_days_left_can_end_in_half_a_day():
    assert days_left(make_product(quantity=7), 2) == 3.5
```

```text
$ python practice/check.py m03/data-factories --solution
Tests that pass on the correct code: 2
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  days-left-rounds: days_left drops the fraction of a day
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

O primeiro teste usava 3 unidades, 10 menos 7, uma abaixo do ponto de reposição, onde `<` e `<=` concordam. O segundo usava 10 unidades e uso diário de 2, o que dá exatamente 5 dias, então descartar a fração não mudava nada.

Outros valores também servem, como `quantity=5, reorder_point=5`, ou 9 unidades com uso diário de 2, que dá 4,5. Uma boa resposta tem os valores decisivos escritos no teste. `needs_restock(remove(make_product(), 6))` também encontra o defeito, mas quem lê precisa abrir a fábrica para descobrir que 4 é o ponto de reposição.

## Fixtures parametrizadas

```python
# from practice/m03/parametrized-fixtures/solution/test_refusal.py
@pytest.fixture(params=["new", "after_refusal"])
def stock(request):
    stock = make_stock()
    if request.param == "after_refusal":
        with pytest.raises(InsufficientStock):
            stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    return stock
```

```text
$ python practice/check.py m03/parametrized-fixtures --solution
Tests that pass on the correct code: 4
caught  remove-ignores-amount: remove always takes one unit
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Quem encontra o defeito é `test_all_the_cables_can_leave[after_refusal]`. Com o defeito, o pedido recusado já tinha levado 2 cabos, então restam só 8 e não é possível retirar 10. O mesmo teste com `[new]` passa, porque o estoque nunca recusou nada. `test_only_the_mouse_needs_restock` passa nos dois contextos: 8 cabos ainda estão acima do ponto de reposição.

## Isolamento e ordem dos testes

As duas coisas compartilhadas são o `stock` com escopo `module` e o dicionário `ORDER`, que o segundo teste muda:

```python
# practice/m03/isolation-and-order/solution/test_orders.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove_all_takes_the_units(stock):
    stock.remove_all({"CAB-001": 2, "MOU-001": 1})
    assert stock.get("CAB-001").quantity == 8


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10
```

```text
$ python practice/check.py m03/isolation-and-order --solution
Tests that pass on the correct code: 2
caught  remove-ignores-amount: remove always takes one unit
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

O pedido recusado agora parte de 10 cabos, e não dos 8 que o outro teste deixava, e esse é o número que muda.

Corrigir só o escopo não basta, porque `ORDER` continuaria com 4 mouses depois do pedido recusado. Na ordem inversa, o outro teste pediria então 4 dos 3 mouses e seria recusado. Uma boa resposta aponta os dois e não depende de fazer uma cópia nem de limpar no fim de um teste.

[Voltar ao guia](../../../docs/localized/README.pt-BR.md)
