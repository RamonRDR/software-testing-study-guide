# Respostas do M06

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respostas das atividades guiadas do M06. Tente cada atividade antes. Quando a pergunta é aberta, o texto diz o que uma boa resposta precisa ter.

## Ler um traceback

```text
$ python -m pytest -q --tb=short practice/m06/reading-tracebacks/start
F                                                                        [100%]
=================================== FAILURES ===================================
__________________________ test_one_line_for_each_sku __________________________
practice/m06/reading-tracebacks/start/test_stock_lines.py:23: in stock_lines
    lines.append(f"{sku}: {stock.get(sku).quantity} units")
                           ^^^^^^^^^^^^^^
stockroom/stock.py:24: in get
    raise UnknownProduct(f"{sku} is not in the stock")
E   stockroom.stock.UnknownProduct:  MOU-001 is not in the stock

During handling of the above exception, another exception occurred:
practice/m06/reading-tracebacks/start/test_stock_lines.py:31: in test_one_line_for_each_sku
    assert stock_lines(make_stock(), skus) == ["CAB-001: 10 units", "MOU-001: 3 units"]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
practice/m06/reading-tracebacks/start/test_stock_lines.py:25: in stock_lines
    lines.append("not found: " + error)
                 ^^^^^^^^^^^^^^^^^^^^^
E   TypeError: can only concatenate str (not "UnknownProduct") to str
=========================== short test summary info ============================
FAILED practice/m06/reading-tracebacks/start/test_stock_lines.py::test_one_line_for_each_sku
1 failed in 0.03s
```

1. `UnknownProduct`, lançada em `stockroom/stock.py`. A mensagem tem dois espaços antes de `MOU-001`: o próprio SKU começa com um espaço.
2. "During handling" significa que o código que tratava o produto desconhecido também falhou. O `TypeError` não explica o primeiro problema. É outro.
3. `read_skus` deixa no SKU o espaço depois da vírgula. `stock_lines` junta um texto e uma exceção, o que o Python não permite.

```python
# from practice/m06/reading-tracebacks/solution/test_stock_lines.py
def read_skus(text):
    """Return the SKUs of a list separated by commas."""
    return [sku.strip() for sku in text.split(",")]


def stock_lines(stock, skus):
    """Return one line for each SKU, also for the unknown ones."""
    lines = []
    for sku in skus:
        try:
            lines.append(f"{sku}: {stock.get(sku).quantity} units")
        except UnknownProduct as error:
            lines.append(f"not found: {error}")
    return lines
```

```python
# from practice/m06/reading-tracebacks/solution/test_stock_lines.py
def test_an_unknown_sku_has_a_line_too():
    assert stock_lines(make_stock(), ["KEY-001"]) == ["not found: KEY-001 is not in the stock"]
```

```text
$ python -m pytest -q practice/m06/reading-tracebacks/solution
..                                                                       [100%]
2 passed in 0.02s
```

Sem o teste novo, o defeito de `stock_lines` continuaria escondido. Com `read_skus` corrigida, o teste original encontra os dois produtos e nunca chega ao `except`. Corrigir só `stock_lines` também não basta: o teste receberia uma linha "not found" para um mouse que existe.

## Depurar com pdb

Estes são os valores nas três paradas:

```text
('CAB-001', ['CAB-001', 'HUB-001', 'KEY-001', 'MOU-001'])
('KEY-001', ['HUB-001', 'KEY-001', 'MOU-001'])
('MOU-001', ['HUB-001', 'KEY-001', 'MOU-001'])
```

O laço nunca visita `HUB-001`. Depois que `CAB-001` é retirado, todos os outros andam uma posição para a esquerda. O hub vai para a primeira posição, que o laço já leu, e o laço continua na segunda, onde agora está o teclado. A função muda a mesma lista que está lendo.

Criar uma lista nova evita o problema, e a lista de quem chamou fica como estava:

```python
# from practice/m06/debugging-with-pdb/solution/test_only_low.py
def only_low(stock, skus):
    """Return the SKUs that need restock, in the same order."""
    low = stock.to_restock()
    return [sku for sku in skus if sku in low]
```

