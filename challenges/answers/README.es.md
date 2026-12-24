# Desafíos: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Junior

### 1. La lista de reposición

La prueba tiene un producto para cada situación: por encima del punto de reposición, exactamente en él, por debajo y sin ninguna unidad. Un producto vacío está por debajo de su punto de reposición como cualquier otro, pero el código suele tratar el 0 de una forma especial, así que merece su propio lugar.

La comparación con la lista entera hace el resto. Falla si cambia el orden, si falta un producto y si la lista tiene nombres en lugar de SKU. Una comparación de la longitud, como en la prueba inicial, o de un conjunto dejaría pasar parte de esto. Los productos se añaden desordenados a propósito: con productos ya en orden, la prueba no vería que nada los ordena.

La segunda prueba dice qué ocurre cuando no hay nada que comprar. Las dos usan `Stock`, así que no demuestran nada sobre `SqliteStock`, que tiene su propio código para esta lista.

```python
# practice/m11/restock-list/solution/test_restock_list.py
from stockroom.rules import Product
from stockroom.stock import Stock


def make_product(sku, quantity):
    """Return a product with reorder point 5. Its name does not matter here."""
    return Product(sku, f"Product {sku}", quantity=quantity, reorder_point=5)


def test_low_and_empty_products_come_in_sku_order():
    stock = Stock([
        make_product("PEN-001", quantity=0),
        make_product("CAB-001", quantity=6),
        make_product("MOU-001", quantity=5),
        make_product("HUB-001", quantity=1),
    ])
    assert stock.to_restock() == ["HUB-001", "MOU-001", "PEN-001"]


def test_nothing_low_gives_an_empty_list():
    stock = Stock([make_product("CAB-001", quantity=6)])
    assert stock.to_restock() == []
```

**Lección:** [Fábricas de datos](../../modules/m03/data-factories/README.es.md), [Comparar números y colecciones](../../modules/m01/comparing-values/README.es.md), [Particiones de equivalencia](../../modules/m02/equivalence-partitions/README.es.md)

### 2. El texto de una etiqueta

Dos tipos de etiqueta y tres estados de las existencias dan seis filas, y cada fila es un caso de la parametrización.

El producto vacío en el estante muestra por qué importa el orden de las condiciones: 0 unidades también está por debajo del punto de reposición, así que dos reglas parecen aplicarse, y el texto dice cuál gana. El producto exactamente en su punto de reposición tiene 4 unidades porque es ahí donde un asterisco puede desaparecer por una unidad. Las tres filas de la caja parecen repetidas, pero son las que notan una etiqueta de caja que pierde sus unidades cuando las existencias son bajas o nulas.

La tabla está completa para estas dos condiciones y para este nombre. No dice nada sobre nombres largos, que la función corta, ni sobre espacios alrededor del nombre.

```python
# practice/m11/label-table/solution/test_label_table.py
import pytest

from stockroom.labels import label
from stockroom.rules import Product


def make_label(quantity, box):
    """Return the label of a cable with reorder point 4."""
    cable = Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)
    return label(cable, f=1 if box else 0)


@pytest.mark.parametrize(("quantity", "box", "text"), [
    pytest.param(0, False, "001 OUT USB CABLE", id="shelf, empty"),
    pytest.param(4, False, "001 * USB CABLE", id="shelf, at the reorder point"),
    pytest.param(5, False, "001 USB CABLE", id="shelf, enough"),
    pytest.param(0, True, "001 USB CABLE x0", id="box, empty"),
    pytest.param(4, True, "001 USB CABLE x4", id="box, at the reorder point"),
    pytest.param(5, True, "001 USB CABLE x5", id="box, enough"),
])
def test_label(quantity, box, text):
    assert make_label(quantity, box) == text
```

**Lección:** [Tablas de decisión](../../modules/m02/decision-tables/README.es.md), [Pruebas parametrizadas](../../modules/m02/parametrization/README.es.md)

### 3. Pedidos que no tienen sentido

Un objetivo de 4, igual al punto de reposición, es el primer valor que debe rechazarse. Un objetivo de 1 también se rechaza, pero también lo rechazaría una regla errónea que acepta 4. La pareja 4 y 5 fija el límite por los dos lados.

