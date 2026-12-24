# Cobertura de linhas e desvios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Medir a cobertura de linhas e desvios e ler as partes que faltam

## Pré-requisitos

[Encontrar o commit com git bisect](../../../modules/m06/bisecting-history/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

A cobertura diz quais partes do código foram executadas durante os testes. Ela serve sobretudo para uma pergunta: o que nenhum teste executou?

Existem duas medidas:

- **Cobertura de linhas** marca cada linha executada.
- **Cobertura de desvios** também olha as saídas de cada decisão. Um `if` tem duas: a condição é verdadeira ou é falsa. Um desvio é uma dessas saídas.

A diferença aparece em um `if` sem `else`. Quando a condição é verdadeira, todas as linhas são executadas, e a cobertura de linhas fica satisfeita. Ninguém experimentou a outra saída, em que o código pula o `if`.

O guia usa o `pytest-cov`, que já está no seu ambiente. `--cov` indica o módulo a medir e `--cov-branch` acrescenta os desvios.

## Exemplos

`label` escreve o texto de uma etiqueta de prateleira. Ela corta nomes longos e marca o estoque baixo:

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

Estes três testes executam todas as linhas dela:

```python
# practice/m07/line-and-branch-coverage/example/test_labels.py
from stockroom.labels import label
from stockroom.rules import Product


def cable(quantity):
    return Product("CAB-001", "USB cable with two metres", quantity=quantity, reorder_point=4)


def test_box_label_shows_the_units():
    assert label(cable(10), f=1) == "001 USB CABLE WITH TWO . x10"


def test_empty_shelf_is_marked():
    assert label(cable(0)) == "001 OUT USB CABLE WITH TWO ."


def test_low_stock_is_marked():
    assert label(cable(4)) == "001 * USB CABLE WITH TWO ."
```

O primeiro comando mede e guarda o resultado em um arquivo. O segundo mostra o resultado. `--cov-report=`, sem nada depois, evita que o primeiro mostre a própria tabela:

```bash
python -m pytest -q --cov=stockroom.labels --cov-branch --cov-report= practice/m07/line-and-branch-coverage/example/test_labels.py
python -m coverage report --show-missing
```

## Resultados esperados

```text
$ python -m pytest -q --cov=stockroom.labels --cov-branch --cov-report= practice/m07/line-and-branch-coverage/example/test_labels.py
...                                                                      [100%]
3 passed in 0.05s
```

```text
$ python -m coverage report --show-missing
Name                  Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------------------
stockroom/labels.py      11      0      8      2    89%   6->8, 13->15
-----------------------------------------------------------------
TOTAL                    11      0      8      2    89%
```

`Stmts` conta as linhas de código, e `Miss`, as que não foram executadas: nenhuma. `Branch` conta as saídas dos quatro `if`, e `BrPart`, as decisões que só foram para um lado. Aqui são duas, e `Missing` diz quais:

- `6->8`: o código nunca foi da linha 6 direto para a linha 8. Nenhum nome era curto o bastante para ficar inteiro.
- `13->15`: o código nunca foi da linha 13 direto para a linha 15. Nenhum produto tinha estoque suficiente.

A etiqueta mais comum, um nome curto com estoque suficiente, nunca foi testada. Se alguém trocasse aquele `elif` por `else`, todo produto com estoque seria marcado como estoque baixo, e os três testes continuariam passando. Um único teste cobre as duas saídas:

```python
# practice/m07/line-and-branch-coverage/example/test_plain_label.py
from stockroom.labels import label
from stockroom.rules import Product


def test_short_name_with_enough_stock_has_no_mark():
    mouse = Product("MOU-001", "Mouse", quantity=9, reorder_point=5)
    assert label(mouse) == "001 MOUSE"
```

```bash
python -m pytest -q --cov=stockroom.labels --cov-branch --cov-report= practice/m07/line-and-branch-coverage/example
python -m coverage report --show-missing
```

```text
$ python -m pytest -q --cov=stockroom.labels --cov-branch --cov-report= practice/m07/line-and-branch-coverage/example
....                                                                     [100%]
4 passed in 0.04s
```

```text
$ python -m coverage report --show-missing
Name                  Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------------------
stockroom/labels.py      11      0      8      0   100%
-----------------------------------------------------------------
TOTAL                    11      0      8      0   100%
```

## Erros comuns

Ler só a porcentagem: 89% não diz o que falta, e a última coluna diz. Medir sem `--cov-branch` e concluir que não falta nada: aqui a tabela mostraria 100%. Escrever um teste que só chama a função para pintar uma linha: ele também precisa de um `assert` sobre o resultado. Confundir `22` com `13->15`: o primeiro é uma linha que não foi executada, e o segundo é uma saída que ninguém usou.

## Segurança

O resultado fica em um arquivo chamado `.coverage`, na pasta em que você executa o comando. Aqui o Git o ignora, e você pode apagá-lo. Os relatórios mostram os nomes dos seus arquivos, então pense antes de publicar o de um projeto privado.

## Atividade guiada

A suíte em `practice/m07/line-and-branch-coverage/start` testa o importador de arquivos CSV com dois casos:

```python
# from practice/m07/line-and-branch-coverage/start/test_importer.py
def test_good_row_is_imported(read):
    result = read(HEADER + "CAB-001,USB cable,10,4\n")
    assert [product.sku for product in result.products] == ["CAB-001"]


def test_quantity_must_be_a_whole_number(read):
    result = read(HEADER + "CAB-001,USB cable,ten,4\n")
    assert result.problems == ["line 2: quantity must be a whole number"]
```

Meça a cobertura:

```bash
python -m pytest -q --cov=stockroom.importer --cov-branch --cov-report= practice/m07/line-and-branch-coverage/start
python -m coverage report --show-missing
```

Abra `stockroom/importer.py` em cada número da última coluna. Antes de escrever qualquer teste, anote qual conteúdo do arquivo chegaria àquela linha. Depois acrescente um teste para cada uma, com um `assert` sobre a mensagem, e termine quando o verificador encontrar os três defeitos:

```bash
python practice/check.py m07/line-and-branch-coverage
```

No dia a dia, `--cov-report=term-missing` mostra a mesma tabela no fim do comando do pytest, abaixo de uma linha com o seu sistema e a versão do Python. Compare com a [resposta](../answers/README.pt-BR.md#cobertura-de-linhas-e-desvios).

## Resumo

Meça com os desvios, vá direto à coluna do que falta e pergunte qual entrada chegaria lá. Uma linha ou uma saída nunca executada é uma regra que ninguém testou.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: O que a cobertura não prova](../what-coverage-misses/README.pt-BR.md)
