# Respostas do M05

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respostas das atividades guiadas do M05. Tente cada atividade antes. Quando a pergunta é aberta, o texto diz o que uma boa resposta precisa ter.

## Escolher o nível do teste

Parte 1:

| Defeito | `tests/test_rules.py` | `tests/test_database.py` |
|---|---|---|
| `restock-ignores-reorder-point` | encontra | não encontra |
| `remove-rejects-last-unit` | encontra | encontra |
| `database-products-unordered` | não encontra | encontra |

O primeiro defeito precisa de um produto exatamente no ponto de reposição. Os testes do banco não têm nenhum, e não precisam ter: esse caso pertence à regra. O terceiro não está em nenhuma regra, então só um teste com o banco consegue vê-lo.

As duas suítes encontram `remove-rejects-last-unit`, porque um teste do banco retira todos os três mouses. O relatório das regras é mais rápido de usar: o teste se chama `test_remove_can_empty_the_stock`, e a falha está na primeira chamada. No outro, o teste é sobre salvar, e o erro atravessa três funções de `database.py` e `rules.py` antes da causa.

Parte 2:

1. Unitário. É um cálculo, e tem muitos casos.
2. Integração. O risco está em gravar o arquivo e lê-lo de novo.
3. Integração. O risco está em como o programa e o arquivo combinam as colunas.

Uma boa resposta dá nome ao risco em cada caso, e não só ao nível.

## Arquivos e importação de CSV

```python
# practice/m05/files-and-csv/solution/test_partial_file.py
from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


def test_bad_rows_are_reported_and_the_good_ones_stay(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(
        HEADER
        + "CAB-001,USB cable,10,4\n"
        + "MOU-001,Mouse,three,5\n"
        + "CAB-001,Another cable,1,0\n"
        + "KEY-001,Keyboard,1,2\n",
        encoding="utf-8")
    result = read_products(path)
    assert [product.sku for product in result.products] == ["CAB-001", "KEY-001"]
    assert result.problems == [
        "line 3: quantity must be a whole number",
        "line 4: CAB-001 appears more than once",
    ]
```

```text
$ python practice/check.py m05/files-and-csv --solution
Tests that pass on the correct code: 1
caught  import-stops-at-first-problem: the rows after the first problem are lost
caught  import-reports-wrong-line: the line number of a problem is one less
caught  import-keeps-repeated-sku: a repeated SKU in the file is not reported
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Uma linha ruim no fim não mostra se o importador continuou, então agora há um teclado depois das linhas ruins. O número de problemas estava certo mesmo com a linha errada, e só o texto mostra a diferença. O SKU repetido precisa de uma linha própria, porque o primeiro teste não tinha nenhum.

Um teste separado para o SKU repetido também é uma boa resposta. O que importa é ter uma linha boa depois de uma ruim, o texto completo dos problemas e os SKUs dos produtos que entraram.

## Um banco SQLite isolado

```python
# practice/m05/sqlite-isolation/solution/test_database.py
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


def test_products_are_in_sku_order(stock):
    assert [product.quantity for product in stock.products()] == [10, 3]


def test_received_units_are_saved(stock, path):
    stock.receive("CAB-001", 5)
    with closing(sqlite3.connect(path)) as other:
        assert SqliteStock(other).get("CAB-001").quantity == 15
```

```text
$ python practice/check.py m05/sqlite-isolation --solution
Tests that pass on the correct code: 2
caught  database-does-not-save-receive: units received are lost when the connection closes
caught  database-products-unordered: products come in the order they were added
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Na pasta start, o teste de recebimento mudava os cabos para 15 também para o teste da ordem, quando era executado primeiro.

Depois de dar a cada teste o próprio banco, o defeito ainda não era encontrado porque `stock.get` usava a mesma conexão que fez a mudança. Uma conexão vê as próprias mudanças mesmo quando elas não foram salvas. Ler com outra conexão, em um arquivo, mostra só o que foi salvo. Com `":memory:"`, a segunda conexão abriria outro banco, vazio, então o arquivo é necessário aqui.

## Transações e restrições

```python
# from practice/m05/transactions-and-constraints/solution/test_refusals.py
def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert [product.quantity for product in stock.products()] == [10, 3]


def test_the_table_refuses_a_negative_quantity(stock, connection):
    with pytest.raises(sqlite3.IntegrityError, match="CHECK constraint failed"):
        connection.execute("UPDATE products SET quantity = -1 WHERE sku = 'CAB-001'")
```

```text
$ python practice/check.py m05/transactions-and-constraints --solution
Tests that pass on the correct code: 2
caught  database-saves-before-failing: a failed remove_all keeps the changes made before the error
caught  database-allows-negative: the table accepts a negative quantity
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

O primeiro teste pedia um só produto, e `rules.remove` o recusava antes de qualquer mudança. Sem nada para desfazer, uma versão sem rollback dá o mesmo resultado. Agora os cabos saem primeiro, e a recusa dos mouses precisa trazê-los de volta. A ordem importa: com os mouses primeiro, o teste voltaria a não encontrar o defeito.

No segundo teste, o erro vinha de `Product`, antes do banco. O novo teste envia o valor diretamente à tabela. Uma boa resposta explica, para cada teste, onde a operação era barrada antes.

## Testar uma linha de comando

```python
# practice/m05/command-line-tests/solution/test_refused_command.py
import subprocess
import sys

