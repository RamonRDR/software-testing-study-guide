# Opções de cobertura

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Opções que mostram que código os testes executaram. A cobertura encontra código que nenhum teste toca, mas não prova que os resultados são verificados.

## `--cov`

**Finalidade:** Mede o código de um pacote ou módulo enquanto os testes são executados. Escreva o nome de importação, como `stockroom.purchasing`. O caminho de um arquivo não coleta nenhum dado.

**Assinatura:** `--cov=SOURCE`

**Exemplo:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing practice/m10/coverage-options
def test_full_boxes():
    assert boxes_to_order(MOUSE, target=15, box=6) == 2
```

**Aula:** [Cobertura de linhas e desvios](../../modules/m07/line-and-branch-coverage/README.pt-BR.md)

## `--cov-branch`

**Finalidade:** Conta também as duas saídas de cada decisão. Sem esta opção, um `if` sem `else` conta como coberto mesmo quando a condição é sempre verdadeira nos testes.

**Assinatura:** `--cov-branch`

**Exemplo:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing --cov-branch practice/m10/coverage-options
def test_the_last_box_is_not_full():
    assert boxes_to_order(MOUSE, target=16, box=6) == 3
```

**Aula:** [Cobertura de linhas e desvios](../../modules/m07/line-and-branch-coverage/README.pt-BR.md)

## `--cov-report`

**Finalidade:** Escolhe o relatório. `term-missing` acrescenta os números das linhas que nenhum teste executou, que é aquilo de que você precisa para agir. Um valor vazio não mostra relatório.

**Assinatura:** `--cov-report=TYPE`, `TYPE`: `term`, `term-missing`, `html`, `xml`, `json`, ...

**Exemplo:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing --cov-report=term-missing tests/test_purchasing.py
```

**Aula:** [Cobertura de linhas e desvios](../../modules/m07/line-and-branch-coverage/README.pt-BR.md)

## `--cov-append`

**Finalidade:** Soma os dados desta execução aos da anterior. Sem esta opção, cada execução começa do zero. Dados antigos podem fazer um código sem testes parecer coberto.

**Assinatura:** `--cov-append`

**Exemplo:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing --cov-report= practice/m10/coverage-options
# python -m pytest -q --cov=stockroom.purchasing --cov-append tests/test_purchasing.py
```

**Aula:** [Cobertura de linhas e desvios](../../modules/m07/line-and-branch-coverage/README.pt-BR.md)

## `--cov-fail-under`

**Finalidade:** Faz a execução falhar quando o total fica abaixo do número. Use para perceber uma queda, e não como meta: testes sem um `assert` útil também aumentam o número.

**Assinatura:** `--cov-fail-under=MIN`

**Exemplo:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing --cov-fail-under=90 tests/test_purchasing.py
```

**Aula:** [O que a cobertura não prova](../../modules/m07/what-coverage-misses/README.pt-BR.md), [Avaliar a saúde de uma suíte](../../modules/m07/suite-health/README.pt-BR.md)

## `--no-cov`

**Finalidade:** Desliga a medição em uma execução, por exemplo quando `addopts` sempre a pede e você quer usar o depurador.

**Assinatura:** `--no-cov`

**Exemplo:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m pytest -q --cov=stockroom.purchasing --no-cov tests/test_purchasing.py
```

**Aula:** [Cobertura de linhas e desvios](../../modules/m07/line-and-branch-coverage/README.pt-BR.md), [Depurar com pdb](../../modules/m06/debugging-with-pdb/README.pt-BR.md)

## `coverage report`

**Finalidade:** Mostra a tabela de novo com os últimos dados, sem executar os testes. Se você mudou o código depois da execução, os números das linhas podem estar errados.

**Assinatura:** `python -m coverage report [options] [modules]`

**Exemplo:**

```python
# from practice/m10/coverage-options/test_boxes.py
# python -m coverage report --show-missing --include=stockroom/purchasing.py
```

**Aula:** [Cobertura de linhas e desvios](../../modules/m07/line-and-branch-coverage/README.pt-BR.md)

## Executar os exemplos

Os testes desta página deixam de fora duas linhas do `purchasing.py`: a recusa de uma quantidade desejada baixa demais, na linha 13, e o produto que não precisa de pedido, na linha 15:

```text
$ python -m pytest -q --cov=stockroom.purchasing --cov-branch --cov-report= practice/m10/coverage-options
..                                                                       [100%]
2 passed in 0.03s
```

```text
$ python -m coverage report --show-missing
Name                      Stmts   Miss Branch BrPart  Cover   Missing
---------------------------------------------------------------------
stockroom/purchasing.py      10      2      4      2    71%   13, 15
---------------------------------------------------------------------
TOTAL                        10      2      4      2    71%
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Ferramentas de debugging](../debugging-tools/README.pt-BR.md)
