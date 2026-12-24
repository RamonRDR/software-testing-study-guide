# Testes de integração rápidos e confiáveis

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar testes lentos e eliminar a dependência de rede, relógio e estado compartilhado

## Pré-requisitos

[Contratos entre camadas](../contract-between-layers/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

As pessoas deixam de executar uma suíte que demora e deixam de acreditar em uma que falha sem motivo. Os testes de integração correm os dois riscos, porque tocam em coisas fora do código. Um teste confiável controla tudo o que pode mudar o resultado dele:

- Rede: outro computador pode estar lento ou indisponível. Passe uma função que fique no lugar da chamada real.
- Relógio: a data é diferente a cada dia. Passe uma data fixa.
- Estado compartilhado: dados deixados por outro teste. Dê a cada teste o próprio arquivo ou banco.

O relógio pode enganar até em um teste curto:

```python
notify(stock, send, history, date.today())
assert notify(stock, send, history, date.today()) == []
```

Se a meia-noite chegar entre as duas linhas, a segunda chamada vê outro dia, e o teste falha. A próxima execução passa, e ninguém descobre o motivo.

O que sobra ainda pode ser lento, como um teste que inicia um processo. Marque-o com `slow`, o marcador do M01. Enquanto programa, execute os rápidos. Antes de entregar o trabalho, execute todos.

## Exemplos

A mesma conferência em duas velocidades. A segunda inicia um processo de verdade, com um limite de 30 segundos para não esperar sem fim:

```python
# practice/m05/reliable-integration/example/test_list.py
import subprocess
import sys

import pytest

from stockroom.cli import main


def test_list_in_this_process(tmp_path, capsys):
    assert main(["--db", str(tmp_path / "stock.db"), "list"]) == 0
    assert capsys.readouterr().out == ""


@pytest.mark.slow
def test_list_in_a_new_process(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), "list"],
        capture_output=True, text=True, encoding="utf-8", timeout=30)
    assert (result.returncode, result.stdout) == (0, "")
```

```bash
python -m pytest -q -m "not slow" practice/m05/reliable-integration/example
python -m pytest -q -m slow practice/m05/reliable-integration/example
```

## Resultados esperados

```text
$ python -m pytest -q -m "not slow" practice/m05/reliable-integration/example
.                                                                        [100%]
1 passed, 1 deselected in 0.02s
```

```text
$ python -m pytest -q -m slow practice/m05/reliable-integration/example
.                                                                        [100%]
1 passed, 1 deselected in 0.06s
```

Cada comando executou um teste e deixou o outro de fora, o que aparece como `deselected`. Sem `-m`, os dois são executados.

## Erros comuns

Executar um teste de novo até passar: a causa continua lá. Usar `time.sleep` para esperar algo: é lento quando a espera é longa demais, e falha quando é curta demais. Marcar com `slow` um teste que só falha às vezes: o marcador é sobre tempo, não sobre confiança. Nunca executar os lentos: pelo menos um lugar, como as verificações automáticas do projeto, precisa executar a suíte inteira.

## Segurança

Um teste que depende da rede também pode ter efeito lá fora, como enviar uma mensagem a uma pessoa real. Aqui, `daily_alert` se recusa a funcionar sem um servidor de e-mail configurado. Não configure um para fazer um teste passar.

## Atividade guiada

Esta suíte falha no seu ambiente, porque `daily_alert` tenta enviar um e-mail:

```python
# practice/m05/reliable-integration/start/test_alerts.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.alerts import daily_alert
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture(scope="module")
def history():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteHistory(connection)


@pytest.fixture
def stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


def test_alert_is_recorded(stock, history):
    daily_alert(stock, history)
    assert history.was_sent("MOU-001", date.today())


def test_alert_is_not_repeated(stock, history):
    assert daily_alert(stock, history) == []
```

Execute o verificador, sem configurar um servidor de e-mail:

```bash
python practice/check.py m05/reliable-integration
```

Reescreva a suíte com `notify(stock, send, history, today)`, a função que `daily_alert` chama. Elimine as três dependências: a rede, o relógio e o histórico compartilhado. Mantenha o SQLite, porque ele é a parte que você quer integrar. Os testes devem provar que um produto não se repete no mesmo dia e que é enviado de novo no dia seguinte. O segundo teste não poderia ser escrito com `daily_alert`. Por quê?

O verificador também executa a suíte na ordem inversa. Compare com a [resposta](../answers/README.pt-BR.md#testes-de-integração-rápidos-e-confiáveis).

## Resumo

Elimine do teste a rede, o relógio e o estado compartilhado, e mantenha a integração que você quer conferir. Marque o que ainda for lento e garanta que alguém o execute. Quando uma falha aparecer, o próximo módulo mostra como ir do relatório até a causa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Contratos entre camadas](../contract-between-layers/README.pt-BR.md)
