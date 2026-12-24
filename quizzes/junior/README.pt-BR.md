# Quiz Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nível:** Junior

**Como usar.** Responda às 12 questões antes de abrir as respostas. A comparação é exata: a letra, verdadeiro ou falso, ou o mesmo texto. Um resultado não certifica um nível. Ele mostra quais aulas reler.

## Questão 1

`quiz-junior-01` · Dificuldade: fácil

Seis testes conferem `remove`, e todos passam. O que esse resultado prova?

- a) A função não tem defeito nas regras que a documentação dela descreve
- b) A função dá o resultado esperado nos seis casos que foram executados
- c) Os testes executaram cada linha da função pelo menos uma vez
- d) A próxima mudança na função não vai quebrar esses seis casos

## Questão 2

`quiz-junior-02` · Dificuldade: fácil

Este teste passa. Qual frase sobre ele é verdadeira?

```python
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3)
```

- a) Ele falharia se `remove` retirasse 4 unidades em vez de 3
- b) Ele falharia se `remove` devolvesse um produto com 0 unidades
- c) Ele mostraria 6 e 7 no relatório se saísse uma unidade a mais
- d) Ele ainda passaria se `remove` devolvesse o produto sem mudança

## Questão 3

`quiz-junior-03` · Dificuldade: média

O que este código imprime?

```python
from stockroom.rules import Product, receive, remove

cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
remove(cable, 3)
receive(cable, 5)
print(cable.quantity)
```

Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.

## Questão 4

`quiz-junior-04` · Dificuldade: média

No Stockroom, um SKU tem a forma `ABC-123`. Este teste passa. Por quê?

```python
import pytest

from stockroom.rules import Product, remove


def test_zero_units_are_refused():
    with pytest.raises(ValueError):
        cable = Product("CAB-1", "USB cable", quantity=10, reorder_point=4)
        remove(cable, 0)
```

- a) Criar o produto gera `ValueError`, e `remove` nunca é executada
- b) `remove` recusa 0 unidades com `ValueError`, como diz o nome
- c) As duas linhas geram `ValueError`, e `pytest.raises` aceita ambas
- d) `pytest.raises` sem `match` passa com ou sem um erro

## Questão 5

`quiz-junior-05` · Dificuldade: fácil

Estes quatro testes estão em `test_stock.py`, o único arquivo de testes. Quantos deles `python -m pytest -k "restock and not above"` executa?

```python
def test_restock_at_the_reorder_point():
    pass


def test_no_restock_above_the_reorder_point():
    pass


def test_list_shows_the_products_to_restock():
    pass


def test_receive_adds_the_units():
    pass
```

Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.

## Questão 6

`quiz-junior-06` · Dificuldade: média

Alguém corrigiu o defeito citado em `reason`, mas deixou o marcador. O Stockroom define `xfail_strict = true`. Este é o único teste da execução. Qual é o código de saída?

```python
import pytest

from stockroom.rules import Product, remove


@pytest.mark.xfail(reason="remove takes one unit too many")
def test_remove_takes_the_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
```

- a) 0, porque o único teste da execução passa
- b) 0, porque o marcador só muda a letra no relatório
- c) 1, porque um sucesso que ninguém esperava conta como falha
- d) 5, porque um teste marcado não é executado e não sobra nenhum

## Questão 7

`quiz-junior-07` · Dificuldade: fácil

Uma pasta tem só este teste. Alguém digita `python -m pytest -k recieve`, com um erro de grafia. Nenhum teste falha, então o código de saída é 0.

```python
from stockroom.rules import Product, remove


def test_remove_takes_the_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
```

Verdadeiro ou falso?

## Questão 8

`quiz-junior-08` · Dificuldade: difícil

`boxes_to_order` devolve as caixas inteiras que levam um produto a pelo menos `target` unidades. `missing` é a meta menos a quantidade, e o teclado tem 4 unidades. Qual meta revela o defeito do comentário?

```python
from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product

KEYBOARD = Product("KEY-001", "Keyboard", quantity=4, reorder_point=4)

# In boxes_to_order, the correct last line:
#     return (missing + box - 1) // box
# The same line with a defect:
#     return missing // box + 1
boxes_to_order(KEYBOARD, target=..., box=5)
```

- a) 20
- b) 22
- c) 24
- d) 27

## Questão 9

`quiz-junior-09` · Dificuldade: fácil

Com estoque suficiente, um pedido pago dá `ship` e um não pago dá `hold`. Sem estoque suficiente, a resposta é `backorder` quando a espera é permitida e `reject` quando não é. O que este código imprime?

```python
from stockroom.orders import decide_order
from stockroom.rules import Product

mouse = Product("MOU-001", "Mouse", quantity=5, reorder_point=2)
print(decide_order(mouse, 6, paid=True, backorder_allowed=False))
```

Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.

## Questão 10

`quiz-junior-10` · Dificuldade: difícil

A ordem dos campos é SKU, nome, quantidade e ponto de reposição. Qual linha, no lugar de `...`, faz este teste passar hoje e falhar se alguém apagar a verificação de nomes em branco?

```python
import pytest

from stockroom.rules import Product


def test_a_blank_name_is_refused():
    with pytest.raises(ValueError):
        ...  # One line that creates a product.
```

- a) `Product("cab-001", "   ", 10, 4)`
- b) `Product("CAB-001", None, 10, 4)`
- c) `Product("CAB-001", "   ", -1, 4)`
- d) `Product("CAB-001", "   ", 10, 4)`

## Questão 11

`quiz-junior-11` · Dificuldade: média

O que acontece quando o pytest executa este arquivo de cima para baixo?

```python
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
    assert stock.get("CAB-001").quantity == 7
```

- a) Os dois testes passam, porque cada um pede a fixture pelo nome
- b) O primeiro teste passa, e o segundo falha porque encontra 12 unidades
- c) Os dois testes passam, porque o pytest dá uma cópia do valor a cada um
- d) O segundo teste tem um erro, porque o valor compartilhado foi mudado

## Questão 12

`quiz-junior-12` · Dificuldade: média

O primeiro teste falha. O segundo teste, executado depois dele, passa.

```python
import pytest

events = []


@pytest.fixture
def box():
    events.append("open")
    yield "box"
    events.append("close")


def test_the_box_is_a_shelf(box):
    assert box == "shelf"


def test_the_box_was_closed():
    assert events == ["open", "close"]
```

Verdadeiro ou falso?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Respostas](answers/README.pt-BR.md)