Una caja de 0 unidades muestra por qué importan el tipo y el mensaje. Sin su comprobación, la división también detendría el programa, pero con `ZeroDivisionError`, que no le dice nada a la persona sobre la caja. `match` asegura que el rechazo viene de la regla correcta: aquí el objetivo de 20 es válido, así que solo la caja puede ser el motivo.

Un código que intenta ayudar podría convertir en 20 el objetivo escrito como texto. La regla dice que se rechaza, y la prueba guarda esa decisión. La prueba de texto cubre solo el objetivo: el mismo error en la caja quedaría sin encontrar. Los números negativos tampoco tienen prueba, porque están en el mismo grupo que el 0.

```python
# practice/m11/impossible-orders/solution/test_impossible_orders.py
import pytest

from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product


@pytest.fixture
def cable():
    return Product("CAB-001", "USB cable", quantity=2, reorder_point=4)


def test_target_equal_to_the_reorder_point_is_refused(cable):
    with pytest.raises(ValueError, match="target must be above the reorder point"):
        boxes_to_order(cable, target=4, box=10)


def test_target_one_above_the_reorder_point_is_accepted(cable):
    assert boxes_to_order(cable, target=5, box=10) == 1


def test_box_without_units_is_refused(cable):
    with pytest.raises(ValueError, match="box must be at least 1"):
        boxes_to_order(cable, target=20, box=0)


def test_box_with_one_unit_is_accepted(cable):
    assert boxes_to_order(cable, target=20, box=1) == 18


def test_target_as_text_is_refused(cable):
    with pytest.raises(TypeError, match="target must be a whole number"):
        boxes_to_order(cable, target="20", box=10)
```

**Lección:** [Entradas inválidas y casos negativos](../../modules/m02/negative-cases/README.es.md), [Valores límite](../../modules/m02/boundary-values/README.es.md), [Probar excepciones](../../modules/m01/testing-exceptions/README.es.md)

### 4. Archivos que no se pueden cargar

Los tres archivos estropeados se detienen en tres pasos distintos, así que son tres tipos de entrada y no tres ejemplos de uno solo.

`{}` es un JSON válido, pero no es una lista. Un `load` que olvida esa comprobación recorre un objeto sin elementos y devuelve un inventario vacío, sin ningún error. Este es el peor resultado: la tienda abre sin productos y nadie sabe por qué. El producto que solo tiene un SKU falla con `TypeError` dentro de `load`. La regla promete `ValueError`, así que quien llama esperando uno se detendría con el otro. El nombre del archivo está en `match`, y no es el nombre de los ejemplos de la documentación, así que solo puede venir de la ruta.

La última prueba protege el otro lado: una regla que rechaza demasiado cerraría la tienda el primer día. La suite no prueba un SKU repetido, una cantidad negativa ni un archivo que no existe.

```python
# practice/m11/broken-stock-files/solution/test_broken_files.py
import pytest

from stockroom.storage import load


@pytest.mark.parametrize("text", [
    pytest.param("not json", id="not json"),
    pytest.param("{}", id="not a list"),
    pytest.param('[{"sku": "CAB-001"}]', id="missing fields"),
])
def test_broken_file_is_refused_with_its_name(tmp_path, text):
    path = tmp_path / "monday.json"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ValueError, match="monday.json is not a valid stock file"):
        load(path)


def test_empty_list_is_a_valid_file(tmp_path):
    path = tmp_path / "monday.json"
    path.write_text("[]", encoding="utf-8")
    assert load(path).products() == []
```

**Lección:** [Archivos temporales con tmp_path](../../modules/m03/tmp-path/README.es.md), [Probar excepciones](../../modules/m01/testing-exceptions/README.es.md), [Pruebas parametrizadas](../../modules/m02/parametrization/README.es.md)

## Mid-level

### 5. Lo que responde la API

Un estado 200 dice que la petición fue aceptada, no que la respuesta sea correcta. La comparación del cuerpo entero nota una cantidad de antes de la retirada, y también notaría un campo que cambia de nombre, lo que rompe el otro programa de la misma manera.

El SKU desconocido tiene un estado documentado y un motivo. Si la aplicación deja de tratar ese caso, el error sale de la aplicación y el cliente de pruebas lo genera dentro de la prueba, donde un servidor real respondería 500. La tercera prueba necesita las dos partes. El estado muestra que el texto fue rechazado, y la segunda petición muestra que nada salió de las existencias.

