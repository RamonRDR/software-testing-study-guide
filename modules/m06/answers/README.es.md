# Respuestas de M06

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respuestas de las actividades guiadas de M06. Intenta primero cada actividad. Cuando la pregunta es abierta, el texto dice qué necesita una buena respuesta.

## Leer un traceback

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

1. `UnknownProduct`, generada en `stockroom/stock.py`. El mensaje tiene dos espacios antes de `MOU-001`: el propio SKU empieza con un espacio.
2. "During handling" significa que el código que trataba el producto desconocido también falló. El `TypeError` no explica el primer problema. Es otro.
3. `read_skus` deja en el SKU el espacio que sigue a la coma. `stock_lines` une un texto y una excepción, algo que Python no permite.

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

Sin la prueba nueva, el defecto de `stock_lines` seguiría escondido. Con `read_skus` corregida, la prueba original encuentra los dos productos y nunca llega al `except`. Corregir solo `stock_lines` tampoco basta: la prueba recibiría una línea "not found" para un ratón que existe.

## Depurar con pdb

Estos son los valores en las tres paradas:

```text
('CAB-001', ['CAB-001', 'HUB-001', 'KEY-001', 'MOU-001'])
('KEY-001', ['HUB-001', 'KEY-001', 'MOU-001'])
('MOU-001', ['HUB-001', 'KEY-001', 'MOU-001'])
```

El bucle nunca visita `HUB-001`. Después de quitar `CAB-001`, todos los demás se mueven un lugar a la izquierda. El hub pasa a la primera posición, que el bucle ya leyó, y el bucle continúa en la segunda, donde ahora está el teclado. La función cambia la misma lista que está leyendo.

Crear una lista nueva evita el problema, y la lista de quien llamó queda como estaba:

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

Recorrer una copia, con `for sku in list(skus):`, también pasa. Una buena respuesta explica el producto omitido por el cambio en la lista, y no por un punto de reposición equivocado.

## Logs y salida capturada

```python
# from practice/m06/logs-and-captured-output/solution/test_failed_alert.py
def test_a_failed_alert_is_logged_as_an_error(caplog):
    notify(make_stock(), broken_send, FakeHistory(), FRIDAY)
    [record] = caplog.records
    assert record.levelno == logging.ERROR
    assert "MOU-001" in record.getMessage()
    assert "server is down" in record.getMessage()
```

Al principio, el archivo ahora también importa `logging`.

```text
$ python practice/check.py m06/logs-and-captured-output --solution
Tests that pass on the correct code: 2
caught  alert-hides-failure: a failed alert leaves no record in the log
caught  m06-failure-logged-as-warning: a failed alert is logged as a warning, not as an error
caught  m06-failure-without-reason: the log of a failed alert does not say why it failed
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

El nivel importa porque una persona puede buscar solo los errores. El producto y el motivo le dicen qué hacer. La prueba no necesita `caplog.set_level`: `ERROR` está por encima de `WARNING`, así que Python no lo ignora. Una buena respuesta comprueba el nivel, el SKU y el motivo, y no copia el mensaje entero.

## Reproducir un defecto

El archivo empieza con tres bytes que no ves en un editor: `\xef\xbb\xbf`. Son la marca de UTF-8, que algunos programas escriben al comienzo de un archivo. La versión anterior los leía como parte de la primera columna, así que su nombre no era `sku`. Cuando el texto se copió en un archivo nuevo, la marca se quedó atrás.

En Python, la codificación `utf-8-sig` escribe la marca:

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

Con el defecto, el mensaje es el del informe:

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

Escribir los bytes con `path.write_bytes` también es una buena respuesta. El `\r\n` al final de la línea es otra diferencia entre los dos archivos, pero un archivo con solo esa diferencia se acepta. Lo que importa es que la prueba tenga la marca y que hayas comparado el mensaje con el informe.

## Reducir el caso que falla

Uno de los casos posibles:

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

Los dos números necesitan tener distinta cantidad de dígitos, y el menor debe ir después en el orden de un diccionario, como 9 respecto a 10. La función compara textos, y no números:

```pycon
>>> "9" > "10"
True
>>> 9 > 10
False
```

El caso original tenía la misma causa, con 95 y 120.

La corrección es `int(line.split()[1])` en `key`. Una buena respuesta tiene dos líneas, todavía falla y explica la causa por la forma de los números. Los productos no importan.

## Pruebas de regresión

```python
# from practice/m06/regression-tests/solution/test_alert_reports.py
def test_a_product_still_low_has_an_alert_on_the_next_day(history):
    notify(make_stock(), working_send, history, FRIDAY)
    assert notify(make_stock(), working_send, history, SATURDAY) == ["KEY-001"]


def test_a_failed_alert_is_sent_when_the_server_comes_back(history):
    notify(make_stock(), broken_send, history, FRIDAY)
    assert notify(make_stock(), working_send, history, FRIDAY) == ["KEY-001"]
```

`SATURDAY` es `date(2027, 1, 16)`, escrito junto a `FRIDAY`.

```text
$ python practice/check.py m06/regression-tests --solution
Tests that pass on the correct code: 2
caught  history-ignores-day: an alert counts for every day
caught  alert-recorded-before-sending: an alert that failed is recorded as sent
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

En los dos informes, el defecto aparece en la segunda llamada. La primera solo prepara la situación, así que su resultado no necesita un `assert` aquí. El primer informe necesita otro día con el mismo historial. El segundo necesita el mismo día, con un servidor que vuelve a funcionar.

Una buena respuesta tiene las dos llamadas en cada prueba y un nombre que dice la regla. También es bueno comprobar que no se envía ninguna otra alerta el mismo día, pero esa es otra regla.

## Encontrar el commit con git bisect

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

El commit es "Shorten the cost rule". Dejó el código más corto y cambió `>=` por `>`, así que 10 unidades dejaron de tener entrega gratis.

El commit bueno es `HEAD~8`, "Add the delivery cost", o cualquier otro entre él y el commit que rompió la regla. En los más antiguos, `delivery_cost` no existe. Ahí pytest no puede importar la función, termina con 2, y Git llamaría malo a ese commit por el motivo equivocado.

El script y la primera búsqueda tienen sus propias pruebas, que se ejecutan en una carpeta temporal:

```text
$ python -m pytest -q practice/m06/bisecting-history/example
..                                                                       [100%]
2 passed in 1.44s
```

[Volver a la guía](../../../docs/localized/README.es.md)
