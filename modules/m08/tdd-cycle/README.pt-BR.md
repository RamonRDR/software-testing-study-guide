# O ciclo do TDD

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir uma regra em passos pequenos de vermelho, verde e refatoração

## Pré-requisitos

[Avaliar a saúde de uma suíte](../../../modules/m07/suite-health/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Desenvolvimento guiado por testes, ou TDD, é escrever o teste antes do código que ele confere. O trabalho avança em ciclos curtos de três passos:

1. **Vermelho.** Escreva um teste pequeno para algo que o código ainda não faz. Execute-o e veja-o falhar pelo motivo que você espera.
2. **Verde.** Escreva o código mais simples que faz todos os testes passarem.
3. **Refatoração.** Melhore o código sem mudar o que ele faz. Os testes continuam verdes.

Depois escolha o próximo caso e recomece. Uma lista de casos, escrita antes do primeiro teste, ajuda a escolher. Comece pelo mais fácil.

O passo vermelho é útil mesmo quando você já sabe a resposta. Ele mostra que o teste consegue perceber a falta da regra. Se um teste novo passa logo de cara, pare: ou a regra já existe, ou o teste não confere o que você pensa.

## Exemplos

A regra: o fornecedor dá um desconto de 5 por cento a partir de 10 unidades e de 10 por cento a partir de 50. Um pedido menor não tem desconto.

**Primeiro ciclo.** O caso mais fácil vem primeiro, e a função ainda não existe:

```python
# practice/m08/tdd-cycle/example/test_1_red.py
def test_nine_units_have_no_discount():
    assert discount(9) == 0
```

`return 0` basta para este teste passar. Parece bobo, mas nenhum teste pede mais do que isso.

**Segundo ciclo.** O próximo caso pede mais. Este é o arquivo no passo vermelho:

```python
# practice/m08/tdd-cycle/example/test_3_red.py
def discount(units):
    return 0


def test_nine_units_have_no_discount():
    assert discount(9) == 0


def test_ten_units_have_5_percent():
    assert discount(10) == 5
```

E esta é a função que o deixa verde:

```python
# from practice/m08/tdd-cycle/example/test_4_green.py
def discount(units):
    if units >= 10:
        return 5
    return 0
```

**Terceiro ciclo.** O teste de 50 unidades falha do mesmo jeito, e um segundo `if` o faz passar:

```python
# from practice/m08/tdd-cycle/example/test_6_green.py
def discount(units):
    if units >= 50:
        return 10
    if units >= 10:
        return 5
    return 0
```

Agora há duas decisões iguais, e um desconto novo pediria uma terceira. No passo da refatoração, os números vão para uma lista:

```python
# from practice/m08/tdd-cycle/example/test_7_refactor.py
# The first units of each discount and its percent, from the largest down.
DISCOUNTS = [(50, 10), (10, 5)]


def discount(units):
    """Return the percent that the supplier takes off an order."""
    for minimum, percent in DISCOUNTS:
        if units >= minimum:
            return percent
    return 0
```

## Resultados esperados

No primeiro ciclo, o passo vermelho falha porque a função não existe:

```text
$ python -m pytest -q --tb=short practice/m08/tdd-cycle/example/test_1_red.py
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________ test_nine_units_have_no_discount _______________________
practice/m08/tdd-cycle/example/test_1_red.py:3: in test_nine_units_have_no_discount
    assert discount(9) == 0
           ^^^^^^^^
E   NameError: name 'discount' is not defined
=========================== short test summary info ============================
FAILED practice/m08/tdd-cycle/example/test_1_red.py::test_nine_units_have_no_discount
1 failed in 0.02s
```

No segundo, a falha já é sobre a regra. O teste de 9 unidades continua passando, e o novo obtém 0 onde a regra pede 5:

```text
$ python -m pytest -q --tb=short practice/m08/tdd-cycle/example/test_3_red.py
.F                                                                       [100%]
=================================== FAILURES ===================================
________________________ test_ten_units_have_5_percent _________________________
practice/m08/tdd-cycle/example/test_3_red.py:11: in test_ten_units_have_5_percent
    assert discount(10) == 5
E   assert 0 == 5
E    +  where 0 = discount(10)
=========================== short test summary info ============================
FAILED practice/m08/tdd-cycle/example/test_3_red.py::test_ten_units_have_5_percent
1 failed, 1 passed in 0.02s
```

No fim do terceiro ciclo, antes e depois da refatoração:

```text
$ python -m pytest -q practice/m08/tdd-cycle/example/test_6_green.py
...                                                                      [100%]
3 passed in 0.01s
```

```text
$ python -m pytest -q practice/m08/tdd-cycle/example/test_7_refactor.py
...                                                                      [100%]
3 passed in 0.01s
```

Os mesmos três testes passaram nas duas versões. Se você tivesse escrito `>` em vez de `>=` na versão com a lista, os testes de 10 e de 50 unidades falhariam.

## Erros comuns

Escrever todos os testes de uma vez: você perde o passo pequeno, e muitas falhas chegam juntas. Pular o passo vermelho porque "é óbvio que vai falhar". Escrever, no passo verde, código para casos que ainda não têm teste. Esquecer o terceiro passo e deixar o código crescer um `if` de cada vez.

## Segurança

Um passo vermelho pode chamar código que apaga arquivos ou envia mensagens, e esse código pode estar errado. Use `tmp_path` e dublês desde o primeiro ciclo, e não só no fim.

## Atividade guiada

Construa `boxes_to_order` para um fornecedor que só vende caixas inteiras. Um produto acima do ponto de reposição não precisa de pedido, e `needs_restock`, de `stockroom.rules`, já responde a essa pergunta. O primeiro ciclo está pronto:

```python
# practice/m08/tdd-cycle/start/test_boxes.py
from stockroom.rules import Product


def boxes_to_order(product, target, box):
    """Return the whole boxes that bring the product to at least target units."""
    return 0


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_above_the_reorder_point_needs_no_order():
    assert boxes_to_order(cable(5), target=20, box=10) == 0
```

Faça um ciclo para cada linha desta lista, nesta ordem:

1. Com 0 unidades, meta de 20 e caixas de 10, peça 2 caixas.
2. As unidades em estoque contam: com 4 unidades, meta de 20 e caixas de 4, peça 4 caixas.
3. Uma parte de caixa exige uma caixa inteira: com 4 unidades, meta de 20 e caixas de 10, peça 2 caixas.

Escreva um teste, execute-o e anote o valor obtido no passo vermelho. Só então mude a função:

```bash
python -m pytest -q --tb=short practice/m08/tdd-cycle/start
```

Depois do último ciclo, refatore. O Stockroom tem a própria versão desta regra. Apague a sua função, coloque esta linha no início e confira os seus testes contra os defeitos plantados:

```python
from stockroom.purchasing import boxes_to_order
```

```bash
python practice/check.py m08/tdd-cycle
```

Compare com a [resposta](../answers/README.pt-BR.md#o-ciclo-do-tdd).

## Resumo

Vermelho, verde, refatoração: um caso pequeno de cada vez. O passo vermelho prova que o teste consegue falhar, e os testes verdes deixam você melhorar o código sem medo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Refatorar com testes](../refactoring-with-tests/README.pt-BR.md)
