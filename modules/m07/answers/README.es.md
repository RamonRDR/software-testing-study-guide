# Respuestas de M07

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respuestas de las actividades guiadas de M07. Intenta primero cada actividad. Cuando la pregunta es abierta, el texto dice qué necesita una buena respuesta.

## Cobertura de líneas y ramas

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

- La línea 22 rechaza un archivo con otras columnas. Un encabezado con solo `sku,name` llega a ella.
- La línea 27 informa de un SKU repetido. Necesita dos filas con el mismo.
- La línea 39 informa de una fila con un número equivocado de celdas. Necesita una fila a la que le falte una.

Cada línea que no se ejecutó deja también una salida de su `if` sin prueba. Por eso `BrPart` también es 3.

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

Una fila con una celda de más también llega a la línea 39, pero el defecto del verificador trata de la celda que falta. Una prueba que solo llama a `read` dejaría la línea cubierta en la tabla y no notaría un mensaje equivocado.

## Lo que la cobertura no demuestra

La cobertura está completa antes de que añadas nada:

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

Y el verificador detecta 0 de 3 defectos. Cada `return` tiene dos respuestas en una línea. La herramienta registra que la línea se ejecutó, y no cuál de las dos devolvió. Las dos ramas que cuenta son los dos resultados de `amount <= product.quantity`, y la suite tiene ambos.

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

Las dos primeras pruebas cubren las respuestas que faltaban, `"hold"` y `"reject"`. La tercera usa el límite exacto, 10 de 10: ahí el defecto está en un valor, y no en una respuesta. Después del cambio, la tabla es la misma, 100%. El número no se movió, y la suite pasó de no detectar ningún defecto a detectar tres.

## Evaluar la suite con defectos plantados

El texto debe aparecer exactamente una vez para que el defecto vaya al lugar que eligió su autor. Si no aparece, el archivo cambió y no se plantaría nada: la suite pasaría, y el defecto parecería un superviviente. Si aparece dos veces, el cambio tocaría dos reglas a la vez.

Muchos cambios son buenos. Estos son los tres del verificador:

- quitar `day = ?` de la consulta, y una alerta pasa a contar para todos los días;
- quitar `sku = ?` de la consulta, y una alerta pasa a contar para todos los productos;
- quitar `OR IGNORE` de `record`, y registrar dos veces pasa a dar un error.

Con la suite original, los tres sobreviven: tiene un producto, un día y una llamada a `record`.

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

`SATURDAY` es `date(2027, 1, 16)`, escrito junto a `FRIDAY`.

