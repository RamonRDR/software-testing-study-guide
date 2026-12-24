# Respostas do M02

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respostas das atividades guiadas do M02. Tente cada atividade antes. Quando a pergunta é aberta, o texto diz o que uma boa resposta precisa ter.

## Da regra aos casos de teste

A frase tem duas partes, "os SKUs que precisam de reposição" e "em ordem". A primeira também tem uma resposta quando nenhum produto se encaixa:

| Parte da regra | Entradas | Resultado esperado |
|---|---|---|
| Só os que precisam de reposição | Um mouse com estoque baixo e um cabo com estoque cheio | `["MOU-001"]` |
| Em ordem | Um mouse com estoque baixo e depois um teclado com estoque baixo | `["KEY-001", "MOU-001"]` |
| Nenhum precisa de reposição | Um cabo com estoque cheio | `[]` |

```python
# practice/m02/from-rule-to-cases/solution/test_to_restock.py
from stockroom.rules import Product
from stockroom.stock import Stock

LOW_MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
LOW_KEYBOARD = Product("KEY-001", "Keyboard", quantity=1, reorder_point=2)
FULL_CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_only_products_that_need_restock_are_listed():
    assert Stock([LOW_MOUSE, FULL_CABLE]).to_restock() == ["MOU-001"]


def test_the_list_is_in_sku_order():
    assert Stock([LOW_MOUSE, LOW_KEYBOARD]).to_restock() == ["KEY-001", "MOU-001"]


def test_the_list_is_empty_when_nothing_needs_restock():
    assert Stock([FULL_CABLE]).to_restock() == []
```

```text
$ python practice/check.py m02/from-rule-to-cases --solution
Tests that pass on the correct code: 3
caught  restock-always: every product needs restock
caught  m02-restock-list-out-of-order: products are listed in the order they were added
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Um estoque com um único produto nunca consegue verificar a ordem, e um estoque só com produtos com estoque baixo não mostra que os outros ficam de fora. No segundo teste, o mouse entra primeiro de propósito: se os produtos já estivessem em ordem, o defeito não apareceria.

O terceiro caso não está escrito na frase. A lista vazia é a leitura natural, mas em um projeto real é uma boa pergunta a fazer. Uma boa resposta tem uma linha para cada parte e valores concretos em cada linha.

## Partições de equivalência

Os três testes estão no mesmo grupo: um número positivo que divide o estoque exatamente. A lista completa:

| Grupo | Resultado esperado | Caso escolhido |
|---|---|---|
| Positivo, número inteiro de dias | 2 | 5 |
| Positivo, fração de dia | 2.5 | 4 |
| Zero ou menos | `ValueError` | -1 |
| Não é um número | `TypeError` | `"2"` |

```python
# practice/m02/equivalence-partitions/solution/test_days_left.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_whole_number_of_days():
    assert days_left(CABLE, 5) == 2


def test_fraction_of_a_day():
    assert days_left(CABLE, 4) == 2.5


def test_daily_use_that_is_not_positive_is_refused():
    with pytest.raises(ValueError, match="daily_use must be greater than 0"):
        days_left(CABLE, -1)


def test_daily_use_that_is_not_a_number_is_refused():
    with pytest.raises(TypeError, match="daily_use must be a number"):
        days_left(CABLE, "2")
```

```text
$ python practice/check.py m02/equivalence-partitions --solution
Tests that pass on the correct code: 4
caught  days-left-rounds: days_left drops the fraction of a day
caught  m02-days-left-accepts-any-number: daily_use may be zero or negative
caught  m02-days-left-converts-text: daily_use that is not a number is converted
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

O segundo grupo aparece quando você olha para os resultados. Todos os números positivos parecem iguais como entrada, mas só alguns dão uma fração, e só esses percebem que a fração foi descartada. Qualquer outro valor do mesmo grupo também é uma boa escolha. A comparação exata com 2.5 é segura porque 2.5 tem uma forma binária exata; para um resultado como 10 / 3, use `pytest.approx`.

