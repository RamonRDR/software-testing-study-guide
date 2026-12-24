# Tested CSV Importer: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

O importador, em `solution/code/importer.py`. Ele é igual ao do pacote:

```python
# practice/m09/tested-csv-importer/solution/code/importer.py
"""Read products from a CSV file. Good rows are kept, and bad rows are reported."""
import csv
from dataclasses import dataclass

from stockroom.rules import Product

COLUMNS = ["sku", "name", "quantity", "reorder_point"]


@dataclass(frozen=True)
class Import:
    products: list
    problems: list


def read_products(path):
    """Return the valid products of the file and one problem for each bad row."""
    products, problems, seen = [], [], set()
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = csv.DictReader(file)
        if rows.fieldnames != COLUMNS:
            raise ValueError(f"{path.name} must have the columns {', '.join(COLUMNS)}")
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
    return Import(products, problems)


def _product(row):
    # DictReader fills missing cells with None and keeps extra ones under None.
    if None in row or None in row.values():
        raise ValueError(f"expected {len(COLUMNS)} columns")
    return Product(row["sku"], row["name"],
                   _whole_number("quantity", row["quantity"]),
                   _whole_number("reorder_point", row["reorder_point"]))


def _whole_number(field, text):
    try:
        return int(text)
    except ValueError:
        raise ValueError(f"{field} must be a whole number") from None
```

E a suíte dele:

```python
# practice/m09/tested-csv-importer/solution/test_importer.py
import pytest

from stockroom.importer import read_products
from stockroom.rules import Product

HEADER = "sku,name,quantity,reorder_point\n"
CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
KEYBOARD = Product("KEY-001", "Keyboard", quantity=1, reorder_point=2)


@pytest.fixture
def path(tmp_path):
    return tmp_path / "products.csv"


def test_every_row_of_a_valid_file_becomes_a_product(path):
    path.write_text(HEADER + "CAB-001,USB cable,10,4\nKEY-001,Keyboard,1,2\n",
                    encoding="utf-8")
    result = read_products(path)
    assert result.products == [CABLE, KEYBOARD]
    assert result.problems == []


@pytest.mark.parametrize("header", [
    pytest.param("sku,name,quantity\n", id="missing column"),
    pytest.param("name,sku,quantity,reorder_point\n", id="other order"),
])
def test_a_file_with_other_columns_is_refused(path, header):
    path.write_text(header, encoding="utf-8")
    with pytest.raises(ValueError, match="products.csv must have the columns"):
        read_products(path)


@pytest.mark.parametrize(("row", "problem"), [
    pytest.param("mouse,Mouse,3,5",
                 "line 3: sku must look like ABC-123", id="rule of the product"),
    pytest.param("MOU-001,Mouse,three,5",
                 "line 3: quantity must be a whole number", id="quantity in words"),
    pytest.param("MOU-001,Mouse,3,5.5",
                 "line 3: reorder_point must be a whole number", id="fraction"),
    pytest.param("MOU-001,Mouse,3", "line 3: expected 4 columns", id="missing cell"),
    pytest.param("MOU-001,Mouse,3,5,9", "line 3: expected 4 columns", id="extra cell"),
    pytest.param("CAB-001,Other cable,1,0",
                 "line 3: CAB-001 appears more than once", id="repeated sku"),
])
def test_a_bad_row_is_reported_and_its_neighbors_stay(path, row, problem):
    path.write_text(f"{HEADER}CAB-001,USB cable,10,4\n{row}\nKEY-001,Keyboard,1,2\n",
                    encoding="utf-8")
    result = read_products(path)
    assert result.products == [CABLE, KEYBOARD]
    assert result.problems == [problem]


def test_each_bad_row_has_the_line_that_an_editor_shows(path):
    path.write_text(HEADER + "mouse,Mouse,3,5\n\nKEY-001,Keyboard,one,2\n",
                    encoding="utf-8")
    assert read_products(path).problems == [
        "line 2: sku must look like ABC-123",
        "line 4: quantity must be a whole number",
    ]
```

## Resultado esperado

```text
$ python practice/check.py m09/tested-csv-importer --solution
Acceptance tests that pass on your code: 10
Tests that pass on the correct code: 10
caught  m07-import-accepts-other-columns: a file with other columns is not refused
caught  m07-import-ignores-missing-cells: a row with a missing cell stops the import
caught  m09-import-accepts-extra-cells: a row with too many cells is accepted
caught  m09-import-hides-the-field: the problem does not say which column is wrong
caught  m09-import-loses-the-reason: the problem has the line but not the reason
caught  import-reports-wrong-line: the line number of a problem is one less
caught  import-stops-at-first-problem: the rows after the first problem are lost
caught  import-keeps-repeated-sku: a repeated SKU in the file is not reported
Planted defects caught: 8 of 8
This does not prove that the suite is complete.
```

