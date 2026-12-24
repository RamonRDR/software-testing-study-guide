# Risk-Based Suite Review: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

Esta é uma boa resposta, não a única. A sua pode ser diferente, se cada decisão tiver um motivo que venha dos fatos.

**Revisão dos testes**

| Teste | O que protege | Decisão |
|---|---|---|
| `test_shelf_label`, 4 casos | A etiqueta comum da prateleira. Os quatro nomes são o mesmo tipo de entrada | Unir em um caso |
| `test_box_label` | As unidades na etiqueta de uma caixa | Manter |
| `test_paid_order_ships`, 6 casos | Um pedido pago longe do limite. A maior quantidade é 6, com 10 em estoque | Unir em um caso, no limite |
| `test_unpaid_order_is_held` | Nada sai sem pagamento | Manter |
| `test_large_order_is_rejected` | Um pedido muito acima do estoque | Alterar para 11, a primeira quantidade que não cabe |
| `test_remove` | As unidades que saem, mas lê `_products`, que é interno | Alterar para usar `get` |
| `test_remove_calls_the_rule` | Que uma função chama outra. Passa mesmo se o resultado estiver errado | Apagar |
| `test_refused_order_changes_nothing` | Um pedido recusado, só em memória | Manter, e executar também no banco |

**Tabela de riscos**

| O que pode dar errado | Impacto | Probabilidade | Decisão |
|---|---|---|---|
| Um pedido recusado tira unidades de alguns produtos no banco | Alto: o estoque fica errado por semanas | Alta: aconteceu duas vezes no mês passado | Primeiro, teste de integração com SQLite |
| O pedido ao fornecedor tem uma caixa a menos | Alto: a embalagem fica parada por dias | Alta: o código é novo | Primeiro, teste unitário no limite de uma caixa cheia |
| Um pedido sem pagamento é enviado, ou as últimas unidades são recusadas | Alto: dinheiro perdido, e ninguém percebe uma venda perdida | Baixa: dois anos sem mudanças | Segundo. Os testes unitários custam pouco |
| O novo `stock.py` muda um resultado | Médio: as pessoas veem o tablet e contam à mão | Alta: está mudando nesta semana | Segundo. Os mesmos testes valem para os dois estoques |
| Uma etiqueta errada | Baixo: vista na hora | Baixa: código antigo | Um caso para cada tipo de etiqueta |
| Uma previsão errada | Baixo: ninguém decide com ela | Baixa: nada sugere uma mudança | Sem teste. Olhar de novo se alguém começar a usá-la |

**Estratégia**

"Testamos primeiro o que pode dar errado sem que ninguém veja. São os pedidos com vários produtos no banco de dados real e o número de caixas que pedimos ao fornecedor. O banco é testado com SQLite, porque a falha do mês passado estava no modo de salvar as mudanças. As regras são testadas sozinhas, nos valores em que a resposta muda.

A suíte tem 11 casos e é executada em menos de um segundo. Retiramos nove casos que repetiam outros ou não podiam encontrar um resultado errado, e acrescentamos quatro onde uma falha custa mais.

Aceitamos três riscos. A previsão não tem teste. As marcas das etiquetas para estoque baixo e vazio não têm teste, e quem está na prateleira vai notar um erro. Os pedidos que esperam a reposição não têm teste, porque a loja não informou que os usa. Se isso estiver errado, por favor, avisem-nos.

A suíte verde não diz que a loja não tem defeitos. Olhamos de novo para esta tabela em três meses, ou antes, se um risco aceito acontecer."

**A suíte**

```python
# practice/m09/risk-based-suite-review/solution/test_labels.py
from stockroom.labels import label
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_shelf_label():
    assert label(CABLE) == "001 USB CABLE"


def test_box_label_has_the_units():
    assert label(CABLE, f=1) == "001 USB CABLE x10"
```

```python
# practice/m09/risk-based-suite-review/solution/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "decision"), [
    pytest.param(10, True, "ship", id="paid, all the units"),
    pytest.param(10, False, "hold", id="unpaid"),
    pytest.param(11, True, "reject", id="one unit too many"),
])
def test_decision(amount, paid, decision):
    assert decide_order(CABLE, amount, paid=paid, backorder_allowed=False) == decision
```

