# Tested CSV Importer: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

El importador, en `solution/code/importer.py`. Es igual al del paquete:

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

Y su suite:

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

La primera línea cuenta las pruebas de aceptación con tu importador. La segunda cuenta tus propias pruebas, así que tu número puede ser distinto.

## Decisiones

**El número de la línea viene del lector.** La versión que recibiste contaba las filas con `enumerate`. `csv.DictReader` salta las líneas en blanco, así que, después de la primera, todos los números eran demasiado pequeños, y la persona corregiría la fila equivocada. `rows.line_num` cuenta las líneas del archivo que ya se leyeron. Ninguno de los defectos plantados tiene este error, pero una prueba de aceptación lo busca, y la última prueba de la suite también.

**`None` muestra el número equivocado de celdas.** En una fila demasiado corta, `DictReader` rellena con `None` las celdas que faltan. En una demasiado larga, guarda las celdas de más en una lista, bajo la clave `None`. Por eso una sola línea de código comprueba `None in row`, las claves, y `None in row.values()`. En la versión que recibiste, una fila corta terminaba el programa con un `TypeError`, y una larga se aceptaba sin ningún aviso.

**El importador no repite las reglas.** El formato del SKU y los límites de los números pertenecen a `Product`. El importador añade solo lo que `Product` no puede saber: la línea, el número de celdas, la conversión del texto y el SKU repetido. `int("three")` ya genera `ValueError`, pero su mensaje habla de "invalid literal", que no le dice nada a la persona de la tienda. `_whole_number` lo cambia por uno con el nombre de la columna.

**Solo se captura `ValueError`.** Todo problema de una fila llega como `ValueError`. Con `except Exception`, un error de escritura en el importador se convertiría en un "problema" de cada fila, y la tienda buscaría errores en un archivo correcto.

**La fila incorrecta está entre dos correctas.** Con la fila incorrecta al final, el defecto `import-stops-at-first-problem` sobreviviría. La fila anterior también es necesaria: hace posible un SKU repetido y muestra que los productos ya aceptados se quedan.

**Alternativas rechazadas:**

- Un archivo con todos los problemas. Se parece más al real, pero, cuando falla, tienes que descubrir cuál de las filas es la responsable.
- Comprobar con `"quantity" in problems[0]`. Eso acepta un número de línea equivocado y un motivo sin sentido.
- Detenerse en el primer problema, con una excepción. Es más simple, y es exactamente lo que hizo perder tiempo a la tienda.

## Extensiones

Estas tres pruebas describen detalles que los requisitos dejan abiertos. Pasan con el importador de la solución:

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

**1. Un nombre con un salto de línea.** La fila empieza en la línea 2 y termina en la línea 3. `line_num` da la última línea leída, así que el problema dice línea 3. La persona llega al registro correcto, una línea por debajo de su comienzo. Para esta tienda, eso basta. Si los nombres con saltos de línea fueran comunes, el importador podría recordar la línea en la que empieza cada fila.

**2. Una fila rechazada no reserva su SKU.** La solución añade un SKU a `seen` solo cuando el producto se acepta. El texto del requisito 4 dice "una fila correcta con el mismo SKU", así que la segunda fila entra. La decisión contraria informaría de dos problemas, y el segundo desaparecería en cuanto se corrigiera el primero.

**3. Un problema por fila.** El primer error interrumpe la creación del producto, así que la lista tiene un problema, el de la cantidad. Después de la corrección, la próxima ejecución muestra el otro. Para informar de los dos, el importador tendría que convertir las dos celdas, guardar los errores y solo entonces crear el producto. `Product` también tendría que informar de más de una regla a la vez. Es una petición justa, pero es un requisito nuevo: primero cambia las pruebas de aceptación con el equipo, y después el código.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