La suite no dice nada sobre dos programas que retiran al mismo tiempo, ni sobre lo que ocurre en la red. Las otras rutas y el rechazo por encima de las existencias necesitarían sus propias pruebas.

```python
# practice/m11/api-answers/solution/test_answers.py
import pytest
from fastapi.testclient import TestClient

from stockroom.api import create_app
from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def client():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    return TestClient(create_app(stock))


def test_removal_answers_with_the_new_quantity(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 3})
    assert response.status_code == 200
    assert response.json() == {
        "sku": "CAB-001", "name": "USB cable", "quantity": 7, "reorder_point": 4}


def test_unknown_product_is_not_found(client):
    response = client.get("/products/KEY-001")
    assert response.status_code == 404
    assert response.json() == {"detail": "KEY-001 is not in the stock"}


def test_amount_as_text_is_refused_and_changes_nothing(client):
    response = client.post("/products/CAB-001/removals", json={"amount": "3"})
    assert response.status_code == 422
    assert client.get("/products/CAB-001").json()["quantity"] == 10
```

**Lección:** [Probar una API pequeña](../../modules/m05/api-tests/README.es.md), [Estado después de un fallo](../../modules/m02/state-after-failure/README.es.md)

### 6. La segunda importación

La retirada entre las dos importaciones es el paso importante. Sin ella, la tienda y el archivo tienen 10 cables, y una segunda importación que sobrescribe el producto dejaría el mismo número. Con 7 en la tienda y 10 en el archivo, la lista muestra cuál se quedó.

El orden de las filas también es deliberado. El ratón viene después del cable que existe, así que una importación que se detiene en el primer rechazo lo pierde. El total es 1 mientras el archivo tiene 2 productos, así que las dos formas de contar dan números distintos.

Una sola prueba tiene varias comprobaciones, y aquí está bien: describen un único suceso tal como lo ve la persona. Pasa por `main` porque la regla une el archivo, la base de datos y la salida. La suite no cubre un archivo con filas erróneas en la misma importación, ni una base de datos que otro programa está usando.

```python
# practice/m11/second-import/solution/test_second_import.py
import pytest

from stockroom.cli import main

HEADER = "sku,name,quantity,reorder_point\n"


@pytest.fixture
def run(tmp_path, capsys):
    """Run a command on one database. Return the code, the output and the errors."""
    def run(*arguments):
        code = main(["--db", str(tmp_path / "stock.db"), *arguments])
        return code, *capsys.readouterr()
    return run


@pytest.fixture
def import_rows(run, tmp_path):
    """Import a CSV file with these rows."""
    def import_rows(*rows):
        path = tmp_path / "delivery.csv"
        path.write_text(HEADER + "\n".join(rows) + "\n", encoding="utf-8")
        return run("import", str(path))
    return import_rows


def test_second_import_adds_only_what_is_new(import_rows, run):
    import_rows("CAB-001,USB cable,10,4")
    run("remove", "CAB-001", "3")
    code, output, errors = import_rows("CAB-001,USB cable,10,4", "MOU-001,Mouse,9,5")
    assert (code, output) == (1, "1 products added\n")
    assert errors == "CAB-001 is already in the stock\n"
    assert run("list")[1] == "CAB-001      7  USB cable\nMOU-001      9  Mouse\n"
```

**Lección:** [Probar una línea de comandos](../../modules/m05/command-line-tests/README.es.md), [Archivos e importación de CSV](../../modules/m05/files-and-csv/README.es.md), [Elegir el nivel de la prueba](../../modules/m05/choosing-the-level/README.es.md)

### 7. Correo sin servidor

El doble ocupa el lugar de `smtplib.SMTP`, tal como lo encuentra `mail.py`. Todo lo anterior a ese punto es real: la configuración, el mensaje y la llamada. Esto es lo que da valor a la prueba.

El fake guarda el nombre del servidor, así que se nota un nombre fijo en el código: la prueba usa `mail.example.com`, que no es un valor habitual por defecto. El tiempo límite se compara con `None` y no con 10. La regla es que exista un límite, y un cambio de 10 a 15 segundos no debería poner la prueba en rojo. El asunto y el texto son distintos a propósito: con el mismo texto en los dos, un intercambio sería invisible.