```python
# practice/m09/risk-based-suite-review/solution/test_stock.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


@pytest.fixture(params=["memory", "sqlite"])
def stock(request):
    if request.param == "memory":
        yield Stock([CABLE, MOUSE])
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            stock = SqliteStock(connection)
            stock.add(CABLE)
            stock.add(MOUSE)
            yield stock


def test_remove_takes_the_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.products() == [CABLE, MOUSE]
```

```python
# practice/m09/risk-based-suite-review/solution/test_purchasing.py
import pytest

from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product


@pytest.mark.parametrize(("target", "boxes"), [
    pytest.param(22, 2, id="exactly two full boxes"),
    pytest.param(23, 3, id="one unit more"),
])
def test_boxes_reach_the_target(target, boxes):
    cable = Product("CAB-001", "USB cable", quantity=2, reorder_point=4)
    assert boxes_to_order(cable, target=target, box=10) == boxes
```

## Resultado esperado

```text
$ python practice/check.py m09/risk-based-suite-review --solution
Acceptance tests that pass on your code: 5
Tests that pass on the correct code: 11
caught  database-saves-before-failing: a failed remove_all keeps the changes made before the error
caught  boxes-round-down: the order leaves out the last box when it is not full
caught  decision-ignores-payment: an unpaid order ships
caught  decision-refuses-last-unit: an order for the whole stock does not ship
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 5 of 5
This does not prove that the suite is complete.
```

São 11 casos onde havia 16. `code/stock.py` não mudou.

## Decisões

**A suíte inicial era grande no lugar errado.** Dez dos seus 16 casos eram etiquetas da prateleira e pedidos pagos de 1 a 6 unidades. Com eles, `decide_order` parecia a função mais protegida, e mesmo assim um pedido das 10 unidades em estoque podia ser recusado sem nenhum teste vermelho.

**Os testes frágeis estavam errados, não a refatoração.** Ninguém prometeu que um `Stock` tem um atributo `_products`, nem que ele chama `rules.remove` pelo módulo. As docstrings prometem o que sai. Com testes sobre isso, a refatoração não mexe na suíte, e a suíte pode dizer algo sobre a refatoração.

**Um só conjunto de testes para os dois estoques.** A tabela pedia um teste do banco e cuidado com o novo `stock.py`. A fixture com dois parâmetros dá as duas coisas e custa só dois casos a mais. Ela usa o SQLite em memória: o fato trata de desfazer mudanças, e isso não precisa de um arquivo.

**Dois casos para as caixas.** Um número exato de caixas e uma unidade a mais são os dois lados do limite. Uma caixa a mais custa pouco, mas o primeiro caso sai quase de graça e mantém o par legível.

**Recusado: um teste para cada função, para que nenhum arquivo fique sem teste.** Isso distribui os 12 casos por igual, e o risco não está distribuído por igual.

**Recusado: manter `test_remove_calls_the_rule` "por garantia".** Com as unidades erradas, ele continua verde. Com uma refatoração correta, fica vermelho. Dá a resposta errada nas duas situações.

## Extensões

1. Um bom lugar é `Stock.receive` e `SqliteStock.receive`: as entregas também mudam a quantidade, e nenhum caso as testa. Outro é um produto acima do ponto de reposição, que deve pedir 0 caixas. Você mudaria de ideia com um fato, por exemplo, que os clientes agora esperam a reposição. Então os dois casos vão para `backorder`.
2. Com `--cov=stockroom.orders --cov-branch`, o relatório dá 100% para `orders.py`. Mesmo assim, a suíte inicial não percebe que um pedido das últimas unidades é recusado, e nenhum teste recebe `backorder`. A escolha entre `backorder` e `reject` está em uma só linha, então executar uma delas já conta como coberto. Uma meta de cobertura diria que esse arquivo está pronto. Ela também levaria a equipe a escrever testes para as etiquetas e a previsão, onde faltam linhas e pouco se perde. A cobertura é útil para perguntar o que ninguém executa, e a tabela diz se isso importa.
3. A linha das caixas perde o motivo se o fornecedor deixar de vender caixas: o teste sai quando a função sair, e não antes. A linha das etiquetas sobe. Uma pessoa percebia na hora uma etiqueta errada, mas um leitor automático pode lê-la e continuar, então o impacto passa a ser alto até você descobrir o que ele faz. A estratégia é escrita com os fatos de um dia, e é por isso que ela tem uma data para a próxima revisão.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