from stockroom.cli import main


def test_unknown_product_is_refused(tmp_path, capsys):
    code = main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"])
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == "error: KEY-001 is not in the stock\n"
    assert code == 1


def test_the_process_ends_with_the_code_of_the_command(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom",
         "--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"],
        capture_output=True, text=True, encoding="utf-8")
    assert result.returncode == 1
```

```text
$ python practice/check.py m05/command-line-tests --solution
Tests that pass on the correct code: 2
caught  cli-errors-in-output: refused operations write the error to the normal output
caught  cli-always-succeeds: a refused operation ends with exit code 0
caught  m05-process-loses-exit-code: the process ends with exit code 0 after a refusal
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

O teste antigo juntava a saída e os erros, então não importava onde a mensagem aparecia, e ignorava o valor que `main` devolvia.

O terceiro defeito troca `raise SystemExit(main())` por `main()`. A função ainda devolve 1, mas ninguém repassa o número ao sistema operacional, e o processo termina com 0. Nenhum teste que chama `main` diretamente consegue ver isso.

## Testar uma API pequena

```python
# from practice/m05/api-tests/solution/test_refusals.py
def test_removal_above_the_stock_is_refused(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 11})
    assert response.status_code == 409
    assert response.json() == {"detail": "CAB-001 has 10 units, cannot remove 11"}


def test_zero_units_is_an_invalid_request(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 0})
    assert response.status_code == 422
```

```text
$ python practice/check.py m05/api-tests --solution
Tests that pass on the correct code: 2
caught  api-refusal-is-404: an order above the stock answers 404 instead of 409
caught  m05-api-hides-reason: the refusal does not say how many units there are
caught  api-accepts-zero: the API passes zero units on to the stock
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Com `!= 200`, os status 404 e 409 pareciam iguais. A mensagem no corpo é o que diz à pessoa quantas unidades há.

Com `api-accepts-zero`, o teste falha com `ValueError: amount must be at least 1`, e nenhuma resposta chega. A API deixou o 0 passar, a regra o recusou, e a aplicação não trata esse erro. O `TestClient` repassa a exceção ao teste. Um cliente real receberia um 500, como se o servidor tivesse quebrado, quando o erro estava na requisição.

## Contratos entre camadas

Os testes não mudam. Esta é a fixture:

```python
# from practice/m05/contract-between-layers/solution/test_stock_contract.py
@pytest.fixture(params=["memory", "sqlite"])
def stock(request):
    if request.param == "memory":
        yield Stock()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteStock(connection)
```

No começo, o arquivo agora também importa `sqlite3`, `closing` e `SqliteStock`.

```text
$ python practice/check.py m05/contract-between-layers --solution
Tests that pass on the correct code: 6
caught  add-replaces-product: adding a repeated SKU replaces the product
caught  database-products-unordered: products come in the order they were added
caught  database-saves-before-failing: a failed remove_all keeps the changes made before the error
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Três testes viraram seis. `add-replaces-product` está em `Stock`, e os outros dois estão em `SqliteStock`, então uma suíte com um só dos lados não consegue encontrar todos.

1. Sim. Quem usa um estoque pode esperar esse erro de qualquer um dos dois.
2. Não. Um `Stock` na memória nunca prometeu isso. Pertence aos testes do banco.
3. Não. A tabela é um detalhe de `SqliteStock`. Nos dois, o código já recusa uma quantidade negativa em `Product`, e essa regra tem os próprios testes.

## Testes de integração rápidos e confiáveis

```python
# practice/m05/reliable-integration/solution/test_alerts.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock

FRIDAY = date(2027, 1, 15)
SATURDAY = date(2027, 1, 16)


@pytest.fixture
def history():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteHistory(connection)


@pytest.fixture
def stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


@pytest.fixture
def messages():
    return []


@pytest.fixture
def send(messages):
    return lambda subject, text: messages.append((subject, text))


def test_alert_is_not_repeated_on_the_same_day(stock, history, send, messages):
    assert notify(stock, send, history, FRIDAY) == ["MOU-001"]
    assert notify(stock, send, history, FRIDAY) == []
    assert messages == [("Products to restock: 1", "MOU-001")]


def test_alert_is_sent_again_on_the_next_day(stock, history, send):
    notify(stock, send, history, FRIDAY)
    assert notify(stock, send, history, SATURDAY) == ["MOU-001"]
```

```text
$ python practice/check.py m05/reliable-integration --solution
Tests that pass on the correct code: 2
caught  alert-repeats: the same product is sent again on the same day
caught  history-ignores-day: an alert counts for every day
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

- Rede: `send` coloca a mensagem em uma lista.
- Relógio: `FRIDAY` e `SATURDAY` são fixas.
- Estado compartilhado: sem `scope="module"`, cada teste tem o próprio histórico. É por isso que o primeiro teste agora faz as duas chamadas. Antes, o segundo teste dependia do que o primeiro tinha registrado.

`daily_alert` pergunta a data ao relógio, e o relógio só dá o dia de hoje. Para ver o dia seguinte, o teste teria de esperar por ele, ou substituir um nome dentro do módulo, como no M04. Com `notify`, o dia é só um argumento.

Uma boa resposta mantém `SqliteHistory`. Com um fake no lugar dele, a suíte não encontraria `history-ignores-day`, porque esse defeito está no SQL.

[Voltar ao guia](../../../docs/localized/README.pt-BR.md)