Un mock con `autospec` también sería una buena respuesta. El fake es más largo, y sus fallos son más fáciles de leer. Ninguno de los dos demuestra que un servidor real acepte el mensaje, pida una contraseña o esté accesible. Para eso hace falta una prueba en un entorno con un servidor real, ejecutada aparte.

```python
# practice/m11/mail-without-server/solution/test_mail.py
import pytest

from stockroom import mail


class FakeServer:
    """Take the place of smtplib.SMTP and keep what it receives."""

    def __init__(self, host, timeout=None):
        self.host, self.timeout, self.messages = host, timeout, []

    def __enter__(self):
        return self

    def __exit__(self, *error):
        return False

    def send_message(self, message):
        self.messages.append(message)


@pytest.fixture
def servers(monkeypatch):
    """Return the list of the servers that the code opens."""
    opened = []

    def open_server(*arguments, **options):
        opened.append(FakeServer(*arguments, **options))
        return opened[-1]

    monkeypatch.setattr(mail.smtplib, "SMTP", open_server)
    monkeypatch.setenv("STOCKROOM_MAIL_HOST", "mail.example.com")
    return opened


def test_the_configured_server_is_used_with_a_time_limit(servers):
    mail.send_mail("buyer@example.com", "Restock", "MOU-001")
    assert [server.host for server in servers] == ["mail.example.com"]
    assert servers[0].timeout is not None


def test_the_message_has_its_subject_and_text(servers):
    mail.send_mail("buyer@example.com", "Restock", "MOU-001")
    (message,) = servers[0].messages
    assert message["To"] == "buyer@example.com"
    assert message["Subject"] == "Restock"
    assert message.get_content() == "MOU-001\n"
```

**Lección:** [Dónde aplicar el patch y autospec](../../modules/m04/where-to-patch/README.es.md), [Fakes escritos a mano](../../modules/m04/hand-written-fakes/README.es.md), [Reemplazar valores con monkeypatch](../../modules/m04/monkeypatch/README.es.md)

### 8. Un fake que dice la verdad

La fixture parametrizada ejecuta cada regla con los dos historiales, así que una diferencia aparece como un caso en rojo con el nombre del lado que está mal.

El fake guardaba solo el último día de cada SKU, y `test_a_new_alert_does_not_erase_the_one_before` lo muestra. En el archivo inicial esto era invisible, porque su única prueba registraba una sola alerta. Un conjunto de pares de SKU y día es más corto y sigue el contrato entero.

Del lado de la base de datos, se comprueban el día anterior y el día siguiente: una comparación con el signo equivocado acepta uno de los dos. El segundo SKU empieza con las mismas letras que el primero, porque dos SKU muy distintos no notarían un historial que guarda solo parte del código. El registro repetido parece inofensivo, y en una tabla con clave puede ser un error.

El verificador planta defectos solo en `SqliteHistory`, así que no puede decir si ejecutaste el contrato con el fake. El contrato también dice solo lo que dicen estas cuatro reglas. No demuestra que los datos sigan ahí después de cerrar la conexión, porque aquí la base de datos está en memoria.

```python
# practice/m11/trusted-fake/solution/test_history.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.database import SqliteHistory

THURSDAY = date(2027, 1, 14)
FRIDAY = date(2027, 1, 15)
SATURDAY = date(2027, 1, 16)


class FakeHistory:
    """The history of alerts for fast tests, without a database."""

    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.sent

    def record(self, sku, day):
        self.sent.add((sku, day))


@pytest.fixture(params=["fake", "sqlite"])
def history(request):
    if request.param == "fake":
        yield FakeHistory()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteHistory(connection)


def test_an_alert_counts_only_for_its_day(history):
    history.record("CAB-001", FRIDAY)
    sent = [history.was_sent("CAB-001", day) for day in (THURSDAY, FRIDAY, SATURDAY)]
    assert sent == [False, True, False]


def test_a_new_alert_does_not_erase_the_one_before(history):
    history.record("CAB-001", THURSDAY)
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", THURSDAY)


def test_an_alert_counts_only_for_its_sku(history):
    history.record("CAB-001", FRIDAY)
    assert not history.was_sent("CAB-002", FRIDAY)


def test_the_same_alert_can_be_recorded_twice(history):
    history.record("CAB-001", FRIDAY)
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", FRIDAY)
```

