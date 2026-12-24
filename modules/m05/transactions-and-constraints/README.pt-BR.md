# Transações e restrições

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Verificar que uma operação com falha é revertida e que as restrições recusam dados ruins

## Pré-requisitos

[Um banco SQLite isolado](../sqlite-isolation/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`. Você também precisa de SQL básico: `SELECT`, `INSERT` e `UPDATE`.

## Conceitos

Um banco de dados oferece duas proteções que uma lista na memória não tem.

Uma transação é um grupo de mudanças que é salvo por completo ou não é salvo. No `sqlite3`, `with connection:` salva as mudanças quando o bloco termina bem, o que se chama commit. Quando um erro sai do bloco, ele as desfaz, o que se chama rollback.

Uma restrição (constraint) é uma regra escrita na própria tabela. O banco a aplica a qualquer programa, inclusive a um que não use o nosso código Python:

```python
# from stockroom/database.py
CREATE TABLE IF NOT EXISTS products (
    sku TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity >= 0),
    reorder_point INTEGER NOT NULL CHECK (reorder_point >= 0)
);
```

`PRIMARY KEY` recusa um SKU repetido, `NOT NULL` recusa um nome ausente, e `CHECK` recusa um número negativo. O erro é `sqlite3.IntegrityError`.

Cada proteção precisa de um teste que chegue de verdade até ela. Para testar um rollback, algo precisa ter mudado antes do erro. Para testar uma restrição, o valor ruim precisa chegar à tabela, sem ser barrado antes pelo código Python.

## Exemplos

Estes testes escrevem SQL diretamente na conexão. Aqui uma conexão basta, então o banco pode ficar na memória:

```python
# practice/m05/transactions-and-constraints/example/test_protections.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import Product


@pytest.fixture
def connection():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield connection


@pytest.fixture
def stock(connection):
    stock = SqliteStock(connection)
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    return stock


def test_an_error_undoes_the_whole_transaction(stock, connection):
    with pytest.raises(sqlite3.IntegrityError, match="UNIQUE constraint failed"):
        with connection:
            connection.execute("UPDATE products SET quantity = 7 WHERE sku = 'CAB-001'")
            connection.execute("INSERT INTO products VALUES ('MOU-001', 'Other', 1, 1)")
    assert stock.get("CAB-001").quantity == 10


def test_the_table_refuses_a_product_without_a_name(stock, connection):
    with pytest.raises(sqlite3.IntegrityError, match="NOT NULL constraint failed"):
        connection.execute("INSERT INTO products VALUES ('KEY-001', NULL, 1, 2)")
```

```bash
python -m pytest -q practice/m05/transactions-and-constraints/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m05/transactions-and-constraints/example
..                                                                       [100%]
2 passed in 0.02s
```

No primeiro teste, a quantidade já tinha mudado para 7 quando o segundo comando falhou. Como os dois estavam na mesma transação, a quantidade voltou a ser 10.

## Erros comuns

Testar o rollback com uma operação que falha no primeiro passo: não havia nada para desfazer, e o teste passa mesmo sem transação. Testar uma restrição por meio de `Product`: o código Python recusa o valor antes, com `ValueError`, e a tabela nunca é consultada. Esperar só `sqlite3.IntegrityError`: o tipo é o mesmo para todas as restrições, então confira também a mensagem. Colocar o `assert` final dentro do bloco `pytest.raises`: depois do erro, ele não é executado.

## Segurança

Nunca remova uma restrição de uma tabela real para fazer um teste ou uma importação passar. As linhas que ela recusa mostram um problema que já existe.

## Atividade guiada

`SqliteStock.remove_all` retira unidades de vários produtos, de todos ou de nenhum. Aqui, ao contrário do que acontece em `Stock`, cada produto é mudado na tabela antes de o próximo ser conferido:

```python
# from stockroom/database.py
    def remove_all(self, amounts):
        """Take units from several products, all of them or none.

        amounts maps each SKU to the units to take. An error inside the
        with block undoes every change made in it.
        """
        with self._connection:
            for sku, amount in amounts.items():
                self._save(rules.remove(self.get(sku), amount))
```

A pasta start tem as mesmas fixtures do exemplo e estes testes:

```python
# from practice/m05/transactions-and-constraints/start/test_refusals.py
def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove("MOU-001", 4)
    assert [product.quantity for product in stock.products()] == [10, 3]


def test_negative_quantity_is_refused(stock):
    with pytest.raises(ValueError):
        stock.add(Product("KEY-001", "Keyboard", quantity=-1, reorder_point=2))
```

Os nomes prometem as duas proteções, mas o verificador mostra que nenhuma é testada:

```bash
python practice/check.py m05/transactions-and-constraints
```

Para cada teste, descubra por que ele nunca chega à proteção e corrija-o. Compare com a [resposta](../answers/README.pt-BR.md#transações-e-restrições).

## Resumo

Uma transação salva tudo ou nada, e uma restrição protege a tabela de qualquer programa. Teste a primeira com um erro depois de uma mudança, e a segunda com um valor ruim enviado diretamente à tabela.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Um banco SQLite isolado](../sqlite-isolation/README.pt-BR.md) · [Próxima: Testar uma linha de comando](../command-line-tests/README.pt-BR.md)
