# Um banco SQLite isolado

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Dar a cada teste seu próprio banco SQLite, com schema e dados conhecidos

## Pré-requisitos

[Arquivos e importação de CSV](../files-and-csv/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`. Você também precisa de SQL básico: `SELECT`, `INSERT` e `UPDATE`.

## Conceitos

O SQLite guarda um banco de dados inteiro em um arquivo, e o Python o usa sem instalar nada, pelo módulo `sqlite3`. Uma conexão é uma conversa aberta com esse banco.

Dê a cada teste o próprio banco, com duas coisas conhecidas de antemão:

- O schema, que é a definição das tabelas. `SqliteStock(connection)` cria as tabelas que faltam. Deixe que ele faça isso nos testes também. Uma cópia do schema no teste acabaria ficando diferente do verdadeiro.
- Os dados. A fixture acrescenta alguns produtos, e não há mais nada lá.

Com `tmp_path`, o banco é um arquivo novo para cada teste. Existe também o nome especial `":memory:"`, que cria um banco na memória que desaparece quando a conexão fecha. É prático, mas cada conexão a `":memory:"` recebe um banco diferente.

Essa diferença importa. Uma conexão vê as próprias mudanças mesmo antes de serem salvas. Para saber se algo foi salvo de verdade, abra uma segunda conexão com o mesmo arquivo.

## Exemplos

A fixture `path` dá o arquivo, `connection` o abre e fecha, e `stock` coloca os dados. O primeiro teste muda uma quantidade sem salvar e depois a olha dos dois lados:

```python
# practice/m05/sqlite-isolation/example/test_own_database.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import Product


@pytest.fixture
def path(tmp_path):
    return tmp_path / "stock.db"


@pytest.fixture
def connection(path):
    with closing(sqlite3.connect(path)) as connection:
        yield connection


@pytest.fixture
def stock(connection):
    stock = SqliteStock(connection)
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    return stock


def test_a_change_that_was_not_saved_is_invisible_to_others(stock, connection, path):
    connection.execute("UPDATE products SET quantity = 15 WHERE sku = 'CAB-001'")
    assert stock.get("CAB-001").quantity == 15
    with closing(sqlite3.connect(path)) as other:
        assert SqliteStock(other).get("CAB-001").quantity == 10


def test_the_next_test_has_the_original_data(stock):
    assert stock.get("CAB-001").quantity == 10
```

```bash
python -m pytest -q practice/m05/sqlite-isolation/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m05/sqlite-isolation/example
..                                                                       [100%]
2 passed in 0.03s
```

A conexão que fez a mudança lê 15. A outra, no mesmo arquivo, ainda lê 10. Um teste que só perguntasse à primeira conexão diria que tudo foi salvo.

O segundo teste começa de novo com 10, em um arquivo novo.

## Erros comuns

Achar que `with sqlite3.connect(path) as connection` fecha a conexão: ele salva ou desfaz as mudanças, mas deixa a conexão aberta. Use `closing`. No Windows, um arquivo aberto não pode ser apagado. Usar `":memory:"` para testar se os dados foram salvos: uma segunda conexão veria um banco vazio. "ScopeMismatch" com `tmp_path`: ela tem escopo `function`, então uma fixture que a usa não pode ter um escopo maior.

## Segurança

O caminho do banco deve vir sempre da fixture. Nunca o leia, em um teste, da configuração do programa: um dia ela poderia apontar para o banco real.

## Atividade guiada

Estes dois testes passam, mas compartilham um banco na memória:

```python
# practice/m05/sqlite-isolation/start/test_database.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import Product


@pytest.fixture(scope="module")
def connection():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield connection


@pytest.fixture(scope="module")
def stock(connection):
    stock = SqliteStock(connection)
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    return stock


def test_products_are_in_sku_order(stock):
    assert [product.quantity for product in stock.products()] == [10, 3]


def test_receive_adds_units(stock):
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15
```

Execute o verificador, que aqui também executa os testes na ordem inversa:

```bash
python practice/check.py m05/sqlite-isolation
```

Primeiro, dê a cada teste o próprio banco e execute o verificador de novo. Um defeito ainda passa sem ser encontrado: as unidades recebidas não são salvas. Por que o teste não o vê, se lê a quantidade depois de `receive`? Mude o que for preciso para encontrá-lo. Compare com a [resposta](../answers/README.pt-BR.md#um-banco-sqlite-isolado).

## Resumo

Cada teste cria o próprio banco, com o schema verdadeiro e alguns produtos conhecidos, e o fecha no fim. Para provar que algo foi salvo, leia com outra conexão.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Arquivos e importação de CSV](../files-and-csv/README.pt-BR.md) · [Próxima: Transações e restrições](../transactions-and-constraints/README.pt-BR.md)