**Lección:** [Contratos entre capas](../../modules/m05/contract-between-layers/README.es.md), [Fakes escritos a mano](../../modules/m04/hand-written-fakes/README.es.md), [Fixtures parametrizadas](../../modules/m03/parametrized-fixtures/README.es.md)

## Senior

### 9. Verde aquí, rojo en una máquina limpia

La prueba buscaba el archivo desde la carpeta en la que se inició el comando, y no desde la carpeta en la que está la prueba. `Path(__file__)` es la ruta del archivo de prueba, así que `with_name("supplier.csv")` encuentra el archivo que está a su lado, dondequiera que se copie la suite. Escribir el contenido en `tmp_path` también es una buena respuesta, y deja que quien lee vea los datos. Un archivo es mejor cuando es el que el proveedor envió de verdad.

Omitir la prueba escondería un hecho: la prueba nunca dijo dónde estaban sus datos. Ejecutarla de nuevo no podía ayudar, porque el fallo ocurre siempre en una carpeta nueva.

La prueba inicial contaba los productos y los problemas, así que no podía ver un nombre dañado ni un mensaje sin la columna. Las comparaciones con el producto entero y con el mensaje entero sí pueden.

Ahora la suite no depende de la carpeta. Eso no demuestra que no dependa de nada más en una máquina, como la versión de Python, el sistema operativo o las variables de entorno.

```python
# practice/m11/clean-machine/solution/test_supplier_file.py
from pathlib import Path

from stockroom.importer import read_products
from stockroom.rules import Product

FILE = Path(__file__).with_name("supplier.csv")


def test_the_good_row_keeps_its_accents():
    cable = Product("CAB-001", "Cabo de ligação", quantity=10, reorder_point=4)
    assert read_products(FILE).products == [cable]


def test_the_problem_says_the_line_and_the_column():
    assert read_products(FILE).problems == ["line 3: quantity must be a whole number"]
```

**Lección:** [La suite en la CI](../../modules/m08/suite-in-ci/README.es.md), [Archivos temporales con tmp_path](../../modules/m03/tmp-path/README.es.md)

### 10. Pruebas que no pueden fallar

La primera prueba tiene su `assert` dentro de un bucle, y ningún producto de la fixture necesita reposición. La lista está vacía, así que el bucle nunca se ejecuta. Incluso con un producto que la necesitara, aceptaría una lista siempre vacía. La prueba corregida lleva el ratón a exactamente 5 unidades y dice qué SKU espera.

La segunda acepta cualquier excepción. La llamada no tiene la cantidad, así que Python genera `TypeError` antes de que Stockroom haga nada. La prueba pasaría con cualquier regla. `pytest.raises` necesita la excepción documentada, y `match` muestra que el rechazo tiene el motivo correcto.

La tercera ordena la lista antes de compararla. La prueba hace el trabajo del código y después comprueba su propio trabajo.

Las tres tienen la misma causa: nadie las vio fallar. Un nombre y el color verde son una promesa, y solo un fallo por el motivo correcto la confirma. La suite corregida tiene un ejemplo para cada regla. No prueba, por ejemplo, cómo quedan las existencias después de la retirada rechazada.

```python
# practice/m11/silent-tests/solution/test_database_stock.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product


@pytest.fixture
def stock():
    with closing(sqlite3.connect(":memory:")) as connection:
        stock = SqliteStock(connection)
        stock.add(Product("MOU-001", "Mouse", quantity=9, reorder_point=5))
        stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
        yield stock


def test_only_low_products_need_restock(stock):
    stock.remove("MOU-001", 4)
    assert stock.to_restock() == ["MOU-001"]


def test_a_removal_above_the_stock_is_refused(stock):
    with pytest.raises(InsufficientStock, match="CAB-001 has 10 units, cannot remove 11"):
        stock.remove("CAB-001", 11)


def test_products_come_in_sku_order(stock):
    skus = [product.sku for product in stock.products()]
    assert skus == ["CAB-001", "MOU-001"]
```

**Lección:** [Revisar pruebas](../../modules/m08/reviewing-tests/README.es.md), [Evaluar la suite con defectos plantados](../../modules/m07/planted-defects/README.es.md), [Probar excepciones](../../modules/m01/testing-exceptions/README.es.md)