```text
$ python practice/check.py m06/debugging-with-pdb --solution
Tests that pass on the correct code: 1
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  restock-always: every product needs restock
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Percorrer uma cópia, com `for sku in list(skus):`, também passa. Uma boa resposta explica o produto pulado pela mudança na lista, e não por um ponto de reposição errado.

## Logs e saída capturada

```python
# from practice/m06/logs-and-captured-output/solution/test_failed_alert.py
def test_a_failed_alert_is_logged_as_an_error(caplog):
    notify(make_stock(), broken_send, FakeHistory(), FRIDAY)
    [record] = caplog.records
    assert record.levelno == logging.ERROR
    assert "MOU-001" in record.getMessage()
    assert "server is down" in record.getMessage()
```

No começo, o arquivo agora também importa `logging`.

```text
$ python practice/check.py m06/logs-and-captured-output --solution
Tests that pass on the correct code: 2
caught  alert-hides-failure: a failed alert leaves no record in the log
caught  m06-failure-logged-as-warning: a failed alert is logged as a warning, not as an error
caught  m06-failure-without-reason: the log of a failed alert does not say why it failed
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

O nível importa porque uma pessoa pode procurar só os erros. O produto e o motivo dizem a ela o que fazer. O teste não precisa de `caplog.set_level`: `ERROR` está acima de `WARNING`, então o Python não o ignora. Uma boa resposta confere o nível, o SKU e o motivo, e não copia a mensagem inteira.

## Reproduzir um defeito

O arquivo começa com três bytes que você não vê em um editor: `\xef\xbb\xbf`. Eles são a marca do UTF-8, que alguns programas escrevem no começo de um arquivo. A versão anterior os lia como parte da primeira coluna, então o nome dela não era `sku`. Quando o texto foi copiado para um arquivo novo, a marca ficou para trás.

Em Python, a codificação `utf-8-sig` escreve a marca:

```python
# from practice/m06/reproducing-a-defect/solution/test_supplier_file.py
def test_a_file_that_starts_with_the_utf_8_mark_is_imported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(TEXT, encoding="utf-8-sig")
    assert [product.sku for product in read_products(path).products] == ["CAB-001"]
```

```text
$ python practice/check.py m06/reproducing-a-defect --solution
Tests that pass on the correct code: 1
caught  m06-supplier-file-refused: the file of the supplier is refused, as in the report
Planted defects caught: 1 of 1
This does not prove that the suite is complete.
```

Com o defeito, a mensagem é a do relato:

```text
$ python practice/check.py m06/reproducing-a-defect --solution --show m06-supplier-file-refused
F                                                                        [100%]
=================================== FAILURES ===================================
___________ test_a_file_that_starts_with_the_utf_8_mark_is_imported ____________
suite/test_supplier_file.py:10: in test_a_file_that_starts_with_the_utf_8_mark_is_imported
    assert [product.sku for product in read_products(path).products] == ["CAB-001"]
                                       ^^^^^^^^^^^^^^^^^^^
stockroom/importer.py:22: in read_products
    raise ValueError(f"{path.name} must have the columns {', '.join(COLUMNS)}")
E   ValueError: products.csv must have the columns sku, name, quantity, reorder_point
=========================== short test summary info ============================
FAILED suite/test_supplier_file.py::test_a_file_that_starts_with_the_utf_8_mark_is_imported
1 failed in 0.03s
```

Escrever os bytes com `path.write_bytes` também é uma boa resposta. O `\r\n` no fim da linha é outra diferença entre os dois arquivos, mas um arquivo só com essa diferença é aceito. O que importa é que o teste tenha a marca e que você tenha comparado a mensagem com o relato.

## Reduzir o caso que falha

Um dos casos possíveis:

```python
# from practice/m06/reducing-the-case/solution/test_busiest.py
# This test still fails: the case is reduced, and the defect is not fixed.
LINES = [
    "KEY-002 10",
    "MOU-001 9",
]
```

