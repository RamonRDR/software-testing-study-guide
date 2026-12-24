# Refatorar com testes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Mudar a estrutura do código com os testes inalterados e passando

## Pré-requisitos

[O ciclo do TDD](../tdd-cycle/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Refatorar é mudar a forma como o código está escrito sem mudar o que ele faz. Um nome fica mais claro, uma função longa vira duas. Quem chama o código não percebe diferença.

São os testes que permitem dizer "sem diferença". Para isso, eles precisam ficar como estão. Se você muda o código e o teste juntos, já não sabe qual dos dois se mexeu.

Trabalhe assim:

1. Execute os testes antes de começar. Se estiverem vermelhos, ou se não cobrirem a parte que você vai mudar, resolva isso primeiro.
2. Faça uma mudança pequena.
3. Execute os mesmos testes. Verde: fique com a mudança. Vermelho: desfaça e tente um passo menor.
4. Repita.

Uma regra nova não é refatoração. Ela vai em outro commit, com o próprio teste.

## Exemplos

`label` escreve o texto das etiquetas de prateleira e de caixa. Funciona, mas os nomes dizem pouco e ela faz várias coisas:

```python
# from stockroom/labels.py
def label(p, w=20, f=0):
    s = p.name.strip().upper()
    if len(s) > w:
        s = s[:w - 1] + "."
    if f == 1:
        s = s + " x" + str(p.quantity)
    else:
        if p.quantity == 0:
            s = "OUT " + s
        elif p.quantity <= p.reorder_point:
            s = "* " + s
    return p.sku[4:] + " " + s
```

Vamos mover a parte que marca produtos com estoque baixo e esgotados para uma função própria. A mudança só mexe nas etiquetas de prateleira, então estes três testes são a proteção de que precisamos:

```python
# practice/m08/refactoring-with-tests/example/test_1_before.py
from stockroom.labels import label
from stockroom.rules import Product


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_a_normal_product_has_no_mark():
    assert label(cable(5)) == "001 USB CABLE"


def test_a_low_product_has_a_star():
    assert label(cable(4)) == "001 * USB CABLE"


def test_an_empty_product_is_out():
    assert label(cable(0)) == "001 OUT USB CABLE"
```

Primeira tentativa, em uma cópia. `mark` usa `needs_restock`, que diz o mesmo que a comparação antiga:

```python
# from practice/m08/refactoring-with-tests/example/test_2_wrong_step.py
def mark(product):
    """Return the text that warns about the stock."""
    if needs_restock(product):
        return "* "
    if product.quantity == 0:
        return "OUT "
    return ""


def label(p, w=20, f=0):
    s = p.name.strip().upper()
    if len(s) > w:
        s = s[:w - 1] + "."
    if f == 1:
        s = s + " x" + str(p.quantity)
    else:
        s = mark(p) + s
    return p.sku[4:] + " " + s
```

Os nomes `p`, `w` e `f` não mudaram. São nomes ruins, mas alguém pode chamar `label(product, f=1)`. Um parâmetro com valor padrão faz parte do que é visto por quem chama.

## Resultados esperados

Antes da mudança:

```text
$ python -m pytest -q practice/m08/refactoring-with-tests/example/test_1_before.py
...                                                                      [100%]
3 passed in 0.02s
```

Depois da primeira tentativa, com os mesmos três testes:

```text
$ python -m pytest -q --tb=short practice/m08/refactoring-with-tests/example/test_2_wrong_step.py
..F                                                                      [100%]
=================================== FAILURES ===================================
_________________________ test_an_empty_product_is_out _________________________
practice/m08/refactoring-with-tests/example/test_2_wrong_step.py:38: in test_an_empty_product_is_out
    assert label(cable(0)) == "001 OUT USB CABLE"
E   AssertionError: assert '001 * USB CABLE' == '001 OUT USB CABLE'
E     
E     - 001 OUT USB CABLE
E     ?     ^^^
E     + 001 * USB CABLE
E     ?     ^
=========================== short test summary info ============================
FAILED practice/m08/refactoring-with-tests/example/test_2_wrong_step.py::test_an_empty_product_is_out
1 failed, 2 passed in 0.02s
```

Um produto com 0 unidades também está no ponto de reposição ou abaixo dele. O código antigo perguntava primeiro pelo 0, e a ordem das duas perguntas fazia parte do comportamento. O relatório diz exatamente qual caso mudou. Volte atrás e ponha as perguntas na ordem antiga:

```python
# from practice/m08/refactoring-with-tests/example/test_3_right_step.py
def mark(product):
    """Return the text that warns about the stock."""
    if product.quantity == 0:
        return "OUT "
    if needs_restock(product):
        return "* "
    return ""
```

```text
$ python -m pytest -q practice/m08/refactoring-with-tests/example/test_3_right_step.py
...                                                                      [100%]
3 passed in 0.01s
```

## Erros comuns

Mudar o texto esperado para o teste vermelho passar: aí já não é refatoração. Fazer dez mudanças antes de executar os testes. Corrigir um caso estranho no caminho: anote-o, termine e decida sobre ele em separado. Refatorar com testes que olham para dentro da função, por exemplo qual função auxiliar foi chamada: eles falham a cada mudança de estrutura, mesmo quando o resultado está certo.

## Segurança

Faça o commit da versão verde antes de começar. Assim você pode desfazer um passo vermelho sem perder outro trabalho.

## Atividade guiada

Esta função escreve o texto de um pedido para o fornecedor. Ela repete o mesmo cálculo, e os nomes dizem pouco:

```python
# practice/m08/refactoring-with-tests/start/test_order_text.py
from stockroom.rules import Product


def order_text(ps):
    t = ""
    for p in ps:
        if p.quantity <= p.reorder_point:
            if p.reorder_point * 2 - p.quantity == 1:
                t = t + p.sku + ": 1 unit\n"
            else:
                t = t + p.sku + ": " + str(p.reorder_point * 2 - p.quantity) + " units\n"
    return t


PRODUCTS = [
    Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=1),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
]


def test_each_low_product_has_a_line():
    assert order_text(PRODUCTS) == "KEY-001: 1 unit\nMOU-001: 7 units\n"


def test_nothing_low_gives_an_empty_text():
    assert order_text(PRODUCTS[:1]) == ""
```

```bash
python -m pytest -q practice/m08/refactoring-with-tests/start
```

1. Refatore-a em pelo menos três passos pequenos. Sugestões: usar `needs_restock`, dar um nome ao cálculo, mover a linha de um produto para uma função. Execute os testes depois de cada passo, sem mudá-los.
2. Quais destas mudanças são refatorações, e quais mudam o comportamento? (a) `t` vira `text`. (b) As linhas passam a vir em ordem alfabética. (c) O laço vira um `join`. (d) Uma lista vazia de produtos gera `ValueError`.
3. Um produto com 0 unidades e ponto de reposição 0 produz a linha `CAB-001: 0 units`. Nenhum teste mostra isso. O que você faz a respeito durante a refatoração?

Compare com a [resposta](../answers/README.pt-BR.md#refatorar-com-testes).

## Resumo

Passo pequeno, mesmos testes, verde. Se um teste falha, o comportamento mudou: desfaça o passo e olhe o que o código antigo fazia.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: O ciclo do TDD](../tdd-cycle/README.pt-BR.md) · [Próxima: Testar código legado](../legacy-code/README.pt-BR.md)