## Valores-limite

Os limites ficam entre 0 e 1, o menor pedido, e entre 6 e 7, o estoque:

```python
# practice/m02/boundary-values/solution/test_order_amount.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

MOUSE = Product("MOU-001", "Mouse", quantity=6, reorder_point=2)


def decide(amount):
    return decide_order(MOUSE, amount, paid=True, backorder_allowed=False)


def test_an_order_for_zero_units_is_refused():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        decide(0)


def test_an_order_for_one_unit_ships():
    assert decide(1) == "ship"


def test_an_order_for_the_whole_stock_ships():
    assert decide(6) == "ship"


def test_an_order_for_one_unit_above_the_stock_is_rejected():
    assert decide(7) == "reject"
```

```text
$ python practice/check.py m02/boundary-values --solution
Tests that pass on the correct code: 4
caught  m02-below-minimum-is-accepted: one less than the smallest valid number is accepted
caught  m02-minimum-is-refused: the smallest valid number is refused
caught  decision-refuses-last-unit: an order for the whole stock does not ship
caught  m02-order-ships-one-too-many: an order for one unit above the stock ships
Planted defects caught: 4 of 4
This does not prove that the suite is complete.
```

| Defeito | Teste que o encontra |
|---|---|
| Um a menos que o menor número é aceito | 0 unidades |
| O menor número válido é recusado | 1 unidade |
| Um pedido do estoque inteiro não é enviado | 6 unidades |
| Um pedido de uma unidade acima do estoque é enviado | 7 unidades |

Cada defeito move um limite em uma unidade, em uma direção, e só um dos quatro testes percebe. Por isso são necessários dois testes para cada limite, e não um. Os valores originais, 3 e 20, estão longe dos dois. Se você também os manteve, tudo bem, mas eles não encontram nenhum destes defeitos.

## Testes parametrizados

Duas funções têm o mesmo nome, `test_fraction_of_a_day`. Em Python, a segunda definição substitui a primeira, então o caso com 4 unidades por dia nunca é executado. Nada falha: o único sinal é "2 passed" em um arquivo com três funções. O caso perdido é o único que encontra uma fração descartada, porque 10 / 5 e 10 / 0.5 são números inteiros.

```python
# practice/m02/parametrization/solution/test_days_left.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("daily_use", "days"), [
    pytest.param(5, 2, id="whole days"),
    pytest.param(4, 2.5, id="fraction of a day"),
    pytest.param(0.5, 20, id="less than one unit a day"),
])
def test_days_left(daily_use, days):
    assert days_left(CABLE, daily_use) == days
```

```text
$ python -m pytest --collect-only -q practice/m02/parametrization/solution
practice/m02/parametrization/solution/test_days_left.py::test_days_left[whole days]
practice/m02/parametrization/solution/test_days_left.py::test_days_left[fraction of a day]
practice/m02/parametrization/solution/test_days_left.py::test_days_left[less than one unit a day]

3 tests collected in 0.01s
```

```text
$ python practice/check.py m02/parametrization --solution
Tests that pass on the correct code: 3
caught  days-left-rounds: days_left drops the fraction of a day
Planted defects caught: 1 of 1
This does not prove that the suite is complete.
```

Em um teste parametrizado, os casos não têm nomes de função para repetir, e cada um aparece na lista. Outros IDs servem se disserem por que o caso existe. "4" ou "case 2" não basta.

## Tabelas de decisão

A suíte nunca vê `"reject"`. Essa decisão exige duas mudanças a partir do pedido inicial, falta de estoque e não poder esperar, e a suíte faz só uma de cada vez. É também por isso que ela não encontra o defeito que faz todo pedido sem estoque esperar.

