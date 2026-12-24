# Defect Hunt & Regression: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

Três relatos descrevem defeitos. O Relato 4 não: `needs_restock` diz "at or below its reorder point", ou seja, no ponto de reposição ou abaixo dele. Um mouse com 5 unidades e ponto de reposição 5 é marcado de propósito.

Estes são os testes de regressão:

```python
# practice/m09/defect-hunt-regression/solution/test_reports.py
"""Regression tests for the reports of the week."""
import sqlite3
from contextlib import closing

import pytest

from stockroom.cli import main
from stockroom.database import SqliteStock
from stockroom.rules import Product

DELIVERY = """\
sku,name,quantity,reorder_point
CAB-001,USB cable,10,4
KEY-001,Keyboard,1,2
"""


@pytest.fixture
def run(tmp_path, capsys):
    """Run a command on one database. Return the code, the output and the errors."""
    def run(*arguments):
        code = main(["--db", str(tmp_path / "stock.db"), *arguments])
        return code, *capsys.readouterr()
    return run


@pytest.fixture
def import_text(run, tmp_path):
    """Write the text to a CSV file and import it."""
    def import_text(text):
        path = tmp_path / "delivery.csv"
        path.write_text(text, encoding="utf-8")
        return run("import", str(path))
    return import_text


def test_a_good_file_is_imported(import_text):
    assert import_text(DELIVERY) == (0, "2 products added\n", "")


def test_a_corrected_row_is_imported_after_the_wrong_one(import_text, run):
    header = "sku,name,quantity,reorder_point\n"
    code, output, errors = import_text(header + "KEY-001,Keyboard,x,2\nKEY-001,Keyboard,1,2\n")
    assert (code, output) == (1, "1 products added\n")
    assert errors == "line 2: quantity must be a whole number\n"
    assert run("list")[1] == "KEY-001      1  Keyboard  restock\n"


def test_a_removal_changes_only_its_sku_when_names_are_equal():
    black = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    white = Product("CAB-002", "USB cable", quantity=8, reorder_point=4)
    with closing(sqlite3.connect(":memory:")) as connection:
        stock = SqliteStock(connection)
        stock.add(black)
        stock.add(white)
        stock.remove("CAB-002", 1)
        assert stock.get("CAB-001") == black
        assert stock.get("CAB-002").quantity == 7


def test_a_known_sku_alone_gives_exit_code_1(import_text):
    import_text(DELIVERY)
    code, output, errors = import_text("sku,name,quantity,reorder_point\nCAB-001,USB cable,10,4\n")
    assert (code, output) == (1, "0 products added\n")
    assert errors == "CAB-001 is already in the stock\n"
```

**Relato 1.** O caso reduzido tem duas linhas, a errada e a boa, com o mesmo SKU. Trocar o nome ou retirar o cabo não faz diferença. Sem a linha errada, a boa entra. O código marcava o SKU como visto antes de saber se a linha era boa. O módulo diz que as linhas boas são mantidas, então só uma linha boa pode marcar o seu SKU. Em `code/importer.py`:

```python
# from practice/m09/defect-hunt-regression/solution/code/importer.py
        for row in rows:
            try:
                product = _product(row)
                if product.sku in seen:
                    raise ValueError(f"{product.sku} appears more than once")
            except ValueError as error:
                problems.append(f"line {rows.line_num}: {error}")
            else:
                seen.add(product.sku)
                products.append(product)
```

**Relato 2.** O caso reduzido tem dois produtos com o mesmo nome. O nome mais longo e o mouse são irrelevantes, e o dia cheio também. A mudança era salva pelo nome, mas só o SKU identifica um produto. Em `code/database.py`:

```python
# from practice/m09/defect-hunt-regression/solution/code/database.py
    def _save(self, product):
        self._connection.execute("UPDATE products SET quantity = ? WHERE sku = ?",
                                 (product.quantity, product.sku))
```

**Relato 3.** O caso reduzido tem um produto, importado duas vezes. O código de saída só olhava os problemas do arquivo e esquecia os que aparecem quando cada produto é adicionado. A docstring diz que qualquer problema dá o código de saída 1. A última linha de `code/cli.py`:

```python
# from practice/m09/defect-hunt-regression/solution/code/cli.py
    return 1 if problems else 0
```

