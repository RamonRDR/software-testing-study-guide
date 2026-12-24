# Escolher quais testes executar

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Selecionar testes por caminho, node ID e expressão, e repetir só as últimas falhas

## Pré-requisitos

[Nomes que explicam o comportamento](../test-names/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Enquanto você trabalha em uma regra, não precisa da suíte inteira a cada vez. Há três jeitos de escolher:

- **Caminho**: uma pasta ou um arquivo, como você fez até agora.
- **Node ID**: o endereço exato de um teste, `file.py::test_name`. É o texto que o pytest mostra depois de `FAILED`, então você pode copiá-lo dali.
- **Expressão**: `-k` com um pedaço de um nome. Você pode combinar pedaços com `and`, `or` e `not`, entre aspas duplas.

O quarto você já conhece, `--lf`: só os testes que falharam na última vez em que foram executados.

Uma expressão alcança mais do que parece. O `-k` procura no nome da função, mas também no nome do arquivo e das pastas dentro do projeto e nos marcadores do teste, sem diferenciar maiúsculas de minúsculas. Acrescente `--collect-only` para ver o que uma seleção inclui antes de confiar nela.

## Exemplos

A pasta de exemplo tem dois arquivos com dois testes cada. Este é o segundo. No primeiro, `test_receive.py`, os testes são `test_receive_adds_units` e `test_receive_keeps_the_original`:

```python
# practice/m01/selecting-tests/example/test_remove.py
from stockroom.rules import Product, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_takes_units():
    # Wrong on purpose: the lesson uses this failure.
    assert remove(make_cable(), 3).quantity == 8


def test_keeps_the_original():
    cable = make_cable()
    remove(cable, 3)
    assert cable.quantity == 10
```

Execute tudo e depois escolha de jeitos diferentes. A opção `--tb=no` deixa de fora os detalhes de cada falha:

```bash
python -m pytest -q --tb=no practice/m01/selecting-tests/example
python -m pytest -q practice/m01/selecting-tests/example/test_receive.py::test_receive_adds_units
python -m pytest -q --collect-only -k remove practice/m01/selecting-tests/example
python -m pytest -q -k "receive and not original" practice/m01/selecting-tests/example
python -m pytest -q --tb=no --lf practice/m01/selecting-tests/example
```

## Resultados esperados

A pasta inteira tem uma falha, e o node ID dela está no resumo:

```text
$ python -m pytest -q --tb=no practice/m01/selecting-tests/example
..F.                                                                     [100%]
=========================== short test summary info ============================
FAILED practice/m01/selecting-tests/example/test_remove.py::test_takes_units
1 failed, 3 passed in 0.01s
```

Pelo node ID, um teste é executado:

```text
$ python -m pytest -q practice/m01/selecting-tests/example/test_receive.py::test_receive_adds_units
.                                                                        [100%]
1 passed in 0.01s
```

Com `-k remove`, os dois testes de `test_remove.py` são escolhidos. Os nomes deles não contêm "remove", mas o nome do arquivo contém:

```text
$ python -m pytest -q --collect-only -k remove practice/m01/selecting-tests/example
practice/m01/selecting-tests/example/test_remove.py::test_takes_units
practice/m01/selecting-tests/example/test_remove.py::test_keeps_the_original

2/4 tests collected (2 deselected) in 0.01s
```

Com uma expressão, um teste passa e três ficam de fora. "Deselected" é a palavra para esses três:

```text
$ python -m pytest -q -k "receive and not original" practice/m01/selecting-tests/example
.                                                                        [100%]
1 passed, 3 deselected in 0.01s
```

Este último resultado está todo verde, mas a falha continua lá. O `--lf` se lembra dela, porque o teste que falhou não foi executado de novo desde então:

```text
$ python -m pytest -q --tb=no --lf practice/m01/selecting-tests/example
F                                                                        [100%]
=========================== short test summary info ============================
FAILED practice/m01/selecting-tests/example/test_remove.py::test_takes_units
1 failed in 0.01s
```

## Erros comuns

Ler "1 passed" e não ver "3 deselected" ao lado. Escrever `-k` com várias palavras e sem aspas. Usar `-k` com um pedaço curto que aparece em muitos nomes. Achar que `--lf` sem nada para repetir não executa nada: se não há falha anotada no caminho que você deu, ele executa tudo o que está ali.

## Segurança

Uma seleção só responde pelos testes que escolheu. Antes de um commit, execute a suíte inteira, com `python -m pytest -q`.

## Atividade guiada

Use a suíte do próprio projeto, que é executada quando você não dá um caminho. Escreva um comando para cada item:

1. Executar só o teste `test_remove_can_empty_the_stock`, que está em `tests/test_rules.py`.
2. Listar, sem executar, os testes de `tests/test_stock.py` que têm "remove" no nome, mas não "all".
3. Listar todos os testes sobre reposição ("restock") de `tests/test_rules.py` e `tests/test_stock.py`, com um só comando.

Depois execute `python -m pytest -q --collect-only -k stock`. A lista inclui `test_unknown_product`, que não tem "stock" no nome. Por quê? Os nomes com colchetes são um teste executado com vários valores, que o módulo M02 explica. Compare com a [resposta](../answers/README.pt-BR.md#escolher-quais-testes-executar).

## Resumo

Escolha pelo caminho, pelo node ID ou por um pedaço do nome, e olhe o que ficou de fora. A última execução é sempre a suíte inteira.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Nomes que explicam o comportamento](../test-names/README.pt-BR.md) · [Próxima: Testar exceções](../testing-exceptions/README.pt-BR.md)
