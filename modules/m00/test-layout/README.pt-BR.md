# Arquivos de teste e estrutura do projeto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Organizar código e testes para que o pytest encontre e importe os dois

## Pré-requisitos

[Ver um teste falhar](../watching-a-test-fail/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Encontrar os testes se chama coleta. Por padrão, o pytest entra nas pastas que recebe, abre os arquivos chamados `test_*.py` ou `*_test.py` e coleta as funções cujo nome começa com `test`. O resto é ignorado sem aviso, e um teste esquecido fica igual a um teste que não existe.

Código e testes ficam em pastas separadas, para que o produto não dependa dos testes:

```text
stockroom/
  pyproject.toml
  stockroom/
    __init__.py
    rules.py
    ...
  tests/
    test_rules.py
    ...
  practice/
    check.py
    m00/
```

O `stockroom` de fora é a pasta do projeto. O de dentro é o pacote, o código que você importa.

## Exemplos

O projeto diz ao pytest como trabalhar no arquivo `pyproject.toml`:

```toml
# pyproject.toml
[tool.pytest.ini_options]
# Run pytest from this folder: python -m pytest
testpaths = ["tests"]
pythonpath = ["."]
addopts = ["--strict-markers", "--strict-config", "--import-mode=importlib"]
xfail_strict = true
markers = ["slow: takes longer than the others"]
```

- `testpaths`: onde procurar quando você não informa um caminho. É por isso que `practice`, com testes que falham de propósito, não entra na execução normal.
- `pythonpath`: acrescenta esta pasta ao caminho de import, para que `from stockroom.rules import ...` funcione.
- `--import-mode=importlib`: permite que duas pastas tenham arquivos de teste com o mesmo nome.
- As duas opções `--strict` transformam em erro as falhas de digitação em marcadores e configurações. `xfail_strict` trata de testes marcados como falha esperada. `markers` lista os marcadores que o projeto aceita. O módulo M01 volta a eles.

Esta pasta de exemplo tem dois arquivos, `test_receive.py` e `remove_checks.py`. O primeiro tem duas conferências:

```python
# practice/m00/test-layout/example/test_receive.py
from stockroom.rules import Product, receive


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def receive_keeps_the_original():
    cable = make_cable()
    receive(cable, 5)
    assert cable.quantity == 10
```

Pergunte ao pytest o que ele encontra, sem executar nada:

```bash
python -m pytest --collect-only -q practice/m00/test-layout/example
```

## Resultados esperados

```text
$ python -m pytest --collect-only -q practice/m00/test-layout/example
practice/m00/test-layout/example/test_receive.py::test_receive_adds_units

1 test collected in 0.01s
```

Um teste em três conferências. `receive_keeps_the_original` não começa com `test`, e o arquivo `remove_checks.py` inteiro foi ignorado por causa do nome. Nada falhou, e nada avisou você.

## Erros comuns

Executar o pytest na pasta acima de `stockroom`: ele não encontra este `pyproject.toml`, e os imports falham com "No module named stockroom.rules". Confiar em "passed" sem olhar o número de testes. Chamar uma função auxiliar de `test_alguma_coisa`: o pytest vai executá-la como teste.

## Segurança

A coleta importa os arquivos de teste, então todo código fora das funções é executado, mesmo com `--collect-only`. Não deixe ali ações que mudam arquivos.

## Atividade guiada

A pasta `practice/m00/test-layout/start` tem um arquivo com duas conferências, e o pytest não encontra nenhuma:

```python
# practice/m00/test-layout/start/stock_checks.py
from stockroom.rules import Product, receive, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def test_remove_takes_units():
    assert remove(make_cable(), 3).quantity == 7
```

Sem mudar o que as conferências fazem, renomeie o que for preciso para que o pytest encontre as duas. Depois confirme:

```bash
python -m pytest --collect-only -q practice/m00/test-layout/start
python practice/check.py m00/test-layout
```

Compare com a [resposta](../answers/README.pt-BR.md#arquivos-de-teste-e-estrutura-do-projeto).

## Resumo

Os nomes decidem o que o pytest executa. Mantenha código e testes separados, execute na pasta do projeto e confira o número de testes, não só a cor.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Ver um teste falhar](../watching-a-test-fail/README.pt-BR.md) · [Próxima: O ciclo diário de testes](../daily-test-loop/README.pt-BR.md)
