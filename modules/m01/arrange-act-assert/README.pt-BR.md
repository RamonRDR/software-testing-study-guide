# Preparar, agir, verificar

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar a preparação, a ação e a verificação de um teste

## Pré-requisitos

[assert e o relatório de falha](../assert-and-introspection/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

A maioria dos testes tem três partes, e uma linha em branco entre elas deixa cada uma visível:

- **Preparar** (em inglês, "arrange"): criar os dados de que a regra precisa.
- **Agir** ("act"): fazer a única coisa que está sendo testada.
- **Verificar** ("assert"): comparar o resultado com o valor esperado.

A parte do meio é a que mais ajuda. Se um teste tem duas ações, o primeiro `assert` que falha o interrompe, e você não fica sabendo nada sobre a segunda ação. Com uma ação por teste, cada regra dá a sua própria resposta.

Um teste pode ter várias linhas de `assert`, desde que todas confiram o resultado da mesma ação. E uma regra curta continua cabendo em uma linha, como em `assert remove(cable, 3).quantity == 7`: as três partes estão ali, só que mais juntas.

## Exemplos

`Stock` guarda vários produtos e, ao contrário das funções das regras, altera o próprio objeto. O primeiro teste abaixo tem duas ações. Os outros dois têm uma ação cada. Todas as expectativas têm uma unidade a mais de propósito:

```python
# practice/m01/arrange-act-assert/example/test_two_actions.py
from stockroom.rules import Product
from stockroom.stock import Stock

# Every expectation is one unit too high on purpose.


def make_stock():
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_and_remove():
    stock = make_stock()
    stock.receive("CAB-001", 5)
    cable = stock.get("CAB-001")
    assert cable.quantity == 16
    stock.remove("CAB-001", 3)
    cable = stock.get("CAB-001")
    assert cable.quantity == 13


def test_receive_adds_units():
    stock = make_stock()

    stock.receive("CAB-001", 5)

    cable = stock.get("CAB-001")
    assert cable.quantity == 16


def test_remove_takes_units():
    stock = make_stock()

    stock.remove("CAB-001", 3)

    cable = stock.get("CAB-001")
    assert cable.quantity == 8
```

```bash
python -m pytest -q --tb=short practice/m01/arrange-act-assert/example
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m01/arrange-act-assert/example
FFF                                                                      [100%]
=================================== FAILURES ===================================
___________________________ test_receive_and_remove ____________________________
practice/m01/arrange-act-assert/example/test_two_actions.py:16: in test_receive_and_remove
    assert cable.quantity == 16
E   AssertionError: assert 15 == 16
E    +  where 15 = Product(sku='CAB-001', name='USB cable', quantity=15, reorder_point=4).quantity
___________________________ test_receive_adds_units ____________________________
practice/m01/arrange-act-assert/example/test_two_actions.py:28: in test_receive_adds_units
    assert cable.quantity == 16
E   AssertionError: assert 15 == 16
E    +  where 15 = Product(sku='CAB-001', name='USB cable', quantity=15, reorder_point=4).quantity
___________________________ test_remove_takes_units ____________________________
practice/m01/arrange-act-assert/example/test_two_actions.py:37: in test_remove_takes_units
    assert cable.quantity == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
=========================== short test summary info ============================
FAILED practice/m01/arrange-act-assert/example/test_two_actions.py::test_receive_and_remove
FAILED practice/m01/arrange-act-assert/example/test_two_actions.py::test_receive_adds_units
FAILED practice/m01/arrange-act-assert/example/test_two_actions.py::test_remove_takes_units
3 failed in 0.03s
```

`test_receive_and_remove` parou no 16. A última linha dele espera 13, que também está errado, mas nunca foi executada, e o relatório não fala dela. Os dois testes separados falharam um a um, e cada nome diz qual operação você deve olhar.

## Erros comuns

Conferir antes da ação e não depois dela: o teste só confirma a preparação. Acrescentar "mais uma verificação" a um teste que já existe, com uma ação nova. Calcular o valor esperado com o código testado: escreva o número que vem da regra. Colocar comentários como `# Arrange` em todo teste: as linhas em branco bastam.

## Segurança

Crie o `Stock` dentro de cada teste, ou em uma função auxiliar que devolve um novo. Um `Stock` compartilhado pelo arquivo inteiro levaria as mudanças de um teste para o seguinte.

## Atividade guiada

`remove_all` tira unidades de vários produtos de uma vez. Este teste chama a função e passa, mas não encontra nenhum defeito:

```python
# practice/m01/arrange-act-assert/start/test_remove_all.py
from stockroom.rules import Product
from stockroom.stock import Stock


def test_remove_all_takes_from_each_product():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
    assert stock.get("CAB-001").quantity == 10
    assert stock.get("MOU-001").quantity == 3
    stock.remove_all({"CAB-001": 4, "MOU-001": 2})
```

Marque onde começa cada uma das três partes. Qual delas está no lugar errado? Corrija o teste em `practice/m01/arrange-act-assert/start`, calcule você mesmo as quantidades esperadas e execute o verificador:

```bash
python practice/check.py m01/arrange-act-assert
```

Um dos defeitos só muda o primeiro produto. Do que o seu teste precisa para encontrá-lo? Compare com a [resposta](../answers/README.pt-BR.md#preparar-agir-verificar).

## Resumo

Prepare, faça uma única coisa, verifique o resultado dela. Com uma ação por teste, uma falha aponta para uma regra e não esconde outra.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: assert e o relatório de falha](../assert-and-introspection/README.pt-BR.md) · [Próxima: Nomes que explicam o comportamento](../test-names/README.pt-BR.md)
