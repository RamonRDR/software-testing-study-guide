# Respostas do M07

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respostas das atividades guiadas do M07. Tente cada atividade primeiro. Quando a pergunta é aberta, o texto diz o que uma boa resposta precisa ter.

## Cobertura de linhas e desvios

```text
$ python -m pytest -q --cov=stockroom.importer --cov-branch --cov-report= practice/m07/line-and-branch-coverage/start
..                                                                       [100%]
2 passed in 0.06s
```

```text
$ python -m coverage report --show-missing
Name                    Stmts   Miss Branch BrPart  Cover   Missing
-------------------------------------------------------------------
stockroom/importer.py      33      3      8      3    85%   22, 27, 39
-------------------------------------------------------------------
TOTAL                      33      3      8      3    85%
```

- A linha 22 recusa um arquivo com outras colunas. Um cabeçalho só com `sku,name` chega a ela.
- A linha 27 informa um SKU repetido. Ela precisa de duas linhas do arquivo com o mesmo SKU.
- A linha 39 informa uma linha do arquivo com o número errado de células. Ela precisa de uma em que falte uma célula.

Cada linha de código que não foi executada também deixa uma saída do seu `if` sem teste. Por isso `BrPart` também é 3.

```python
# from practice/m07/line-and-branch-coverage/solution/test_importer.py
def test_file_with_other_columns_is_refused(read):
    with pytest.raises(ValueError, match="products.csv must have the columns"):
        read("sku,name\nCAB-001,USB cable\n")


def test_repeated_sku_is_reported(read):
    result = read(HEADER + "CAB-001,USB cable,10,4\nCAB-001,Cable,1,0\n")
    assert result.problems == ["line 3: CAB-001 appears more than once"]


def test_row_with_a_missing_cell_is_reported(read):
    result = read(HEADER + "CAB-001,USB cable,10\n")
    assert result.problems == ["line 2: expected 4 columns"]
```

```text
$ python practice/check.py m07/line-and-branch-coverage --solution
Tests that pass on the correct code: 5
caught  m07-import-accepts-other-columns: a file with other columns is not refused
caught  import-keeps-repeated-sku: a repeated SKU in the file is not reported
caught  m07-import-ignores-missing-cells: a row with a missing cell stops the import
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Uma linha do arquivo com uma célula a mais também chega à linha 39, mas o defeito do verificador trata da célula que falta. Um teste que só chama `read` deixaria a linha coberta na tabela e não perceberia uma mensagem errada.

## O que a cobertura não prova

A cobertura está completa antes de você acrescentar qualquer coisa:

```text
$ python -m pytest -q --cov=stockroom.orders --cov-branch --cov-report= practice/m07/what-coverage-misses/start
..                                                                       [100%]
2 passed in 0.04s
```

```text
$ python -m coverage report --show-missing
Name                  Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------------------
stockroom/orders.py       6      0      2      0   100%
-----------------------------------------------------------------
TOTAL                     6      0      2      0   100%
```

E o verificador encontra 0 de 3 defeitos. Cada `return` tem duas respostas em uma linha. A ferramenta registra que a linha foi executada, e não qual das duas ela devolveu. Os dois desvios que ela conta são os dois resultados de `amount <= product.quantity`, e a suíte tem ambos.

```python
# from practice/m07/what-coverage-misses/solution/test_orders.py
def test_unpaid_order_is_held():
    assert decide_order(CABLE, 3, paid=False, backorder_allowed=False) == "hold"


def test_order_above_the_stock_is_rejected_without_backorder():
    assert decide_order(CABLE, 11, paid=True, backorder_allowed=False) == "reject"


def test_order_for_the_whole_stock_ships():
    assert decide_order(CABLE, 10, paid=True, backorder_allowed=False) == "ship"
```

```text
$ python practice/check.py m07/what-coverage-misses --solution
Tests that pass on the correct code: 5
caught  decision-ignores-payment: an unpaid order ships
caught  decision-ignores-backorder: every order without stock waits as a backorder
caught  decision-refuses-last-unit: an order for the whole stock does not ship
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Os dois primeiros testes cobrem as respostas que faltavam, `"hold"` e `"reject"`. O terceiro usa o limite exato, 10 de 10: ali o defeito está em um valor, e não em uma resposta. Depois da mudança, a tabela é a mesma, 100%. O número não se mexeu, e a suíte passou de nenhum defeito encontrado para três.

## Avaliar a suíte com defeitos plantados

O texto precisa aparecer exatamente uma vez para que o defeito vá ao lugar que o autor escolheu. Se não aparece, o arquivo mudou e nada seria plantado: a suíte passaria, e o defeito pareceria um sobrevivente. Se aparece duas vezes, a mudança mexeria em duas regras ao mesmo tempo.

Muitas mudanças são boas. Estas são as três do verificador:

- tirar `day = ?` da consulta, e um alerta passa a valer para todos os dias;
- tirar `sku = ?` da consulta, e um alerta passa a valer para todos os produtos;
- tirar `OR IGNORE` de `record`, e registrar duas vezes passa a dar erro.