A primeira linha conta os testes de aceitação no seu importador. A segunda conta os seus próprios testes, então o seu número pode ser diferente.

## Decisões

**O número da linha vem do leitor.** A versão que você recebeu contava as linhas com `enumerate`. O `csv.DictReader` pula as linhas em branco, então, depois da primeira, todo número ficava menor do que deveria, e a pessoa corrigiria a linha errada. `rows.line_num` conta as linhas do arquivo que já foram lidas. Nenhum dos defeitos plantados tem este erro, mas um teste de aceitação procura por ele, e o último teste da suíte também.

**`None` mostra o número errado de células.** Em uma linha curta demais, o `DictReader` preenche com `None` as células que faltam. Em uma longa demais, ele guarda as células a mais em uma lista, sob a chave `None`. Por isso uma só linha de código verifica `None in row`, as chaves, e `None in row.values()`. Na versão que você recebeu, uma linha curta encerrava o programa com um `TypeError`, e uma longa era aceita sem nenhum aviso.

**O importador não repete as regras.** O formato do SKU e os limites dos números pertencem a `Product`. O importador acrescenta só o que `Product` não tem como saber: a linha, o número de células, a conversão do texto e o SKU repetido. `int("three")` já gera `ValueError`, mas a mensagem fala em "invalid literal", o que não diz nada à pessoa da loja. `_whole_number` a troca por uma com o nome da coluna.

**Só `ValueError` é capturado.** Todo problema de uma linha chega como `ValueError`. Com `except Exception`, um erro de digitação no importador viraria um "problema" de cada linha, e a loja procuraria erros em um arquivo correto.

**A linha ruim fica entre duas boas.** Com a linha ruim no fim, o defeito `import-stops-at-first-problem` passaria. A linha anterior também é necessária: ela torna possível um SKU repetido e mostra que os produtos já aceitos ficam.

**Alternativas recusadas:**

- Um arquivo com todos os problemas. Ele é mais parecido com o real, mas, quando falha, você precisa descobrir qual das linhas é a responsável.
- Verificar com `"quantity" in problems[0]`. Isso aceita um número de linha errado e um motivo sem sentido.
- Parar no primeiro problema, com uma exceção. É mais simples, e é exatamente o que fez a loja perder tempo.

## Extensões

Estes três testes descrevem detalhes que os requisitos deixam em aberto. Eles passam no importador da solução:

```python
# practice/m09/tested-csv-importer/extension/test_details.py
import pytest

from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


@pytest.fixture
def path(tmp_path):
    return tmp_path / "products.csv"


def test_a_name_with_a_line_break_uses_two_lines(path):
    path.write_text(HEADER + 'MOU-001,"Mouse\nwith cable",three,5\n', encoding="utf-8")
    assert read_products(path).problems == ["line 3: quantity must be a whole number"]


def test_a_refused_row_does_not_reserve_its_sku(path):
    path.write_text(HEADER + "CAB-001,USB cable,ten,4\nCAB-001,USB cable,10,4\n",
                    encoding="utf-8")
    result = read_products(path)
    assert [product.quantity for product in result.products] == [10]
    assert result.problems == ["line 2: quantity must be a whole number"]


def test_a_row_with_two_problems_reports_the_first(path):
    path.write_text(HEADER + "MOU-001,Mouse,three,five\n", encoding="utf-8")
    assert read_products(path).problems == ["line 2: quantity must be a whole number"]
```

**1. Um nome com quebra de linha.** O registro começa na linha 2 e termina na linha 3. `line_num` dá a última linha lida, então o problema diz linha 3. A pessoa chega ao registro certo, uma linha abaixo do começo. Para esta loja, isso basta. Se nomes com quebra de linha fossem comuns, o importador poderia guardar a linha em que cada registro começa.

**2. Uma linha recusada não reserva o SKU.** A solução coloca um SKU em `seen` só quando o produto é aceito. O texto do requisito 4 diz "uma linha boa com o mesmo SKU", então a segunda linha entra. A decisão contrária informaria dois problemas, e o segundo sumiria assim que o primeiro fosse corrigido.

**3. Um problema para cada linha.** O primeiro erro interrompe a criação do produto, então a lista tem um problema, o da quantidade. Depois da correção, a próxima execução mostra o outro. Para informar os dois, o importador teria de converter as duas células, guardar os erros e só então criar o produto. `Product` também teria de informar mais de uma regra por vez. É um pedido justo, mas é um requisito novo: primeiro mude os testes de aceitação com o time, e depois o código.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