```text
$ python practice/check.py m07/planted-defects --solution
Tests that pass on the correct code: 4
caught  history-ignores-day: an alert counts for every day
caught  m07-history-ignores-product: an alert counts for every product
caught  m07-history-refuses-repeat: recording the same alert twice fails
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

Si cambiaste `is not None` por `is None`, la prueba original ya lo detectaba. Una buena respuesta dice qué promesa rompe cada cambio. En `record`, la promesa está en el texto de la función: "Recording it twice changes nothing."

## Pruebas inestables

Una de las ejecuciones que fallaron:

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

1. El orden de un conjunto. Los dos SKU son los correctos, en el otro orden. Python puede dar a un conjunto de textos un orden distinto cada vez que se inicia.
2. Cambia `set(skus)` por `["MOU-001", "CAB-001"]` por un momento. La prueba pasa a fallar siempre. Con los dos elementos en el orden contrario, pasa siempre. Nada más cambió, así que la causa es el orden.
3. En la función. Un mensaje que cambia de orden cada día es difícil de comparar, y la prueba pide el orden de los SKU:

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

Comparar conjuntos en la prueba también acabaría con el fallo, pero el mensaje seguiría cambiando. Hazlo solo si nadie necesita el orden.

Los dos informes:

- A. El reloj. La medianoche llegó entre las dos lecturas de la fecha. Confírmalo con una fecha fija para el código y el día siguiente para la prueba: el fallo aparece a cualquier hora. Después pasa una única fecha fija a los dos.
- B. Un tiempo límite corto. Confírmalo midiendo cuánto tarda el proceso con la computadora libre y con ella ocupada, y compara con 0.2 segundos. El límite existe solo para que la prueba no espere sin fin, así que puede ser mucho mayor, como 30 segundos. La prueba sigue terminando en cuanto termina el proceso.

Una buena respuesta tiene una evidencia para cada causa, y no solo su nombre.

## Pruebas que dependen del orden

1. Necesita ayuda, porque falla sola:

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

2. La ayuda `test_empty_product_needs_restock`. `make_product` escribe los cambios en `DEFAULTS`, así que `quantity=0` se queda ahí para la siguiente prueba. En el orden inverso, la cantidad que queda es 10.
3. `test_empty_product_needs_restock` y después `test_default_product_does_not_need_restock`:

```text
$ python -m pytest -q --tb=no practice/m07/order-dependence/start/test_products.py::test_empty_product_needs_restock practice/m07/order-dependence/start/test_products.py::test_default_product_does_not_need_restock
.F                                                                       [100%]
=========================== short test summary info ============================
FAILED practice/m07/order-dependence/start/test_products.py::test_default_product_does_not_need_restock
1 failed, 1 passed in 0.01s
```

En el archivo, `test_order_for_all_units_ships` va entre las dos y vuelve a poner 10. En el orden inverso, la prueba del producto por defecto es la primera. Esta dependencia no se veía en ninguno de los dos.

4. La función que crea los productos debe construir un diccionario nuevo, y la prueba debe decir que no hay existencias:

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

Corregir solo la prueba con `quantity=0` basta para el verificador, y la segunda dependencia se queda. Una buena respuesta arregla `make_product`, que es lo que comparten las pruebas.

## Suites lentas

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

Solo con `main`, `m05-process-loses-exit-code` sobrevive. Ese defecto está en `stockroom/__main__.py`, el archivo que convierte el resultado de `main` en el código de salida del proceso. Una prueba que llama a `main` nunca pasa por él, así que una prueba debe iniciar el proceso.

Una ejecución de la solución:

```text
....                                                                     [100%]
============================= slowest 3 durations ==============================
0.05s call     practice/m07/slow-suites/solution/test_refusals.py::test_the_process_ends_with_the_code_of_the_command

(2 durations < 0.005s hidden.  Use -vv to show these durations.)
4 passed in 0.08s
```

Cuatro pruebas, un proceso. Las tres reglas sobre la salida y los mensajes ya no pagan por él. En tu computadora los números son otros, y la prueba con el proceso sigue siendo la más lenta.

Una buena respuesta muestra los tres defectos detectados y el tiempo antes y después. Si conservaste las tres pruebas con proceso y solo quitaste `skip`, la suite está completa, pero no es más rápida.

## Evaluar la salud de una suite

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

1. Elimina la pausa. Nada depende de ella, y las pruebas pasan sin ella.
2. Conserva un caso. Con 2, 3 o 4 unidades se detectan los mismos defectos. La cantidad no puede ser 1, o `remove-ignores-amount` sobreviviría. Un caso con las 10 unidades sería distinto, porque es un límite.
3. Conserva el nombre y completa la prueba: después del rechazo, el cable sigue con 10 unidades.
4. Compara la lista entera. Con `in`, los productos de más nunca se notan.

| Pregunta | Antes | Después |
|---|---|---|
| Defectos | 1 de 3 | 3 de 3 |
| Coste | Cinco pausas de 0.05 s | Ninguna pausa, y tres pruebas que mantener |
| Confianza | Un nombre prometía demasiado | Cada nombre corresponde a su `assert`, y los dos órdenes pasan |

Una frase como esta es un buen final: "Se puede confiar en ella para las retiradas, los pedidos rechazados y la lista de reposición. No prueba productos repetidos ni desconocidos." Dice lo que la suite no cubre. "Ahora está bien" no lo dice. Menos pruebas, más defectos detectados: la medida no era el número de pruebas.

[Volver a la guía](../../../docs/localized/README.es.md)
