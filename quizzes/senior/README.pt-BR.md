# Quiz Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nível:** Senior

**Como usar.** Responda às 12 questões antes de abrir as respostas. A comparação é exata: a letra, verdadeiro ou falso, ou o mesmo texto. Um resultado não certifica um nível. Ele mostra quais aulas reler.

## Questão 1

`quiz-senior-01` · Dificuldade: fácil

Este é o único teste de `sign`. O que um relatório com cobertura de linhas e de desvios diz sobre a função?

```python
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def sign(product, on_sale):
    text = product.name
    if on_sale:
        text = "SALE " + text
    return text


def test_a_product_on_sale_has_a_sign():
    assert sign(CABLE, on_sale=True) == "SALE USB cable"
```

- a) Não falta nenhuma linha, e não falta nenhum dos dois desvios
- b) Não falta nenhuma linha, e falta um dos dois desvios
- c) Falta uma linha, e falta um dos dois desvios
- d) Falta uma linha, e não falta nenhum dos dois desvios

## Questão 2

`quiz-senior-02` · Dificuldade: difícil

Esta suíte tem cobertura total de linhas e desvios de `decide_order`. Qual defeito plantado sobrevive a ela?

```python
CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "expected"), [
    (10, True, False, "ship"),
    (10, False, False, "hold"),
    (11, True, True, "backorder"),
    (11, False, False, "reject"),
])
def test_decide_order(amount, paid, backorder_allowed, expected):
    assert decide_order(CABLE, amount, paid=paid,
                        backorder_allowed=backorder_allowed) == expected


# The code under test, at the end of decide_order:
#     if amount <= product.quantity:
#         return "ship" if paid else "hold"
#     return "backorder" if backorder_allowed else "reject"
```

- a) `if amount < product.quantity:`
- b) `return "ship" if backorder_allowed else "hold"`
- c) `return "backorder" if paid else "reject"`
- d) `return "reject" if backorder_allowed else "backorder"`

## Questão 3

`quiz-senior-03` · Dificuldade: média

Os três testes passam na ordem do arquivo. Alguém executa o mesmo arquivo do último teste para o primeiro. Quantos testes falham?

```python
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

STOCK = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_received_units_are_added():
    STOCK.receive("CAB-001", 5)
    assert STOCK.get("CAB-001").quantity == 15


def test_removed_units_leave():
    STOCK.remove("CAB-001", 5)
    assert STOCK.get("CAB-001").quantity == 10


def test_eleven_units_are_refused():
    with pytest.raises(InsufficientStock):
        STOCK.remove("CAB-001", 11)
```

Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.

## Questão 4

`quiz-senior-04` · Dificuldade: média

Este teste passa em algumas execuções e falha em outras, mesmo quando é executado sozinho. Qual é a melhor correção?

```python
def names_to_count(stock):
    """Return each product name once. The order is not promised."""
    return list({product.name for product in stock.products()})


def test_each_name_appears_once():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
    assert names_to_count(stock) == ["Mouse", "USB cable"]
```

- a) Definir `PYTHONHASHSEED` com um valor fixo no computador que executa o CI
- b) Executar o teste até três vezes e aceitá-lo quando uma execução passar
- c) Conferir só que `len(names_to_count(stock))` é igual a 2
- d) Comparar `sorted(names_to_count(stock))` com a lista ordenada de nomes

## Questão 5

`quiz-senior-05` · Dificuldade: média

Trinta testes conferem as quantidades que `remove` aceita. Cada um inicia `python -m stockroom` em um processo novo, e juntos eles levam 15 segundos. Qual é o melhor plano?

- a) Testar as quantidades na regra, manter um teste com processo e comparar defeitos plantados
- b) Marcar os trinta testes com `slow` e executá-los só antes de entregar uma versão nova
- c) Manter os trinta testes e fazê-los compartilhar um banco, com uma fixture de escopo `session`
- d) Manter um teste com uma quantidade válida e excluir os outros, que iniciam o mesmo processo

## Questão 6

`quiz-senior-06` · Dificuldade: fácil

Esta mudança é uma refatoração: para todo pedido válido, a resposta é a mesma de antes.

```python
# Before, at the end of decide_order:
    if amount <= product.quantity:
        return "ship" if paid else "hold"
    return "backorder" if backorder_allowed else "reject"

# After:
    if amount > product.quantity:
        return "backorder" if backorder_allowed else "reject"
    return "ship" if paid else "hold"
```

Verdadeiro ou falso?

## Questão 7

`quiz-senior-07` · Dificuldade: difícil

Esta função não tem regra escrita, e você vai registrar o que ela faz hoje em um teste de caracterização. O que a última linha imprime?

```python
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


cable = Product("CAB-001", "USB cable", quantity=0, reorder_point=4)
print(label(cable, w=8, f=1))
```

Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.

## Questão 8

`quiz-senior-08` · Dificuldade: fácil

Você trabalha com TDD. Escreve um teste para uma regra nova, executa-o antes de mudar o código, e ele passa. O que você faz agora?

- a) Seguir para o próximo caso, porque o objetivo do ciclo é uma suíte verde
- b) Escrever o código da regra mesmo assim, para que fique explícito na função
- c) Descobrir o motivo: a regra já existe, ou o teste não consegue falhar?
- d) Excluir o teste, porque uma regra que já funciona não precisa de proteção

## Questão 9

`quiz-senior-09` · Dificuldade: média

Uma loja usa o Stockroom, e você tem um dia para acrescentar testes. Segundo o risco, qual destes problemas você testa primeiro?

- a) O banco fica bloqueado duas vezes por semana, e o comando para com uma mensagem de erro
- b) A importação semanal de arquivos de três fornecedores pode perder uma linha boa sem mensagem
- c) As colunas de `list` perdem o alinhamento com quantidades de mais de cinco dígitos
- d) A etiqueta de um produto com nome longo é cortada no meio de uma palavra

## Questão 10

`quiz-senior-10` · Dificuldade: difícil

Você revisa este teste, que passa. Qual comentário é o mais importante?

```python
def test_a_refused_removal_changes_nothing():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    before = stock

    with pytest.raises(InsufficientStock):
        stock.remove("CAB-001", 11)

    assert stock == before
```

- a) `before` é o mesmo objeto que `stock`. Guarde `stock.products()` no lugar dele
- b) `pytest.raises` não tem `match`. Acrescente a mensagem, porque o tipo não basta
- c) O teste confere duas coisas. Divida-o, com um `assert` em cada teste novo
- d) O nome é longo demais. Encurte-o para `test_remove`, o método que é chamado

## Questão 11

`quiz-senior-11` · Dificuldade: média

Um teste falha só no job do Windows. Para reproduzi-lo em qualquer sistema, você escreve o arquivo com as quebras de linha do Windows. `path` é um arquivo em uma pasta temporária. O que este código imprime?

```python
path.write_text("CAB-001\nMOU-001\n", encoding="utf-8", newline="\r\n")
text = path.read_bytes().decode("utf-8")
print(repr(text.split("\n")[0]))
```

Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.

## Questão 12

`quiz-senior-12` · Dificuldade: média

Antes de você excluir um teste, a suíte encontra oito defeitos plantados. Depois, ela encontra os mesmos oito. Isso prova que nenhuma proteção se perdeu.

Verdadeiro ou falso?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Respostas](answers/README.pt-BR.md)
