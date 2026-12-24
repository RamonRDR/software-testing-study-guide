# Comparar números e coleções

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher uma comparação exata, aproximada ou sem ordem adequada à regra

## Pré-requisitos

[Testar exceções](../testing-exceptions/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

`==` é a comparação certa para a maioria dos testes. Dois casos pedem uma decisão antes.

**Números com fração.** O computador guarda a maior parte deles como uma aproximação, então um cálculo correto pode diferir nos últimos dígitos:

```pycon
>>> 0.1 + 0.2 == 0.3
False
>>> 0.1 + 0.2
0.30000000000000004
```

`pytest.approx` compara com uma tolerância, a maior diferença que você aceita. Sem outros valores, ela é um milionésimo do número esperado. Números inteiros, como uma quantidade, não precisam disso.

**Coleções.** Pergunte se a ordem faz parte da regra. Se faz, compare listas. Se não faz, compare em uma forma sem ordem, como um dicionário, para que o teste não falhe por algo que ninguém prometeu.

Uma comparação frouxa demais é pior do que uma rígida demais. A rígida falha, e você olha para ela. A frouxa passa e esconde o defeito.

## Exemplos

`days_left` divide a quantidade pelo uso diário. `products()` promete a ordem dos SKUs. No último teste, só importa a quantidade de cada produto:

```python
# practice/m01/comparing-values/example/test_compare.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product
from stockroom.stock import Stock

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def test_days_left_keeps_the_fraction():
    assert days_left(CABLE, 3) == pytest.approx(3.33, abs=0.01)


def test_products_come_in_sku_order():
    stock = Stock([MOUSE, CABLE])
    assert stock.products() == [CABLE, MOUSE]


def test_receive_changes_only_one_product():
    stock = Stock([MOUSE, CABLE])
    stock.receive("CAB-001", 5)
    quantities = {product.sku: product.quantity for product in stock.products()}
    assert quantities == {"MOU-001": 3, "CAB-001": 15}
```

```bash
python -m pytest -q practice/m01/comparing-values/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m01/comparing-values/example
...                                                                      [100%]
3 passed in 0.02s
```

A tolerância precisa combinar com a regra. Com 10 unidades e 3 por dia, o estoque dura 3,33 dias, com duas casas:

```pycon
>>> import pytest
>>> from stockroom.forecast import days_left
>>> from stockroom.rules import Product
>>> cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
>>> days_left(cable, 3)
3.3333333333333335
>>> days_left(cable, 3) == pytest.approx(3.33)
False
>>> days_left(cable, 3) == pytest.approx(3.33, abs=0.01)
True
>>> 3 == pytest.approx(3.33, abs=0.01)
False
>>> 3 == pytest.approx(3.33, abs=1)
True
```

O primeiro `False` aparece porque 3.33 não está perto o bastante para a tolerância padrão. O número 3 é o que devolveria uma função que joga fora a fração. Com `abs=0.01` ele é recusado. Com `abs=1` ele é aceito, e o defeito passa despercebido.

No último teste, o dicionário foi escrito com o mouse primeiro, e isso não importa: dois dicionários são iguais quando têm as mesmas chaves e os mesmos valores.

## Erros comuns

Aumentar a tolerância até o teste passar. Usar `set(...)` para não pensar na ordem: um conjunto também descarta itens repetidos, então uma lista com o mesmo SKU duas vezes passaria. Use `sorted(...)` quando só a ordem não importa. Comparar uma lista com a ordem que você viu por acaso, quando a regra não promete nenhuma.

## Segurança

Para dinheiro, não use números com fração e `approx`. Use centavos inteiros ou `Decimal` e compare de forma exata: uma tolerância aceitaria um total errado.

## Atividade guiada

Estes testes passam, mas as duas comparações são frouxas demais:

```python
# practice/m01/comparing-values/start/test_reports.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product
from stockroom.stock import Stock


def test_days_left_keeps_the_fraction():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert days_left(cable, 4) == pytest.approx(2.5, abs=1)


def test_restock_list_is_in_sku_order():
    stock = Stock([
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    ])
    assert set(stock.to_restock()) == {"KEY-001", "MOU-001"}
```

`days_left` precisa manter a fração, e `to_restock` promete os SKUs em ordem. Para cada teste, escreva um resultado errado que ele aceitaria. Depois corrija os dois em `practice/m01/comparing-values/start` e execute o verificador:

```bash
python practice/check.py m01/comparing-values
```

O primeiro teste precisa de `pytest.approx`? Compare com a [resposta](../answers/README.pt-BR.md#comparar-números-e-coleções).

## Resumo

Exata por padrão, aproximada para frações com a menor tolerância que faça sentido, sem ordem só quando a regra não promete nenhuma.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Testar exceções](../testing-exceptions/README.pt-BR.md) · [Próxima: Marcadores, skip e xfail](../markers-skip-xfail/README.pt-BR.md)