```text
$ python -m pytest -q --tb=short practice/m06/reducing-the-case/solution
F                                                                        [100%]
=================================== FAILURES ===================================
_________________ test_the_busiest_product_has_the_most_units __________________
practice/m06/reducing-the-case/solution/test_busiest.py:17: in test_the_busiest_product_has_the_most_units
    assert units[busiest(LINES)] == most
E   assert 9 == 10
=========================== short test summary info ============================
FAILED practice/m06/reducing-the-case/solution/test_busiest.py::test_the_busiest_product_has_the_most_units
1 failed in 0.02s
```

Os dois números precisam ter quantidades diferentes de dígitos, e o menor deve vir depois na ordem de um dicionário, como 9 em relação a 10. A função compara textos, e não números:

```pycon
>>> "9" > "10"
True
>>> 9 > 10
False
```

O caso original tinha a mesma causa, com 95 e 120.

A correção é `int(line.split()[1])` no `key`. Uma boa resposta tem duas linhas, ainda falha e explica a causa pela forma dos números. Os produtos não importam.

## Testes de regressão

```python
# from practice/m06/regression-tests/solution/test_alert_reports.py
def test_a_product_still_low_has_an_alert_on_the_next_day(history):
    notify(make_stock(), working_send, history, FRIDAY)
    assert notify(make_stock(), working_send, history, SATURDAY) == ["KEY-001"]


def test_a_failed_alert_is_sent_when_the_server_comes_back(history):
    notify(make_stock(), broken_send, history, FRIDAY)
    assert notify(make_stock(), working_send, history, FRIDAY) == ["KEY-001"]
```

`SATURDAY` é `date(2027, 1, 16)`, escrito ao lado de `FRIDAY`.

```text
$ python practice/check.py m06/regression-tests --solution
Tests that pass on the correct code: 2
caught  history-ignores-day: an alert counts for every day
caught  alert-recorded-before-sending: an alert that failed is recorded as sent
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Nos dois relatos, o defeito aparece na segunda chamada. A primeira só prepara a situação, então o resultado dela não precisa de um `assert` aqui. O primeiro relato precisa de outro dia com o mesmo histórico. O segundo precisa do mesmo dia, com um servidor que voltou a funcionar.

Uma boa resposta tem as duas chamadas em cada teste e um nome que diz a regra. Também é bom conferir que nenhum outro alerta é enviado no mesmo dia, mas essa é outra regra.

## Encontrar o commit com git bisect

```python
# practice/m06/bisecting-history/solution/test_cost.py
from delivery import delivery_cost


def test_ten_units_have_free_delivery():
    assert delivery_cost(10) == 0
```

```bash
git bisect start HEAD HEAD~8
git bisect run python -m pytest -q test_cost.py
git show refs/bisect/bad
git bisect reset
```

```text
Bisecting: 3 revisions left to test after this (roughly 2 steps)
[2d2deaec4203f32eafcb6355867eb89b5e2ca2a6] Mention the weekend
1 passed in 0.01s
Bisecting: 1 revision left to test after this (roughly 1 step)
[8e21fb5848ccbbefa7fca7a4ff1c31d568c22775] Shorten the cost rule
1 failed in 0.02s
Bisecting: 0 revisions left to test after this (roughly 0 steps)
[c458e10f5eaa7f7e7057d6950dabd71379ba46fa] Name the cost
1 passed in 0.00s
8e21fb5848ccbbefa7fca7a4ff1c31d568c22775 is the first bad commit
    Shorten the cost rule
```

```diff
-    if units >= 10:
-        return 0
-    cost = 5
-    return cost
+    return 0 if units > 10 else 5
```

O commit é "Shorten the cost rule". Ele deixou o código mais curto e trocou `>=` por `>`, então 10 unidades deixaram de ter entrega grátis.

O commit bom é `HEAD~8`, "Add the delivery cost", ou qualquer outro entre ele e o commit que quebrou a regra. Nos mais antigos, `delivery_cost` não existe. Neles, o pytest não consegue importar a função, termina com 2, e o Git chamaria esse commit de ruim pelo motivo errado.

O script e a primeira busca têm os próprios testes, executados em uma pasta temporária:

```text
$ python -m pytest -q practice/m06/bisecting-history/example
..                                                                       [100%]
2 passed in 1.44s
```

[Voltar ao guia](../../../docs/localized/README.pt-BR.md)