```python
# practice/m02/decision-tables/solution/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "decision"), [
    pytest.param(10, True, True, "ship", id="enough, paid, backorder"),
    pytest.param(10, True, False, "ship", id="enough, paid, no backorder"),
    pytest.param(10, False, True, "hold", id="enough, unpaid, backorder"),
    pytest.param(10, False, False, "hold", id="enough, unpaid, no backorder"),
    pytest.param(11, True, True, "backorder", id="short, paid, backorder"),
    pytest.param(11, False, True, "backorder", id="short, unpaid, backorder"),
    pytest.param(11, True, False, "reject", id="short, paid, no backorder"),
    pytest.param(11, False, False, "reject", id="short, unpaid, no backorder"),
])
def test_decision(amount, paid, backorder_allowed, decision):
    assert decide_order(CABLE, amount, paid=paid,
                        backorder_allowed=backorder_allowed) == decision
```

```text
$ python practice/check.py m02/decision-tables --solution
Tests that pass on the correct code: 8
caught  decision-ignores-payment: an unpaid order ships
caught  decision-ignores-backorder: every order without stock waits as a backorder
caught  m02-backorder-needs-payment: an unpaid order without stock is rejected
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

A linha "short, unpaid, backorder" encontra o defeito que exige pagamento. É a única com um pedido não pago que pode esperar e para o qual falta estoque. Na tabela de quatro linhas, ela estava escondida atrás do hífen.

As oito linhas eram necessárias? Aqui elas são baratas, e cada hífen da tabela curta é uma afirmação que alguém poderia quebrar. Com mais condições, seria razoável testar os dois valores só atrás dos hifens em que um erro custa caro. Uma boa resposta diz quais linhas ficaram de fora e por quê.

## Entradas inválidas e casos negativos

`Product` verifica o SKU primeiro e para ali. O nome, a quantidade e o ponto de reposição nunca são alcançados. Com um SKU válido, o erro vem do nome, e também é um `ValueError`:

```pycon
>>> from stockroom.rules import Product
>>> Product("cab-001", "   ", quantity=-1, reorder_point=-1)
Traceback (most recent call last):
  ...
ValueError: sku must look like ABC-123
>>> Product("CAB-001", "   ", quantity=-1, reorder_point=-1)
Traceback (most recent call last):
  ...
ValueError: name must not be empty
```

Por isso, se a verificação do SKU some, a seguinte ocupa o lugar dela, e o teste não percebe.

```python
# practice/m02/negative-cases/solution/test_product.py
import pytest

from stockroom.rules import Product


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


@pytest.mark.parametrize(("changes", "message"), [
    pytest.param({"sku": "cab-001"}, "sku must look like ABC-123", id="lowercase sku"),
    pytest.param({"name": "   "}, "name must not be empty", id="name with only spaces"),
    pytest.param({"quantity": -1}, "quantity must be at least 0", id="negative quantity"),
    pytest.param({"reorder_point": -1}, "reorder_point must be at least 0",
                 id="negative reorder point"),
])
def test_one_invalid_field_is_refused(changes, message):
    with pytest.raises(ValueError, match=message):
        make_product(**changes)


def test_the_valid_product_is_accepted():
    assert make_product().sku == "CAB-001"