Com a suíte original, as três sobrevivem: ela tem um produto, um dia e uma chamada a `record`.

```python
# from practice/m07/planted-defects/solution/test_history.py
def test_an_alert_counts_only_for_its_day(history):
    history.record("CAB-001", FRIDAY)
    assert not history.was_sent("CAB-001", SATURDAY)


def test_an_alert_counts_only_for_its_product(history):
    history.record("CAB-001", FRIDAY)
    assert not history.was_sent("MOU-001", FRIDAY)


def test_recording_twice_changes_nothing(history):
    history.record("CAB-001", FRIDAY)
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", FRIDAY)
```

`SATURDAY` é `date(2027, 1, 16)`, escrito ao lado de `FRIDAY`.

```text
$ python practice/check.py m07/planted-defects --solution
Tests that pass on the correct code: 4
caught  history-ignores-day: an alert counts for every day
caught  m07-history-ignores-product: an alert counts for every product
caught  m07-history-refuses-repeat: recording the same alert twice fails
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Se você trocou `is not None` por `is None`, o teste original já encontrava. Uma boa resposta diz qual promessa cada mudança quebra. Em `record`, a promessa está no texto da função: "Recording it twice changes nothing."

## Testes instáveis

Uma das execuções que falharam:

```text
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________ test_a_repeated_sku_appears_once _______________________
practice/m07/flaky-tests/start/test_sku_list.py:9: in test_a_repeated_sku_appears_once
    assert sku_list(skus) == "CAB-001, MOU-001"
E   AssertionError: assert 'MOU-001, CAB-001' == 'CAB-001, MOU-001'
E     
E     - CAB-001, MOU-001
E     + MOU-001, CAB-001
=========================== short test summary info ============================
FAILED practice/m07/flaky-tests/start/test_sku_list.py::test_a_repeated_sku_appears_once
1 failed in 0.02s
```

1. A ordem de um conjunto. Os dois SKUs são os certos, na outra ordem. O Python pode dar a um conjunto de textos uma ordem diferente cada vez que é iniciado.
2. Troque `set(skus)` por `["MOU-001", "CAB-001"]` por um momento. O teste passa a falhar sempre. Com os dois itens na ordem contrária, ele passa sempre. Nada mais mudou, então a causa é a ordem.
3. Na função. Uma mensagem que muda de ordem a cada dia é difícil de comparar, e o teste pede a ordem dos SKUs:

```python
# from practice/m07/flaky-tests/solution/test_sku_list.py
def sku_list(skus):
    """Return each SKU once, for the text of a message."""
    return ", ".join(sorted(set(skus)))
```

```text
$ python -m pytest -q practice/m07/flaky-tests/solution
.                                                                        [100%]
1 passed in 0.01s
```

Comparar conjuntos no teste também acabaria com a falha, mas a mensagem continuaria mudando. Faça isso só se ninguém precisar da ordem.

Os dois relatos:

- A. O relógio. A meia-noite chegou entre as duas leituras da data. Confirme com uma data fixa para o código e o dia seguinte para o teste: a falha aparece a qualquer hora. Depois passe uma única data fixa para os dois.
- B. Um tempo limite curto. Confirme medindo quanto o processo leva com o computador livre e com ele ocupado, e compare com 0,2 segundo. O limite só existe para o teste não esperar para sempre, então pode ser bem maior, como 30 segundos. O teste continua terminando assim que o processo termina.

Uma boa resposta tem uma evidência para cada causa, e não só o nome dela.

## Testes que dependem da ordem

1. Ele precisa de ajuda, porque falha sozinho:

```text
$ python -m pytest -q --tb=short practice/m07/order-dependence/start/test_products.py::test_order_without_stock_waits
F                                                                        [100%]
=================================== FAILURES ===================================
________________________ test_order_without_stock_waits ________________________
practice/m07/order-dependence/start/test_products.py:20: in test_order_without_stock_waits
    assert decide_order(product, 1, paid=False, backorder_allowed=True) == "backorder"
E   AssertionError: assert 'hold' == 'backorder'
E     
E     - backorder
E     + hold
=========================== short test summary info ============================
FAILED practice/m07/order-dependence/start/test_products.py::test_order_without_stock_waits
1 failed in 0.02s
```

2. Quem o ajuda é `test_empty_product_needs_restock`. `make_product` escreve as mudanças em `DEFAULTS`, então `quantity=0` fica ali para o próximo teste. Na ordem inversa, a quantidade que fica é 10.
3. `test_empty_product_needs_restock` e depois `test_default_product_does_not_need_restock`:

```text
$ python -m pytest -q --tb=no practice/m07/order-dependence/start/test_products.py::test_empty_product_needs_restock practice/m07/order-dependence/start/test_products.py::test_default_product_does_not_need_restock
.F                                                                       [100%]
=========================== short test summary info ============================
FAILED practice/m07/order-dependence/start/test_products.py::test_default_product_does_not_need_restock
1 failed, 1 passed in 0.01s
```

No arquivo, `test_order_for_all_units_ships` vem entre os dois e põe o 10 de volta. Na ordem inversa, o teste do produto padrão é o primeiro. Essa dependência não aparecia em nenhuma das duas.

4. A função que cria os produtos deve montar um dicionário novo, e o teste deve dizer que o estoque está vazio:

```python
# from practice/m07/order-dependence/solution/test_products.py
def make_product(**changes):
    """Return a product with the default values, except for the changes."""
    return Product(**{**DEFAULTS, **changes})