### 11. Dos comandos, una función

`_change` recibe la operación en `options.change`, y el parser decide cuál es. Las dos funciones antiguas desaparecen, y la diferencia entre los comandos queda en un solo lugar. Otra buena respuesta conserva el nombre de la operación y usa una condición.

Cuando dos funciones se convierten en una, los errores habituales son tres. Los dos comandos pueden acabar con la misma operación: las pruebas usan cantidades y resultados distintos, 15 y 7, así que una operación equivocada cambia el número. El mensaje puede mostrar la cantidad pedida y no el total: 5 y 15 son distintos a propósito. El mensaje también puede escribirse antes de la operación: cuando funciona nadie lo ve, pero una retirada rechazada escribe entonces una cantidad que no existe. Solo la comparación de la salida vacía en el rechazo lo muestra.

Las pruebas son las mismas antes y después del cambio, y eso es lo que las hace útiles. No llaman a `_receive`, `_remove` ni `_change`. Una prueba atada a esos nombres tendría que cambiar junto con el código y no podría decir si el comportamiento se mantuvo.

La prueba fija que cuenta `now has` es una regla de este ejercicio, no un ejemplo para tu propia suite. Lee el texto del código. Y las pruebas no cubren `list`, `import` ni una cantidad que no es un número.

```python
# practice/m11/command-refactor/solution/code/cli.py
"""The command line: python -m stockroom --db stock.db list"""
import argparse
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

from stockroom.database import SqliteStock
from stockroom.importer import read_products
from stockroom.rules import InsufficientStock, needs_restock
from stockroom.stock import UnknownProduct


def main(arguments=None):
    """Run one command. Return 0, or 1 when the stock refuses it."""
    options = _parser().parse_args(arguments)
    with closing(sqlite3.connect(options.db)) as connection:
        try:
            return options.run(SqliteStock(connection), options)
        except (InsufficientStock, UnknownProduct, ValueError, OSError) as error:
            print(f"error: {error}", file=sys.stderr)
            return 1


def _parser():
    parser = argparse.ArgumentParser(prog="stockroom", description="A small inventory.")
    parser.add_argument("--db", required=True, help="the SQLite file, created if missing")
    commands = parser.add_subparsers(required=True, metavar="command")
    command = commands.add_parser("list", help="show the products")
    command.set_defaults(run=_list)
    for name, change in (("receive", SqliteStock.receive), ("remove", SqliteStock.remove)):
        command = commands.add_parser(name, help=f"{name} units of one product")
        command.add_argument("sku")
        command.add_argument("amount", type=int)
        command.set_defaults(run=_change, change=change)
    command = commands.add_parser("import", help="add the products of a CSV file")
    command.add_argument("file", type=Path)
    command.set_defaults(run=_import)
    return parser


def _list(stock, options):
    for product in stock.products():
        mark = "  restock" if needs_restock(product) else ""
        print(f"{product.sku}  {product.quantity:>5}  {product.name}{mark}")
    return 0


def _change(stock, options):
    """Receive or remove units, and only then show the new quantity."""
    options.change(stock, options.sku, options.amount)
    print(f"{options.sku} now has {stock.get(options.sku).quantity} units")
    return 0


def _import(stock, options):
    """Add the good rows and report the others. Any problem gives exit code 1."""
    result = read_products(options.file)
    problems, added = list(result.problems), 0
    for product in result.products:
        try:
            stock.add(product)
            added += 1
        except ValueError as error:
            problems.append(str(error))
    print(f"{added} products added")
    for problem in problems:
        print(problem, file=sys.stderr)
    return 1 if problems else 0
```

