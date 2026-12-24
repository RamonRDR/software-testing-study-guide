# Patrones de integración

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Patrones cortos para probar Stockroom junto con archivos, una base de datos, un comando o una API, siempre con datos ficticios y sin red.

## Una base de datos para cada prueba

**Finalidad:** Crea una base de datos SQLite vacía en memoria para cada prueba. Desaparece cuando se cierra la conexión, así que no puede mostrar que los datos se guardaron.

**Firma:** `closing(sqlite3.connect(":memory:"))`

**Ejemplo:**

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

**Lección:** [Una base SQLite aislada](../../modules/m05/sqlite-isolation/README.es.md)

## Leer de nuevo con otra conexión

**Finalidad:** Demuestra que un cambio se guardó en el archivo. La misma conexión también ve cambios que nunca se guardaron, así que ocultaría el defecto.

**Firma:** `closing(sqlite3.connect(path))`

**Ejemplo:**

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

**Lección:** [Una base SQLite aislada](../../modules/m05/sqlite-isolation/README.es.md), [Transacciones y restricciones](../../modules/m05/transactions-and-constraints/README.es.md)

## Nada cambia después de un fallo

**Finalidad:** Comprueba que una operación rechazada deshace todo. Pon un cambio válido antes del inválido, o no habrá nada que deshacer.

**Firma:** `with pytest.raises(error): operation()`

**Ejemplo:**

```python
# from practice/m10/integration-patterns/test_patterns.py
def test_a_failed_removal_changes_nothing(database):
    database.add(CABLE)
    database.add(MOUSE)
    with pytest.raises(InsufficientStock):
        database.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert database.products() == [CABLE, MOUSE]
```

**Lección:** [Transacciones y restricciones](../../modules/m05/transactions-and-constraints/README.es.md), [Estado después de un fallo](../../modules/m02/state-after-failure/README.es.md)

## Un archivo escrito por la prueba

**Finalidad:** Muestra el contenido del archivo junto al resultado esperado. Indica siempre la codificación, porque la que se usa por defecto puede cambiar entre sistemas.

**Firma:** `path.write_text(data, encoding="utf-8")`

**Ejemplo:**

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

**Lección:** [Archivos e importación de CSV](../../modules/m05/files-and-csv/README.es.md)

## Un comando en el mismo proceso

**Finalidad:** Llama al comando como una función y comprueba el código de salida, la salida y la salida de errores. Ante un uso incorrecto, `argparse` lanza `SystemExit` en lugar de devolver un valor.

**Firma:** `main(arguments=None)`

**Ejemplo:**

```python
# from practice/m10/integration-patterns/test_patterns.py
def test_a_refused_command(tmp_path, capsys):
    code = main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"])
    output = capsys.readouterr()
    assert (code, output.out) == (1, "")
    assert output.err == "error: KEY-001 is not in the stock\n"
```

**Lección:** [Probar una línea de comandos](../../modules/m05/command-line-tests/README.es.md)

## Un comando en un proceso nuevo

**Finalidad:** Inicia el programa real, para comprobar lo que una llamada a `main` no puede. Es lento, así que conserva uno o dos e indica siempre un `timeout`.

**Firma:** `subprocess.run(args, capture_output=True, text=True, encoding="utf-8", timeout=seconds)`

**Ejemplo:**

```python
# from practice/m10/integration-patterns/test_patterns.py
@pytest.mark.slow
def test_the_program_starts(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), "list"],
        capture_output=True, text=True, encoding="utf-8", timeout=30)
    assert (result.returncode, result.stdout, result.stderr) == (0, "", "")
```

**Lección:** [Probar una línea de comandos](../../modules/m05/command-line-tests/README.es.md), [Pruebas de integración rápidas y fiables](../../modules/m05/reliable-integration/README.es.md)

## Una API sin servidor

**Finalidad:** Envía peticiones a la aplicación dentro de la prueba, sin red. Comprueba el estado y el cuerpo: muchos errores distintos comparten el mismo estado.

**Firma:** `TestClient(app)`

**Ejemplo:**

```python
# from practice/m10/integration-patterns/test_patterns.py
def test_an_order_above_the_stock_answers_409():
    client = TestClient(create_app(Stock([CABLE])))
    response = client.post("/products/CAB-001/removals", json={"amount": 11})
    assert response.status_code == 409
    assert response.json() == {"detail": "CAB-001 has 10 units, cannot remove 11"}
```

**Lección:** [Probar una API pequeña](../../modules/m05/api-tests/README.es.md)

## Un contrato para dos implementaciones

**Finalidad:** Ejecuta las mismas pruebas con dos implementaciones, como un fake y la real. Lo que el contrato no comprueba todavía puede ser distinto.

**Firma:** `@pytest.fixture(params=["memory", "database"])`

**Ejemplo:**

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

**Lección:** [Contratos entre capas](../../modules/m05/contract-between-layers/README.es.md)

## Ejecutar los ejemplos

Ocho funciones de prueba dan nueve pruebas, porque el contrato se ejecuta dos veces:

```text
$ python -m pytest -q practice/m10/integration-patterns
.........                                                                [100%]
9 passed in 0.38s
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Herramientas de patch](../patching-tools/README.es.md) · [Siguiente: Herramientas de depuración](../debugging-tools/README.es.md)