```

```python
# from practice/m07/order-dependence/solution/test_products.py
def test_order_without_stock_waits():
    product = make_product(quantity=0)
    assert decide_order(product, 1, paid=False, backorder_allowed=True) == "backorder"
```

```text
$ python practice/check.py m07/order-dependence --solution
Tests that pass on the correct code: 4
caught  restock-always: every product needs restock
caught  decision-refuses-last-unit: an order for the whole stock does not ship
caught  m02-backorder-needs-payment: an unpaid order without stock is rejected
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Corrigir só o teste com `quantity=0` basta para o verificador, e a segunda dependência fica. Uma boa resposta conserta `make_product`, que é o que os testes compartilham.

## Suítes lentas

```python
# from practice/m07/slow-suites/solution/test_refusals.py
@pytest.fixture
def run(tmp_path, capsys):
    """Run a command in this process. Return its code, output and errors."""
    def run(*arguments):
        code = main(["--db", str(tmp_path / "stock.db"), *arguments])
        return code, *capsys.readouterr()
    return run


def test_list_of_an_empty_stock(run):
    assert run("list") == (0, "", "")


def test_remove_refuses_an_unknown_product(run):
    assert run("remove", "KEY-001", "1") == (1, "", "error: KEY-001 is not in the stock\n")


def test_receive_refuses_an_unknown_product(run):
    assert run("receive", "KEY-001", "1") == (1, "", "error: KEY-001 is not in the stock\n")


def test_the_process_ends_with_the_code_of_the_command(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"),
         "remove", "KEY-001", "1"], capture_output=True, timeout=30)
    assert result.returncode == 1
```

```text
$ python practice/check.py m07/slow-suites --solution
Tests that pass on the correct code: 4
caught  cli-errors-in-output: refused operations write the error to the normal output
caught  cli-always-succeeds: a refused operation ends with exit code 0
caught  m05-process-loses-exit-code: the process ends with exit code 0 after a refusal
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Só com `main`, `m05-process-loses-exit-code` sobrevive. Esse defeito está em `stockroom/__main__.py`, o arquivo que transforma o resultado de `main` no código de saída do processo. Um teste que chama `main` nunca passa por ele, então um teste precisa iniciar o processo.

Uma execução da solução:

```text
....                                                                     [100%]
============================= slowest 3 durations ==============================
0.05s call     practice/m07/slow-suites/solution/test_refusals.py::test_the_process_ends_with_the_code_of_the_command

(2 durations < 0.005s hidden.  Use -vv to show these durations.)
4 passed in 0.08s
```

Quatro testes, um processo. As três regras sobre a saída e as mensagens não pagam mais por ele. No seu computador os números são outros, e o teste com o processo continua sendo o mais lento.

Uma boa resposta mostra os três defeitos encontrados e o tempo antes e depois. Se você manteve os três testes com processo e só tirou o `skip`, a suíte está completa, mas não ficou mais rápida.

## Avaliar a saúde de uma suíte

```python
# from practice/m07/suite-health/solution/test_stock.py
@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 1, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10


def test_to_restock_lists_only_low_products(stock):
    assert stock.to_restock() == ["MOU-001"]
```

```text
$ python practice/check.py m07/suite-health --solution
Tests that pass on the correct code: 3
caught  remove-ignores-amount: remove always takes one unit
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
caught  restock-always: every product needs restock
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

```text
$ python -m pytest -q practice/m07/suite-health/solution
...                                                                      [100%]
3 passed in 0.02s
```

1. Remova a pausa. Nada depende dela, e os testes passam sem ela.
2. Mantenha um caso. Com 2, 3 ou 4 unidades, os defeitos encontrados são os mesmos. A quantidade não pode ser 1, ou `remove-ignores-amount` sobreviveria. Um caso com todas as 10 unidades seria diferente, porque é um limite.
3. Mantenha o nome e complete o teste: depois da recusa, o cabo continua com 10 unidades.
4. Compare a lista inteira. Com `in`, produtos a mais nunca são percebidos.

| Pergunta | Antes | Depois |
|---|---|---|
| Defeitos | 1 de 3 | 3 de 3 |
| Custo | Cinco pausas de 0,05 s | Nenhuma pausa, e três testes para manter |
| Confiança | Um nome prometia demais | Cada nome corresponde ao seu `assert`, e as duas ordens passam |

Uma frase como esta é um bom fim: "Dá para confiar nela para retiradas, pedidos recusados e a lista de reposição. Ela não testa produtos repetidos nem desconhecidos." Ela diz o que a suíte não cobre. "Agora está boa" não diz. Menos testes, mais defeitos encontrados: a medida não era o número de testes.

[Voltar ao guia](../../../docs/localized/README.pt-BR.md)
