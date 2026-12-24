# Testar uma linha de comando

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Verificar a saída, o fluxo de erro e o código de saída de um comando

## Pré-requisitos

[Transações e restrições](../transactions-and-constraints/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um comando dá três resultados, e outros programas dependem de cada um deles:

- A saída, ou stdout: o texto que foi pedido. Ela pode ser salva em um arquivo ou passada a outro programa.
- O fluxo de erro, ou stderr: mensagens sobre problemas, separadas da saída.
- O código de saída: um número, em que 0 significa sucesso e qualquer outro significa que algo deu errado. Um script lê esse número, não o texto.

Uma boa linha de comando tem pouco código em volta de uma função. No Stockroom, `main(arguments)` recebe uma lista de textos, imprime e devolve o código de saída. Um teste pode chamá-la como qualquer outra função. `capsys` é uma fixture do pytest que captura o que é impresso: `capsys.readouterr()` devolve um objeto com `out` e `err`.

Um teste no mesmo processo é rápido, mas não passa pelo pequeno arquivo que inicia o programa:

```python
# from stockroom/__main__.py
from stockroom.cli import main

raise SystemExit(main())
```

Para essa parte, basta um teste que inicie um processo de verdade.

## Exemplos

O primeiro arquivo chama `main` diretamente:

```python
# practice/m05/command-line-tests/example/test_in_process.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.cli import main
from stockroom.database import SqliteStock
from stockroom.rules import Product


@pytest.fixture
def db(tmp_path):
    path = str(tmp_path / "stock.db")
    with closing(sqlite3.connect(path)) as connection:
        SqliteStock(connection).add(
            Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    return path


def test_receive_shows_the_new_quantity(db, capsys):
    code = main(["--db", db, "receive", "CAB-001", "5"])
    captured = capsys.readouterr()
    assert captured.out == "CAB-001 now has 15 units\n"
    assert captured.err == ""
    assert code == 0
```

O segundo inicia um novo Python com `subprocess.run`. `sys.executable` é o caminho do Python que está executando os testes, então o novo processo tem os mesmos pacotes. `python -m stockroom` encontra o projeto porque o terminal está na pasta `stockroom`:

```python
# practice/m05/command-line-tests/example/test_process.py
import subprocess
import sys


def test_list_of_an_empty_stock(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), "list"],
        capture_output=True, text=True, encoding="utf-8")
    assert (result.returncode, result.stdout, result.stderr) == (0, "", "")
```

```bash
python -m pytest -q practice/m05/command-line-tests/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m05/command-line-tests/example
..                                                                       [100%]
2 passed in 0.09s
```

O primeiro teste compara os três resultados separadamente. No segundo, `returncode` é o código de saída que o sistema operacional recebeu.

## Erros comuns

Juntar a saída e os erros em um só texto: o teste não percebe quando uma mensagem vai para o lugar errado. Conferir a mensagem e esquecer o código: um script continuaria como se nada tivesse acontecido. Escrever `"python"` em vez de `sys.executable`: pode ser outro Python, sem os pacotes. Chamar `main` com argumentos que o `argparse`, o módulo do Python que os lê, não aceita, como `many` no lugar da quantidade: ele gera `SystemExit` com o código 2, então use `pytest.raises(SystemExit)`.

## Segurança

Passe o comando como uma lista, como no exemplo, e não como um só texto para um shell. Sempre dê a `--db` um caminho dentro de `tmp_path`, para que um teste nunca mude o seu estoque.

## Atividade guiada

Este teste confere um comando recusado:

```python
# practice/m05/command-line-tests/start/test_refused_command.py
from stockroom.cli import main


def test_unknown_product_is_refused(tmp_path, capsys):
    main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"])
    captured = capsys.readouterr()
    assert "KEY-001 is not in the stock" in captured.out + captured.err
```

Execute o verificador:

```bash
python practice/check.py m05/command-line-tests
```

Os dois primeiros defeitos estão em `main`: o erro vai para a saída, e o código é 0. Corrija o teste para encontrar os dois. O terceiro está no arquivo que inicia o programa, e `main` ainda devolve o número certo. Acrescente um segundo teste para encontrá-lo. Compare com a [resposta](../answers/README.pt-BR.md#testar-uma-linha-de-comando).

## Resumo

Confira a saída, o fluxo de erro e o código de saída, cada um separadamente. Chame `main` em quase todos os casos, e inicie um processo de verdade uma vez, para testar o início do programa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Transações e restrições](../transactions-and-constraints/README.pt-BR.md) · [Próxima: Testar uma API pequena](../api-tests/README.pt-BR.md)
