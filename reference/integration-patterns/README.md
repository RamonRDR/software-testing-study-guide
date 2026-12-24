# Integration Patterns

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Short patterns to test Stockroom together with files, a database, a command or an API, always with fictional data and no network.

## A database for each test

**Purpose:** Creates an empty SQLite database in memory for each test. It disappears when the connection closes, so it cannot show that data was saved.

**Signature:** `closing(sqlite3.connect(":memory:"))`

**Example:**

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

**Lesson:** [An Isolated SQLite Database](../../modules/m05/sqlite-isolation/README.md)

## Read again with a new connection

**Purpose:** Proves that a change was saved to the file. The same connection also sees changes that were never saved, so it would hide the defect.

**Signature:** `closing(sqlite3.connect(path))`

**Example:**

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

**Lesson:** [An Isolated SQLite Database](../../modules/m05/sqlite-isolation/README.md), [Transactions and Constraints](../../modules/m05/transactions-and-constraints/README.md)

## Nothing changes after a failure

**Purpose:** Checks that a refused operation undoes everything. Put a valid change before the invalid one, or there is nothing to undo.

**Signature:** `with pytest.raises(error): operation()`

**Example:**

```python
# from practice/m10/integration-patterns/test_patterns.py
def test_a_failed_removal_changes_nothing(database):
    database.add(CABLE)
    database.add(MOUSE)
    with pytest.raises(InsufficientStock):
        database.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert database.products() == [CABLE, MOUSE]
```

**Lesson:** [Transactions and Constraints](../../modules/m05/transactions-and-constraints/README.md), [State After a Failure](../../modules/m02/state-after-failure/README.md)

## A file written by the test

**Purpose:** Shows the content of the file next to the expected result. Always give the encoding, because the default can differ between systems.

**Signature:** `path.write_text(data, encoding="utf-8")`

**Example:**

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

**Lesson:** [Files and CSV Import](../../modules/m05/files-and-csv/README.md)

## A command in the same process

**Purpose:** Calls the command as a function and checks the exit code, the output and the error stream. For wrong usage, `argparse` raises `SystemExit` instead of returning.

**Signature:** `main(arguments=None)`

**Example:**

```python
# from practice/m10/integration-patterns/test_patterns.py
def test_a_refused_command(tmp_path, capsys):
    code = main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"])
    output = capsys.readouterr()
    assert (code, output.out) == (1, "")
    assert output.err == "error: KEY-001 is not in the stock\n"
```

**Lesson:** [Testing a Command Line](../../modules/m05/command-line-tests/README.md)

## A command in a new process

**Purpose:** Starts the real program, to check what a call to `main` cannot. It is slow, so keep one or two, and always give a `timeout`.

**Signature:** `subprocess.run(args, capture_output=True, text=True, encoding="utf-8", timeout=seconds)`

**Example:**

```python
# from practice/m10/integration-patterns/test_patterns.py
@pytest.mark.slow
def test_the_program_starts(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), "list"],
        capture_output=True, text=True, encoding="utf-8", timeout=30)
    assert (result.returncode, result.stdout, result.stderr) == (0, "", "")
```

**Lesson:** [Testing a Command Line](../../modules/m05/command-line-tests/README.md), [Fast and Reliable Integration Tests](../../modules/m05/reliable-integration/README.md)

## An API without a server

**Purpose:** Sends requests to the application inside the test, without a network. Check the status and the body: many different errors share the same status.

**Signature:** `TestClient(app)`

**Example:**

```python
# from practice/m10/integration-patterns/test_patterns.py
def test_an_order_above_the_stock_answers_409():
    client = TestClient(create_app(Stock([CABLE])))
    response = client.post("/products/CAB-001/removals", json={"amount": 11})
    assert response.status_code == 409
    assert response.json() == {"detail": "CAB-001 has 10 units, cannot remove 11"}
```

**Lesson:** [Testing a Small API](../../modules/m05/api-tests/README.md)

## One contract for two implementations

**Purpose:** Runs the same tests against two implementations, such as a fake and the real one. What the contract does not check may still differ.

**Signature:** `@pytest.fixture(params=["memory", "database"])`

**Example:**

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

**Lesson:** [Contracts Between Layers](../../modules/m05/contract-between-layers/README.md)

## Run the examples

Eight test functions give nine tests, because the contract runs twice:

```text
$ python -m pytest -q practice/m10/integration-patterns
.........                                                                [100%]
9 passed in 0.38s
```

## Navigation

[Guide](../../README.md) · [Previous: Patching Tools](../patching-tools/README.md) · [Next: Debugging Tools](../debugging-tools/README.md)
