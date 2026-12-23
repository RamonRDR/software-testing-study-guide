# Testes parametrizados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Executar um teste com vários casos e IDs legíveis

## Pré-requisitos

[Valores-limite](../boundary-values/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

As últimas aulas deram listas de casos. Quando os casos só diferem nos valores, copiar o teste para cada um é lento e fácil de errar. Um laço dentro de um teste é mais curto, mas para na primeira falha e não diz nada sobre os outros casos.

Um teste parametrizado é uma função que o pytest executa uma vez para cada caso. Cada execução é um teste separado: passa ou falha sozinha e tem um ID próprio, um nome entre colchetes depois do nome da função.

O marcador `@pytest.mark.parametrize` recebe os nomes dos parâmetros e a lista de casos. `pytest.param` guarda os valores de um caso e, em `id`, o nome dele.

## Exemplos

Os mesmos três casos, primeiro em um laço:

```python
# practice/m02/parametrization/example/test_loop.py
from stockroom.rules import Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_remove_leaves_the_rest():
    # Two expectations are wrong on purpose: 3 leaves 7, and 10 leaves 0.
    for amount, left in [(1, 9), (3, 8), (10, 1)]:
        assert remove(CABLE, amount).quantity == left
```

E agora parametrizados:

```python
# practice/m02/parametrization/example/test_cases.py
import pytest

from stockroom.rules import Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


# The same two expectations are wrong on purpose.
@pytest.mark.parametrize(("amount", "left"), [
    pytest.param(1, 9, id="one unit"),
    pytest.param(3, 8, id="part of the stock"),
    pytest.param(10, 1, id="whole stock"),
])
def test_remove_leaves_the_rest(amount, left):
    assert remove(CABLE, amount).quantity == left
```

Os dois nomes no marcador, `amount` e `left`, são também os parâmetros da função. Execute cada arquivo. A opção `--tb=no` esconde os detalhes das falhas, para comparar só os resumos.

## Resultados esperados

```text
$ python -m pytest -q --tb=no practice/m02/parametrization/example/test_loop.py
F                                                                        [100%]
=========================== short test summary info ============================
FAILED practice/m02/parametrization/example/test_loop.py::test_remove_leaves_the_rest
1 failed in 0.01s
```

```text
$ python -m pytest -q --tb=no practice/m02/parametrization/example/test_cases.py
.FF                                                                      [100%]
=========================== short test summary info ============================
FAILED practice/m02/parametrization/example/test_cases.py::test_remove_leaves_the_rest[part of the stock]
FAILED practice/m02/parametrization/example/test_cases.py::test_remove_leaves_the_rest[whole stock]
2 failed, 1 passed in 0.01s
```

O código está correto nos dois, e duas expectativas estão erradas. O laço relata uma falha: ele parou no 3 e nunca tentou o 10. O teste parametrizado mostra as duas, diz quais casos são e que o primeiro passou.

Sem `id`, o pytest monta o ID com os valores simples, e `[part of the stock]` seria `[3-8]`. Um bom ID diz por que o caso existe, como o nome de um teste.

## Erros comuns

Colocar regras diferentes em um teste parametrizado, com um `if` que escolhe a verificação: escreva dois testes. IDs como `case1`: quando falha, você precisa voltar à lista. Acrescentar casos porque agora é barato: cada um ainda precisa de um motivo, como um grupo ou um limite. Passar uma lista de casos vazia: o pytest pula o teste em vez de falhar.

## Segurança

Os IDs aparecem nos relatórios, e relatórios são compartilhados. Não coloque neles nomes reais nem outros dados pessoais.

## Atividade guiada

Alguém escreveu três testes para `days_left` copiando e colando:

```python
# practice/m02/parametrization/start/test_days_left.py
from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_whole_days():
    assert days_left(CABLE, 5) == 2


def test_fraction_of_a_day():
    assert days_left(CABLE, 4) == 2.5


def test_fraction_of_a_day():
    assert days_left(CABLE, 0.5) == 20
```

Conte as funções e depois olhe o resultado:

```text
$ python -m pytest -q practice/m02/parametrization/start
..                                                                       [100%]
2 passed in 0.01s
```

Qual teste está faltando, e por que ninguém percebeu? Em `practice/m02/parametrization/start/test_days_left.py`, transforme os três em um teste parametrizado, com um ID que explique cada caso. Confirme que o pytest encontra os três casos e depois execute o verificador:

```bash
python -m pytest --collect-only -q practice/m02/parametrization/start
python practice/check.py m02/parametrization
```

Compare com a [resposta](../answers/README.pt-BR.md#testes-parametrizados).

## Resumo

Uma função, uma lista de casos, um ID para cada um. Parametrize os casos que têm a mesma verificação, e deixe o ID dizer por que o caso está ali.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Valores-limite](../boundary-values/README.pt-BR.md) · [Próxima: Tabelas de decisão](../decision-tables/README.pt-BR.md)