```

```text
$ python practice/check.py m02/negative-cases --solution
Tests that pass on the correct code: 5
caught  m02-sku-accepts-lowercase: a SKU with lowercase letters is accepted
caught  m02-name-accepts-spaces: a name with only spaces is accepted
caught  m02-quantity-accepts-negatives: a negative quantity is accepted
caught  m02-reorder-point-accepts-negatives: a negative reorder point is accepted
Planted defects caught: 4 of 4
This does not prove that the suite is complete.
```

`make_product` parte de valores válidos e muda só o que o caso indica, então cada caso tem um único problema. A mensagem importa aqui porque os quatro problemas geram o mesmo tipo. Quatro testes separados são tão bons quanto um teste parametrizado.

O último teste protege os outros. Se `make_product` tivesse um valor inválido por engano, ou se `Product` recusasse tudo, ele falharia.

## Estado depois de uma falha

Não. No teste original, o mouse vem primeiro e é ele que falha, então o defeito para antes de mudar qualquer coisa. Havia dois problemas: o teste não olhava o estado, e as entradas dele não conseguiriam mudá-lo.

```python
# practice/m02/state-after-failure/solution/test_remove_all.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock, UnknownProduct


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.mark.parametrize(("amounts", "error"), [
    pytest.param({"CAB-001": 1, "MOU-001": 4}, InsufficientStock, id="second is short"),
    pytest.param({"CAB-001": 1, "KEY-001": 1}, UnknownProduct, id="second is unknown"),
])
def test_a_refused_remove_all_changes_no_product(amounts, error):
    stock = make_stock()
    before = stock.products()

    with pytest.raises(error):
        stock.remove_all(amounts)

    assert stock.products() == before
```

```text
$ python practice/check.py m02/state-after-failure --solution
Tests that pass on the correct code: 2
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
Planted defects caught: 1 of 1
This does not prove that the suite is complete.
```

O cabo, que é válido, agora vem antes do produto que falha. Com o defeito, o cabo termina com 9 unidades em vez de 10. O mouse continuaria com 3, então verificar só o produto que falhou não encontraria o defeito.

`before` guarda a lista que `stock.products()` devolveu. Comparar com um dicionário de quantidades escrito à mão é igualmente bom. Uma boa resposta tem o produto válido primeiro, a verificação fora do bloco `with` e o estoque inteiro na comparação.

## Invariantes e raciocínio por propriedades

O menor estoque inicial válido é 0, e a menor quantidade recebida válida é 1:

```python
# practice/m02/invariants-and-properties/solution/test_round_trip.py
from stockroom.rules import Product, receive, remove


def test_receive_then_remove_gives_the_same_product():
    for quantity in range(0, 21):
        for amount in range(1, 21):
            cable = Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)
            back = remove(receive(cable, amount), amount)
            assert back == cable, f"{quantity} in stock, {amount} received"


def test_receive_adds_the_exact_amount():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(cable, 5).quantity == 15
```

```text
$ python practice/check.py m02/invariants-and-properties --solution
Tests that pass on the correct code: 2
caught  receive-ignores-amount: receive always adds one unit
caught  remove-ignores-amount: remove always takes one unit
caught  remove-rejects-last-unit: remove refuses to empty the stock
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Os laços verificam 21 × 20 = 420 casos. O defeito que se recusa a esvaziar o estoque aparece só quando o estoque inicial é 0, porque só então a retirada leva tudo:

```text
$ python practice/check.py m02/invariants-and-properties --solution --show remove-rejects-last-unit
F.                                                                       [100%]
=================================== FAILURES ===================================
_______________ test_receive_then_remove_gives_the_same_product ________________
suite/test_round_trip.py:9: in test_receive_then_remove_gives_the_same_product
    back = remove(receive(cable, amount), amount)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
stockroom/rules.py:53: in remove
    raise InsufficientStock(
E   stockroom.rules.InsufficientStock: CAB-001 has 1 units, cannot remove 1
=========================== short test summary info ============================
FAILED suite/test_round_trip.py::test_receive_then_remove_gives_the_same_product
1 failed, 1 passed in 0.02s
```

Um laço que começa em 1 não o encontraria, por maiores que fossem os números. Mais casos não substituem os limites.

A ida e volta nunca vê um defeito que se desfaz na volta. Se `receive` e `remove` usassem 1 no lugar da quantidade, o produto voltaria igual. Por isso a solução também mantém um exemplo com resultado exato, 10 mais 5 são 15. O verificador não o exige, mas uma boa resposta explica por que ele está ali.

[Voltar ao guia](../../../docs/localized/README.pt-BR.md)
