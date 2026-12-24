# Isolated SQLite Persistence: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

As fixtures, compartilhadas pelos dois arquivos:

```python
# practice/m09/isolated-sqlite-persistence/solution/conftest.py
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
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    return stock


@pytest.fixture
def saved_quantities(path):
    """Read the file as another program would: with a connection of its own."""
    def read():
        with closing(sqlite3.connect(path)) as other:
            return dict(other.execute("SELECT sku, quantity FROM products"))

    return read
```

O que precisa ser salvo:

```python
# practice/m09/isolated-sqlite-persistence/solution/test_saved.py
import sqlite3
from contextlib import closing

from stockroom.database import SqliteStock
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_an_added_product_is_complete_in_the_next_connection(path):
    with closing(sqlite3.connect(path)) as connection:
        SqliteStock(connection).add(CABLE)
    with closing(sqlite3.connect(path)) as connection:
        assert SqliteStock(connection).products() == [CABLE]


def test_received_units_are_saved_for_that_product_only(stock, saved_quantities):
    stock.receive("CAB-001", 5)
    assert saved_quantities() == {"CAB-001": 15, "MOU-001": 3}


def test_removed_units_are_saved_for_that_product_only(stock, saved_quantities):
    stock.remove("CAB-001", 4)
    assert saved_quantities() == {"CAB-001": 6, "MOU-001": 3}


def test_an_order_with_two_products_is_saved(stock, saved_quantities):
    stock.remove_all({"CAB-001": 4, "MOU-001": 3})
    assert saved_quantities() == {"CAB-001": 6, "MOU-001": 0}
```

O que precisa ser recusado:

```python
# practice/m09/isolated-sqlite-persistence/solution/test_refused.py
import sqlite3

import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import UnknownProduct


def test_a_repeated_sku_is_refused_and_the_first_product_stays(stock):
    first = stock.get("CAB-001")
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))
    assert stock.get("CAB-001") == first


def test_an_unknown_product_is_refused(stock):
    with pytest.raises(UnknownProduct, match="KEY-001 is not in the stock"):
        stock.receive("KEY-001", 1)


def test_an_order_that_fails_on_its_second_product_is_undone(stock, saved_quantities):
    with pytest.raises(InsufficientStock, match="MOU-001 has 3 units"):
        stock.remove_all({"CAB-001": 4, "MOU-001": 4})
    assert [product.quantity for product in stock.products()] == [10, 3]
    assert saved_quantities() == {"CAB-001": 10, "MOU-001": 3}


@pytest.mark.parametrize(("command", "message"), [
    pytest.param("UPDATE products SET quantity = -1",
                 "CHECK constraint failed", id="negative quantity"),
    pytest.param("UPDATE products SET reorder_point = -1",
                 "CHECK constraint failed", id="negative reorder point"),
    pytest.param("INSERT INTO products VALUES ('KEY-001', NULL, 1, 2)",
                 "NOT NULL constraint failed: products.name", id="missing name"),
    pytest.param("INSERT INTO products VALUES ('CAB-001', 'Copy', 1, 2)",
                 "UNIQUE constraint failed: products.sku", id="repeated sku"),
])
def test_the_table_refuses_bad_data_from_any_program(stock, connection, command, message):
    with pytest.raises(sqlite3.IntegrityError, match=message):
        connection.execute(command)
```

## Resultado esperado

```text
$ python practice/check.py m09/isolated-sqlite-persistence --solution
Tests that pass on the correct code: 11
caught  m09-database-forgets-add: an added product is lost when the connection closes
caught  database-does-not-save-receive: units received are lost when the connection closes
caught  m09-database-open-erases: opening the stock again erases the products
caught  m09-database-changes-every-row: a change to one product changes all of them
caught  m09-database-add-overwrites: adding a repeated SKU replaces the saved product
caught  database-saves-before-failing: a failed remove_all keeps the changes made before the error
caught  database-allows-negative: the table accepts a negative quantity
Planted defects caught: 7 of 7
This does not prove that the suite is complete.
```

Quando a primeira linha aparece, a suíte já passou nas duas ordens.

## Decisões

**Por que a suíte original não respondia nada.** A conexão era criada uma vez, quando o arquivo era importado, e assim cada teste precisava dos anteriores. Além disso, `:memory:` não tem um arquivo que outra conexão possa abrir. O primeiro medo não podia ser testado ali, fizessem os testes o que fizessem.

**O tablet é uma segunda conexão.** `saved_quantities` abre o arquivo com uma conexão própria e pergunta com SQL puro. Se usasse a conexão do teste, veria também mudanças que não foram salvas. Ela não usa `SqliteStock`, porque a pergunta é o que está no arquivo, para qualquer programa.

**Adicionar tem um teste sem a fixture `stock`.** Este é o defeito mais escondido. Se `add` não salva, o produto fica pendente na conexão. O próximo `receive` abre `with self._connection:` e, no fim, salva tudo o que está pendente, inclusive o produto. Por isso, um teste que adiciona, recebe e depois olha o arquivo não acha nada de errado. Este adiciona, fecha e abre de novo, sem nenhuma outra operação. Veja quais testes falham com o defeito:

```bash
python practice/check.py m09/isolated-sqlite-persistence --solution --show m09-database-forgets-add
```

Dois testes falham: este e o do pedido recusado. No segundo, os produtos da fixture ainda estão pendentes, e o rollback do pedido os leva junto.

**O pedido recusado é conferido dos dois lados.** Dois erros diferentes levam a um pedido pela metade:

- Se a mudança de cada produto é salva na hora, as duas conexões veem 6 cabos em vez de 10.
- Se não há transação nenhuma, a mudança fica pendente. A conexão que falhou vê 6, e as outras ainda veem 10. A próxima operação bem-sucedida a salvaria, sem que ninguém pedisse.

O verificador planta só o primeiro. O segundo é encontrado pela linha que usa `stock.products()`.

**A ordem dos produtos no pedido recusado importa.** O cabo vem primeiro e é válido. Se o mouse viesse primeiro, a operação falharia antes de qualquer mudança, e não haveria nada para desfazer.

**As restrições recebem SQL.** `Product` recusa -1 muito antes da tabela, então só o SQL mostra a última proteção. A mensagem diz que tipo de restrição agiu, porque `sqlite3.IntegrityError` é o mesmo tipo para todas.

**Alternativas recusadas:**

- Um banco para o módulo inteiro, limpo entre os testes. Seria um pouco mais rápido, mas a limpeza é mais uma coisa que pode falhar. Estes testes levam uma fração de segundo.
- Apagar o arquivo à mão no fim. `closing` fecha a conexão, também quando um teste falha, e o pytest apaga sozinho as pastas temporárias antigas.
- Testar todas as quantidades inválidas através do banco. As regras têm a própria suíte. Aqui, uma recusa no meio de um pedido basta para testar a transação.

## Extensões

**1. Outros erros no meio de um pedido.** O rollback não depende do tipo do erro: `with self._connection:` desfaz as mudanças quando qualquer exceção sai do bloco. Os três casos têm a mesma forma, então cabem em um teste. `CABLE` e `MOUSE` são os dois produtos da fixture:

```python
# from practice/m09/isolated-sqlite-persistence/extension/test_other_failures.py
@pytest.mark.parametrize(("second", "amount", "error"), [
    pytest.param("KEY-001", 1, UnknownProduct, id="unknown product"),
    pytest.param("MOU-001", 0, ValueError, id="zero units"),
    pytest.param("MOU-001", "2", TypeError, id="amount as text"),
])
def test_any_error_undoes_the_order(stock, second, amount, error):
    with pytest.raises(error):
        stock.remove_all({"CAB-001": 4, second: amount})
    assert stock.products() == [CABLE, MOUSE]
```

**2. O alerta depois de fechar.**

```python
# from practice/m09/isolated-sqlite-persistence/extension/test_other_failures.py
def test_an_alert_is_remembered_by_the_next_connection(connection, path):
    SqliteHistory(connection).record("MOU-001", FRIDAY)
    with closing(sqlite3.connect(path)) as other:
        assert SqliteHistory(other).was_sent("MOU-001", FRIDAY)
```

Para saber que ele pode falhar, plante o defeito à mão em uma cópia do projeto: em `record`, troque `with self._connection:` por `if True:`. A inserção continua sendo feita, mas ninguém a salva, e a segunda conexão não encontra o alerta. No uso real, o comprador receberia o mesmo alerta de novo a cada reinício.

**3. Dois programas ao mesmo tempo.** O SQLite permite um só programa escrevendo por vez. Normalmente, o segundo espera até cinco segundos e então falha com `database is locked`. A fixture desta extensão pede uma espera de zero:

```python
# from practice/m09/isolated-sqlite-persistence/extension/test_other_failures.py
@pytest.fixture
def connection(path):
    with closing(sqlite3.connect(path, timeout=0)) as connection:
        yield connection
```

O teste assume o lugar do tablet e começa a escrever com `BEGIN IMMEDIATE`, um comando que reserva na hora o direito de escrever. Tudo acontece em uma só thread, em uma ordem fixa, então não há sorte envolvida:

```python
# from practice/m09/isolated-sqlite-persistence/extension/test_other_failures.py
def test_a_change_is_refused_while_another_program_is_saving(stock, path):
    with closing(sqlite3.connect(path)) as other:
        other.execute("BEGIN IMMEDIATE")
        with pytest.raises(sqlite3.OperationalError, match="database is locked"):
            stock.receive("CAB-001", 5)
        other.rollback()
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15
```

O escritório vê um erro, e não uma quantidade errada. Depois que o tablet termina, a mesma operação funciona. `stockroom/cli.py` não trata `OperationalError`, então hoje o escritório veria um traceback. Isso é um bom assunto para uma issue, e não para uma mudança silenciosa nesta suíte.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
