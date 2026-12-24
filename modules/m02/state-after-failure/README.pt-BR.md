# Estado depois de uma falha

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Verificar que uma operação recusada não altera os dados

## Pré-requisitos

[Entradas inválidas e casos negativos](../negative-cases/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

O estado são os dados que o código guarda entre uma chamada e outra. As funções de `rules.py` não têm estado, porque devolvem produtos novos. Um `Stock` tem: ele muda no próprio lugar.

Quando uma operação assim recusa algo, há duas perguntas. Ela deu o erro certo? E os dados continuam como estavam antes? Um teste que para no erro responde só à primeira. O defeito que sobra é um dos piores de descobrir depois: a pessoa vê um erro, acredita que nada aconteceu, e o estoque já está errado.

O teste tem quatro passos: preparar os dados, guardar uma cópia do estado, tentar a operação que precisa falhar e comparar o estado com a cópia.

## Exemplos

`add` recusa um SKU repetido. O primeiro produto precisa continuar como estava:

```python
# practice/m02/state-after-failure/example/test_add.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


def test_a_refused_product_does_not_replace_the_first_one():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    stock = Stock([cable])

    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))

    assert stock.products() == [cable]
```

A última linha fica fora do bloco `with`. Dentro dele, nada depois da chamada que gera o erro seria executado. Aqui o estado tem um só produto, então `[cable]` é a cópia.

O segundo comando mostra para que serve a última linha. Ele planta um defeito: `add` substitui o produto e só depois gera o erro. A suíte do próprio projeto tem um teste parecido:

```bash
python -m pytest -q practice/m02/state-after-failure/example
python practice/check.py tests/test_stock.py --show m02-add-changes-before-failing
```

## Resultados esperados

```text
$ python -m pytest -q practice/m02/state-after-failure/example
.                                                                        [100%]
1 passed in 0.01s
```

```text
$ python practice/check.py tests/test_stock.py --show m02-add-changes-before-failing
.F.........                                                              [100%]
=================================== FAILURES ===================================
_______________________ test_add_rejects_a_repeated_sku ________________________
suite/test_stock.py:26: in test_add_rejects_a_repeated_sku
    assert stock.get("CAB-001").name == "USB cable"
E   AssertionError: assert 'Another cable' == 'USB cable'
E     
E     - USB cable
E     + Another cable
=========================== short test summary info ============================
FAILED suite/test_stock.py::test_add_rejects_a_repeated_sku - AssertionError:...
1 failed, 10 passed in 0.03s
```

O erro foi o certo, com a mensagem certa, e essa parte do teste passou. A falha está na linha seguinte: o estoque agora tem "Another cable". Sem essa linha, o teste passaria com o defeito.

## Erros comuns

Verificar só o erro. Verificar só o produto que falhou: olhe o estado inteiro, porque o estrago costuma estar em outro. Guardar `before = stock`: é o mesmo objeto com outro nome, e a comparação é sempre verdadeira. Guarde `stock.products()`, que devolve uma lista nova, com produtos que não podem ser alterados.

## Segurança

Depois que uma operação real falha no meio, não a repita antes de conferir os dados: a parte que funcionou pode ser feita duas vezes.

## Atividade guiada

`remove_all` retira unidades de vários produtos, e o texto dela promete todos ou nenhum:

```python
# from stockroom/stock.py
    def remove_all(self, amounts):
        """Take units from several products, all of them or none.

        amounts maps each SKU to the units to take.
        """
        changed = {sku: rules.remove(self.get(sku), amount)
                   for sku, amount in amounts.items()}
        self._products.update(changed)
```

A pasta start testa um pedido que precisa ser recusado:

```python
# practice/m02/state-after-failure/start/test_remove_all.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove_all_refuses_more_than_the_stock():
    stock = make_stock()
    with pytest.raises(InsufficientStock, match="MOU-001 has 3 units, cannot remove 4"):
        stock.remove_all({"MOU-001": 4, "CAB-001": 1})
```

O defeito plantado retira as unidades de um produto por vez e para no primeiro problema. Os produtos são processados na ordem em que o dicionário foi escrito. Com as quantidades deste teste, o estado mudaria antes do erro?

Em `practice/m02/state-after-failure/start/test_remove_all.py`, faça a suíte encontrar o defeito. Inclua um pedido com um produto que não está no estoque, que gera `UnknownProduct`, também de `stockroom.stock`. Depois execute:

```bash
python practice/check.py m02/state-after-failure
```

Compare com a [resposta](../answers/README.pt-BR.md#estado-depois-de-uma-falha).

## Resumo

Uma recusa tem dois resultados: o erro e os dados intactos. Guarde uma cópia do estado, faça a operação falhar depois de uma parte que funcionaria, e compare tudo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Entradas inválidas e casos negativos](../negative-cases/README.pt-BR.md) · [Próxima: Invariantes e raciocínio por propriedades](../invariants-and-properties/README.pt-BR.md)