As outras linhas dos três módulos não mudam.

**Resposta ao Relato 4**, por exemplo: "A lista está seguindo a regra do projeto: um produto precisa de reposição quando está no ponto de reposição ou abaixo dele. Com 5 unidades, ainda dá tempo de comprar antes que a prateleira fique vazia. Se você quer o aviso só com 4 unidades, mude o ponto de reposição do mouse para 4. Se a regra deve mudar para todos os produtos, podemos conversar com a equipe."

## Resultado esperado

```text
$ python practice/check.py m09/defect-hunt-regression --solution
Acceptance tests that pass on your code: 5
Tests that pass on the correct code: 4
caught  m09-import-refuses-corrected-row: a good row is refused after a bad row with the same SKU
caught  m09-database-changes-same-name: a change reaches every product with the same name
caught  m09-import-hides-known-sku: a product that is already in the stock does not change the exit code
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Este é o teste do Relato 2 quando o defeito volta:

```text
$ python practice/check.py m09/defect-hunt-regression --solution --show m09-database-changes-same-name
..F.                                                                     [100%]
=================================== FAILURES ===================================
___________ test_a_removal_changes_only_its_sku_when_names_are_equal ___________
suite/test_reports.py:58: in test_a_removal_changes_only_its_sku_when_names_are_equal
    assert stock.get("CAB-001") == black
E   AssertionError: assert Product(sku='...order_point=4) == Product(sku='...order_point=4)
E     
E     Omitting 3 identical items, use -vv to show
E     Differing attributes:
E     ['quantity']
E     
E     Drill down into differing attribute quantity:
E       quantity: 7 != 10
=========================== short test summary info ============================
FAILED suite/test_reports.py::test_a_removal_changes_only_its_sku_when_names_are_equal
1 failed, 3 passed in 0.04s
```

A mensagem mostra o cabo preto com 7 unidades em vez de 10, como no relato: um produto em que ninguém mexeu.

## Decisões

**Os testes usam o nível em que o relato aconteceu, menos um.** Os Relatos 1 e 3 tratam de um comando, da saída dele e do código de saída, então os testes chamam `main`. Para o Relato 2, um teste com `SqliteStock` é mais curto, e a mensagem mostra os dois produtos lado a lado. O mesmo teste pela linha de comando também estaria certo.

**O caso do Relato 1 usa `x` no lugar da célula vazia.** Qualquer quantidade inválida mostra o defeito. Uma célula vazia, como no relato, serve do mesmo jeito. O que importa é que a linha seja recusada pelo seu próprio motivo.

**Os testes comparam toda a saída de erros.** Só com o código de saída, o teste do Relato 1 passaria mesmo com o defeito, porque o arquivo tem uma linha errada nos dois casos.

**Recusado: retirar a verificação de SKUs repetidos.** O Relato 1 desapareceria, e duas linhas boas com o mesmo SKU entrariam em silêncio. O teste de aceitação tem uma terceira linha por esse motivo.

**Recusado: uma condição para produtos com nomes iguais.** Ela trataria o exemplo e manteria a causa, que é identificar um produto por algo que pode se repetir.

## Extensões

1. No Relato 1, uma suíte com uma linha boa repetida e com uma linha errada de outro SKU, mas nunca com as duas coisas no mesmo SKU. No Relato 2, uma suíte em que todos os produtos têm nomes diferentes, o que parece natural e esconde o defeito. No Relato 3, uma suíte com os dois tipos de problema na mesma importação, de modo que um tipo esconde o outro. Nos três, cada condição é testada, e falta a combinação ou o caso separado.
2. Neste código, `receive` e `remove` salvam pela mesma função, então um teste já falha se o defeito voltar. Um segundo acrescentaria pouco agora. Se alguém separar as duas operações depois, ele acrescentaria proteção. As duas decisões são boas quando o motivo está escrito. Os testes de aceitação conferem as duas, porque não têm como saber de que jeito você escreveu o código.
3. Primeiro, a decisão por escrito, com quem a pediu. Depois o teste do limite, atualizado para a nova regra e visto falhando. Depois `needs_restock` e sua docstring. Depois os outros lugares que repetem a regra em palavras, como a documentação, e `label`, que compara os números por conta própria e ficaria com a regra antiga.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