```python
# practice/m11/command-refactor/solution/test_commands.py
import pytest

from stockroom.cli import main


@pytest.fixture
def run(tmp_path, capsys):
    """Run a command on a database with 10 cables. Return code, output and errors."""
    def run(*arguments):
        code = main(["--db", str(tmp_path / "stock.db"), *arguments])
        return code, *capsys.readouterr()

    path = tmp_path / "products.csv"
    path.write_text("sku,name,quantity,reorder_point\nCAB-001,USB cable,10,4\n",
                    encoding="utf-8")
    run("import", str(path))
    return run


def test_receive_adds_and_shows_the_total(run):
    assert run("receive", "CAB-001", "5") == (0, "CAB-001 now has 15 units\n", "")


def test_remove_takes_and_shows_the_total(run):
    assert run("remove", "CAB-001", "3") == (0, "CAB-001 now has 7 units\n", "")


@pytest.mark.parametrize(("arguments", "message"), [
    (["remove", "CAB-001", "11"], "CAB-001 has 10 units, cannot remove 11"),
    (["remove", "KEY-001", "1"], "KEY-001 is not in the stock"),
    (["receive", "KEY-001", "1"], "KEY-001 is not in the stock"),
])
def test_refused_command_writes_only_the_error(run, arguments, message):
    assert run(*arguments) == (1, "", f"error: {message}\n")
```

**Lección:** [Refactorizar con pruebas](../../modules/m08/refactoring-with-tests/README.es.md), [Probar código heredado](../../modules/m08/legacy-code/README.es.md), [Probar una línea de comandos](../../modules/m05/command-line-tests/README.es.md)

### 12. Muchas operaciones, una respuesta

El inventario en memoria funciona como un modelo: es simple, así que su respuesta es la esperada, y la prueba no necesita saber ningún resultado de antemano. La propiedad es que los dos siempre coinciden.

Cada defecto plantado necesita una situación a la que los ejemplos pequeños rara vez llegan: un producto que llega a cero, un producto con más de 40 unidades y un pedido con tres productos o más. Nadie tuvo que pensar en ellas, porque la variedad llega hasta allí. La comparación después de cada paso importa igual. Al final de 60 operaciones solo sabrías que algo salió mal, y aquí el mensaje muestra la primera operación que marcó una diferencia.

`random.Random(seed)` hace iguales las ejecuciones. Sin eso, esta sería una prueba inestable: un defecto real aparecería un día y se escondería al siguiente. Las cinco semillas son cinco días distintos, siempre los mismos.

Hay tres límites. Si los dos inventarios tienen el mismo error, coinciden y la prueba queda en verde. Es un riesgo real aquí, porque los dos usan `rules.py`, así que las reglas necesitan sus propios ejemplos. Las cantidades y las semillas elegidas también deciden qué se alcanza: un problema por encima de 1000 unidades seguiría escondido. Y un fallo aquí es un comienzo: redúcelo y escribe una pequeña prueba de regresión con un nombre.

```python
# practice/m11/random-operations/solution/test_two_stocks.py
import random
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

SKUS = ["CAB-001", "HUB-001", "KEY-001", "MOU-001"]


def make_products():
    return [Product(sku, f"Product {sku}", quantity=5, reorder_point=2) for sku in SKUS]


@pytest.fixture
def stocks():
    """Return the same products in memory and in a database."""
    with closing(sqlite3.connect(":memory:")) as connection:
        memory, database = Stock(), SqliteStock(connection)
        for product in make_products():
            memory.add(product)
            database.add(product)
        yield memory, database


def random_operation(rng):
    """Choose the name of an operation and its arguments."""
    if rng.random() < 0.5:
        return "receive", (rng.choice(SKUS), rng.randint(1, 20))
    skus = rng.sample(SKUS, rng.randint(1, 4))
    return "remove_all", ({sku: rng.randint(1, 8) for sku in skus},)


def result(stock, operation, arguments):
    """Return what the operation did: nothing special, or the text of the refusal."""
    try:
        getattr(stock, operation)(*arguments)
    except InsufficientStock as error:
        return str(error)
    return "done"


@pytest.mark.parametrize("seed", range(5))
def test_the_database_does_the_same_as_the_memory(stocks, seed):
    memory, database = stocks
    rng = random.Random(seed)
    for step in range(60):
        operation, arguments = random_operation(rng)
        expected = result(memory, operation, arguments)
        where = f"seed {seed}, step {step}: {operation} {arguments}"
        assert result(database, operation, arguments) == expected, where
        assert database.products() == memory.products(), where
```

**Lección:** [Invariantes y razonamiento por propiedades](../../modules/m02/invariants-and-properties/README.es.md), [Pruebas inestables](../../modules/m07/flaky-tests/README.es.md), [Contratos entre capas](../../modules/m05/contract-between-layers/README.es.md)

## Navegación

[Guía](../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
