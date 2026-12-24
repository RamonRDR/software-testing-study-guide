# Testes instáveis

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar a causa de uma falha intermitente em vez de repetir até passar

## Pré-requisitos

[Avaliar a suíte com defeitos plantados](../planted-defects/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um teste instável passa e falha com o mesmo código. Executá-lo de novo até passar tira o vermelho e mantém a causa. A causa pode estar no teste, mas também pode ser um defeito real que só aparece às vezes.

Alguma coisa muda entre as execuções. Estes são os suspeitos de sempre e a evidência que aponta para cada um:

| Causa | Evidência |
|---|---|
| Relógio | Falha em certas horas ou dias, e a mensagem mostra datas |
| Acaso | Os valores da mensagem mudam a cada falha |
| Ordem de um conjunto | Os mesmos itens aparecem em outra ordem |
| Estado compartilhado | Passa sozinho e falha com os outros. É o assunto da próxima aula |
| Tempo limite curto | Falha quando o computador está ocupado, e a mensagem cita um limite de tempo |

Para confirmar um suspeito, controle-o. Se a falha passar a acontecer sempre, ou sempre para os mesmos valores, você encontrou a causa.

## Exemplos

`pick_to_count` escolhe dois produtos para alguém contar hoje:

```python
# practice/m07/flaky-tests/example/test_pick.py
import random

SKUS = ["CAB-001", "HUB-001", "KEY-001", "MOU-001", "PEN-001"]


def pick_to_count(skus, rng=random):
    """Choose two different products to count today."""
    return [rng.choice(skus), rng.choice(skus)]


def test_the_two_products_are_different():
    first, second = pick_to_count(SKUS)
    assert first != second
```

Este teste falha mais ou menos uma vez a cada cinco, e executá-lo de novo quase sempre resolve. A mensagem mostra dois produtos iguais, e eles mudam de uma falha para outra, então o suspeito é o acaso. Uma semente (seed) é o número de onde o `random` parte: a mesma semente dá sempre as mesmas escolhas. Este teste usa oito sementes fixas, no lugar de uma escolha desconhecida:

```python
# from practice/m07/flaky-tests/example/test_pick_seeds.py
@pytest.mark.parametrize("seed", range(8))
def test_the_two_products_are_different(seed):
    first, second = pick_to_count(SKUS, random.Random(seed))
    assert first != second
```

```bash
python -m pytest -q --tb=short practice/m07/flaky-tests/example/test_pick_seeds.py
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m07/flaky-tests/example/test_pick_seeds.py
F.F.....                                                                 [100%]
=================================== FAILURES ===================================
____________________ test_the_two_products_are_different[0] ____________________
practice/m07/flaky-tests/example/test_pick_seeds.py:17: in test_the_two_products_are_different
    assert first != second
E   AssertionError: assert 'MOU-001' != 'MOU-001'
____________________ test_the_two_products_are_different[2] ____________________
practice/m07/flaky-tests/example/test_pick_seeds.py:17: in test_the_two_products_are_different
    assert first != second
E   AssertionError: assert 'CAB-001' != 'CAB-001'
=========================== short test summary info ============================
FAILED practice/m07/flaky-tests/example/test_pick_seeds.py::test_the_two_products_are_different[0]
FAILED practice/m07/flaky-tests/example/test_pick_seeds.py::test_the_two_products_are_different[2]
2 failed, 6 passed in 0.02s
```

Agora a falha se repete. As sementes 0 e 2 falham em toda execução, em qualquer computador, e a mensagem explica por quê: cada `rng.choice` escolhe entre todos os produtos, então a segunda escolha pode repetir a primeira. O teste estava certo. O defeito está no código, e mandaria uma pessoa contar o mesmo produto duas vezes.

`sample` escolhe sem repetir:

```python
# from practice/m07/flaky-tests/example/test_pick_fixed.py
def pick_to_count(skus, rng=random):
    """Choose two different products to count today."""
    return rng.sample(skus, 2)
```

```text
$ python -m pytest -q practice/m07/flaky-tests/example/test_pick_fixed.py
........                                                                 [100%]
8 passed in 0.02s
```

As sementes que falhavam continuam no teste, então este verde quer dizer alguma coisa.

## Erros comuns

Acrescentar um laço ou um plugin que tenta de novo: o defeito fica, e agora ninguém o vê. Escolher uma semente que passa e ficar só com ela: o teste se torna estável porque esconde a falha. Culpar o teste antes de ler a mensagem. Aumentar um tempo limite sem descobrir o que estava lento. Concluir que está corrigido porque passou três vezes: um teste que falha uma vez a cada cinco passa três vezes seguidas em cerca de metade das tentativas.

## Segurança

Enquanto você procura a causa, pode ser preciso separar o teste para não travar o trabalho dos outros. Anote quem vai cuidar dele e até quando. Um teste instável deixado de lado sem data é um teste apagado.

## Atividade guiada

Este teste é instável:

```python
# practice/m07/flaky-tests/start/test_sku_list.py
def sku_list(skus):
    """Return each SKU once, for the text of a message."""
    return ", ".join(set(skus))


def test_a_repeated_sku_appears_once():
    skus = ["MOU-001", "CAB-001", "MOU-001"]
    assert sku_list(skus) == "CAB-001, MOU-001"
```

Execute-o até vê-lo passar e falhar, o que raramente exige mais de dez execuções:

```bash
python -m pytest -q --tb=short practice/m07/flaky-tests/start
```

1. Qual causa da tabela combina com a mensagem? Qual é a evidência?
2. Faça-o falhar sempre, com uma mudança temporária que controle o suspeito.
3. Corrija a causa. Ela está no teste ou na função?

Depois diga a causa de outros dois relatos e o que você faria para confirmá-la:

- A. Um teste compara duas datas. Falhou uma vez, em uma execução que começou às 23:59, e a mensagem mostra dois dias seguidos.
- B. Um teste inicia um processo com limite de 0.2 segundo. Falha com `TimeoutExpired`, só enquanto o computador executa outra tarefa pesada.

Compare com a [resposta](../answers/README.pt-BR.md#testes-instáveis).

## Resumo

Leia o que muda na mensagem, escolha um suspeito e controle-o até a falha se repetir. Depois corrija a causa, no teste ou no código, e nunca a cor.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Avaliar a suíte com defeitos plantados](../planted-defects/README.pt-BR.md) · [Próxima: Testes que dependem da ordem](../order-dependence/README.pt-BR.md)
