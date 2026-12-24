# Padrões de integração

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Padrões curtos para testar o Stockroom junto com arquivos, um banco de dados, um comando ou uma API, sempre com dados fictícios e sem rede.

## Um banco de dados para cada teste

**Finalidade:** Cria um banco SQLite vazio na memória para cada teste. Ele desaparece quando a conexão se fecha, por isso não pode mostrar que os dados foram salvos.

**Assinatura:** `closing(sqlite3.connect(":memory:"))`

**Exemplo:**

```python
# from practice/m10/integration-patterns/test_patterns.py
@pytest.fixture
def database():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteStock(connection)


def test_products_come_in_sku_order(database):
    database.add(MOUSE)
    database.add(CABLE)
    assert database.products() == [CABLE, MOUSE]
```

**Aula:** [Um banco SQLite isolado](../../modules/m05/sqlite-isolation/README.pt-BR.md)

## Ler de novo com uma nova conexão

**Finalidade:** Prova que uma mudança foi salva no arquivo. A mesma conexão também enxerga mudanças que nunca foram salvas, por isso esconderia o defeito.

**Assinatura:** `closing(sqlite3.connect(path))`

**Exemplo:**

```python
# from practice/m10/integration-patterns/test_patterns.py
def test_received_units_are_saved(tmp_path):
    path = tmp_path / "stock.db"
    with closing(sqlite3.connect(path)) as connection:
        stock = SqliteStock(connection)
        stock.add(CABLE)
        stock.receive("CAB-001", 5)
    with closing(sqlite3.connect(path)) as connection:
        assert SqliteStock(connection).get("CAB-001").quantity == 15
```

**Aula:** [Um banco SQLite isolado](../../modules/m05/sqlite-isolation/README.pt-BR.md), [Transações e restrições](../../modules/m05/transactions-and-constraints/README.pt-BR.md)

## Nada muda depois de uma falha

**Finalidade:** Verifica que uma operação recusada desfaz tudo. Ponha uma mudança válida antes da inválida, ou não haverá nada para desfazer.

**Assinatura:** `with pytest.raises(error): operation()`

**Exemplo:**

```python
# from practice/m10/integration-patterns/test_patterns.py
def test_a_failed_removal_changes_nothing(database):
    database.add(CABLE)
    database.add(MOUSE)
    with pytest.raises(InsufficientStock):
        database.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert database.products() == [CABLE, MOUSE]
```

**Aula:** [Transações e restrições](../../modules/m05/transactions-and-constraints/README.pt-BR.md), [Estado depois de uma falha](../../modules/m02/state-after-failure/README.pt-BR.md)

## Um arquivo escrito pelo teste

**Finalidade:** Mostra o conteúdo do arquivo ao lado do resultado esperado. Informe sempre a codificação, porque o padrão pode mudar de um sistema para outro.

**Assinatura:** `path.write_text(data, encoding="utf-8")`

**Exemplo:**

```python
# from practice/m10/integration-patterns/test_patterns.py
def test_a_bad_row_is_reported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text("sku,name,quantity,reorder_point\n"
                    "CAB-001,USB cable,10,4\n"
                    "MOU-001,Mouse,many,5\n", encoding="utf-8")
    result = read_products(path)
    assert result.products == [CABLE]
    assert result.problems == ["line 3: quantity must be a whole number"]
```

**Aula:** [Arquivos e importação de CSV](../../modules/m05/files-and-csv/README.pt-BR.md)

## Um comando no mesmo processo

**Finalidade:** Chama o comando como uma função e verifica o código de saída, a saída normal e o fluxo de erro. Em caso de uso errado, `argparse` gera `SystemExit` em vez de devolver um valor.

**Assinatura:** `main(arguments=None)`

**Exemplo:**

```python
# from practice/m10/integration-patterns/test_patterns.py
def test_a_refused_command(tmp_path, capsys):
    code = main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"])
    output = capsys.readouterr()
    assert (code, output.out) == (1, "")
    assert output.err == "error: KEY-001 is not in the stock\n"
```

**Aula:** [Testar uma linha de comando](../../modules/m05/command-line-tests/README.pt-BR.md)

## Um comando em um novo processo

**Finalidade:** Inicia o programa real, para verificar o que uma chamada a `main` não consegue. É lento, por isso mantenha um ou dois e informe sempre um `timeout`.

**Assinatura:** `subprocess.run(args, capture_output=True, text=True, encoding="utf-8", timeout=seconds)`

**Exemplo:**

```python
# from practice/m10/integration-patterns/test_patterns.py
@pytest.mark.slow
def test_the_program_starts(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), "list"],
        capture_output=True, text=True, encoding="utf-8", timeout=30)
    assert (result.returncode, result.stdout, result.stderr) == (0, "", "")
```

**Aula:** [Testar uma linha de comando](../../modules/m05/command-line-tests/README.pt-BR.md), [Testes de integração rápidos e confiáveis](../../modules/m05/reliable-integration/README.pt-BR.md)

## Uma API sem servidor

**Finalidade:** Envia requisições à aplicação dentro do teste, sem rede. Verifique o status e o corpo: muitos erros diferentes têm o mesmo status.

**Assinatura:** `TestClient(app)`

**Exemplo:**

```python
# from practice/m10/integration-patterns/test_patterns.py
def test_an_order_above_the_stock_answers_409():
    client = TestClient(create_app(Stock([CABLE])))
    response = client.post("/products/CAB-001/removals", json={"amount": 11})
    assert response.status_code == 409
    assert response.json() == {"detail": "CAB-001 has 10 units, cannot remove 11"}
```

**Aula:** [Testar uma API pequena](../../modules/m05/api-tests/README.pt-BR.md)

## Um contrato para duas implementações

**Finalidade:** Executa os mesmos testes com duas implementações, como um fake e a real. O que o contrato não verifica ainda pode ser diferente.

**Assinatura:** `@pytest.fixture(params=["memory", "database"])`

**Exemplo:**

```python
# from practice/m10/integration-patterns/test_patterns.py
@pytest.fixture(params=["memory", "database"])
def stock(request):
    if request.param == "memory":
        yield Stock()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteStock(connection)


def test_a_repeated_sku_is_refused(stock):
    stock.add(CABLE)
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(CABLE)
```

**Aula:** [Contratos entre camadas](../../modules/m05/contract-between-layers/README.pt-BR.md)

## Executar os exemplos

Oito funções de teste dão nove testes, porque o contrato é executado duas vezes:

```text
$ python -m pytest -q practice/m10/integration-patterns
.........                                                                [100%]
9 passed in 0.38s
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Ferramentas de patch](../patching-tools/README.pt-BR.md) · [Próxima: Ferramentas de depuração](../debugging-tools/README.pt-BR.md)
