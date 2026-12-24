# Quiz Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nivel:** Mid-level

**Cómo usar.** Responde a las 12 preguntas antes de abrir las respuestas. La comparación es exacta: la letra, verdadero o falso, o el mismo texto. Un resultado no certifica un nivel. Muestra qué lecciones conviene releer.

## Pregunta 1

`quiz-mid-01` · Dificultad: difícil

`notify` empieza con esta línea: `skus = [sku for sku in stock.to_restock() if not history.was_sent(sku, today)]`. Cuando la lista está vacía, devuelve `[]` y no envía nada. El ratón necesita reposición. ¿Qué imprime este código?

```python
from datetime import date
from unittest.mock import Mock

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock

stock = Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])
history = Mock()
send = Mock()
result = notify(stock, send, history, date(2027, 1, 15))
print(len(result), send.call_count)
```

Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.

## Pregunta 2

`quiz-mid-02` · Dificultad: fácil

La fixture `connection` abre una base de datos en memoria. ¿Qué tipo de doble es `send` en esta prueba?

```python
from datetime import date

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock


def test_the_subject_counts_the_products(connection):
    subjects = []

    def send(subject, text):
        subjects.append(subject)

    stock = Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])
    notify(stock, send, SqliteHistory(connection), date(2027, 1, 15))
    assert subjects == ["Products to restock: 1"]
```

- a) Un spy, porque anota las llamadas y la prueba lee las notas
- b) Un stub, porque le da a la función una respuesta fija
- c) Un fake, porque entrega el mensaje de una forma más simple
- d) Un mock, porque la prueba le pregunta si ocurrió una llamada

## Pregunta 3

`quiz-mid-03` · Dificultad: media

Esta es una parte de `cli.py`. Una prueba del comando `import` quiere reemplazar `read_products`, para que no se lea ningún archivo. ¿Qué destino necesita `patch`?

```python
# stockroom/cli.py
from stockroom.importer import read_products


def _import(stock, options):
    result = read_products(options.file)
    ...
```

- a) `"stockroom.importer.read_products"`
- b) `"stockroom.cli.importer.read_products"`
- c) `"stockroom.cli._import.read_products"`
- d) `"stockroom.cli.read_products"`

## Pregunta 4

`quiz-mid-04` · Dificultad: fácil

`new_reference` devuelve un texto como `ORD-20270115-0427`, con la fecha de `clock` y un número de `rng`. Esta prueba pasa cualquier día y en todas las ejecuciones.

```python
import random
from datetime import date

from stockroom.references import new_reference


def fixed_day():
    return date(2027, 1, 15)


def test_the_same_seed_gives_the_same_reference():
    first = new_reference(clock=fixed_day, rng=random.Random(7))
    second = new_reference(clock=fixed_day, rng=random.Random(7))
    assert first == second
```

¿Verdadero o falso?

## Pregunta 5

`quiz-mid-05` · Dificultad: difícil

Las unidades recibidas ayer no están hoy en la base. El código perdió el bloque que menciona el comentario. ¿Qué prueba detecta ese defecto?

```python
class SqliteStock:
    ...

    def receive(self, sku, amount):
        """Add units to one product."""
        # The correct code has "with self._connection:" around this line.
        self._save(rules.receive(self.get(sku), amount))
```

- a) Recibir unidades y después leerlas con la misma conexión al archivo
- b) Recibir unidades y después leerlas con una segunda conexión al archivo
- c) Comprobar `rules.receive` en memoria con la cantidad mínima y otras mayores
- d) Reemplazar la conexión por un mock y comprobar que se llamó a `execute`

## Pregunta 6

`quiz-mid-06` · Dificultad: media

`remove_all` trabaja dentro de una transacción, un grupo de cambios que se guarda por completo o no se guarda. ¿Qué imprime este código?

```python
import sqlite3
from contextlib import closing

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product

with closing(sqlite3.connect(":memory:")) as connection:
    stock = SqliteStock(connection)
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    try:
        stock.remove_all({"CAB-001": 4, "MOU-001": 5})
    except InsufficientStock:
        print(stock.get("CAB-001").quantity)
```

Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.

## Pregunta 7

`quiz-mid-07` · Dificultad: media

El cable tiene 10 unidades. Una prueba llama a `main` para retirar 99 y después lee `capsys.readouterr()`. ¿Qué debe esperar?

```python
def main(arguments=None):
    """Run one command. Return 0, or 1 when the stock refuses it."""
    options = _parser().parse_args(arguments)
    with closing(sqlite3.connect(options.db)) as connection:
        try:
            return options.run(SqliteStock(connection), options)
        except (InsufficientStock, UnknownProduct, ValueError, OSError) as error:
            print(f"error: {error}", file=sys.stderr)
            return 1
```

- a) El valor de retorno 1, el mensaje en `err` y nada en `out`
- b) El valor de retorno 1, el mensaje en `out` y nada en `err`
- c) La excepción `InsufficientStock`, capturada con `pytest.raises`
- d) El código de salida 2 de `argparse` y el uso correcto en `err`

## Pregunta 8

`quiz-mid-08` · Dificultad: media

`read_products` conserva las filas buenas, informa de las demás y rechaza un SKU que ya apareció en el archivo. ¿Qué hay en `result`?

```python
def test_a_file_with_good_and_bad_rows(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(
        "sku,name,quantity,reorder_point\n"
        "CAB-001,USB cable,10,4\n"
        "MOU-001,Mouse,three,5\n"
        "CAB-001,Long cable,2,1\n"
        "KEY-001,Keyboard,0,2\n", encoding="utf-8")
    result = read_products(path)
```

- a) Un producto y tres problemas
- b) Tres productos y un problema
- c) Dos productos y dos problemas
- d) Nada, porque la llamada genera `ValueError`

## Pregunta 9

`quiz-mid-09` · Dificultad: difícil

Este inventario está vacío. La API responde 404 para un SKU desconocido, 409 cuando no hay existencias suficientes y 422 para datos que no son válidos. La menor cantidad válida es 1. ¿Qué imprime este código?

```python
from fastapi.testclient import TestClient

from stockroom.api import create_app
from stockroom.stock import Stock

client = TestClient(create_app(Stock()))
response = client.post("/products/CAB-001/removals", json={"amount": 0})
print(response.status_code)
```

Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.

## Pregunta 10

`quiz-mid-10` · Dificultad: difícil

El archivo contiene `[{"sku": "CAB-001"}]`, y `load` falla. El traceback muestra dos excepciones. ¿Dónde está el origen del problema?

```python
def load(path):
    """Return the stock saved in path."""
    try:
        items = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(items, list):
            raise ValueError("the file must contain a list of products")
        return Stock(Product(**item) for item in items)
    except (ValueError, TypeError) as error:
        raise ValueError(f"{path.name} is not a valid stock file") from error
```

- a) En la primera excepción: un `ValueError`, porque el texto no es JSON
- b) En la última excepción: un `ValueError`, porque el nombre del archivo está mal
- c) En la última excepción: un segundo defecto, en el código que trata la primera
- d) En la primera excepción: un `TypeError`, porque faltan campos

## Pregunta 11

`quiz-mid-11` · Dificultad: media

Vas a ejecutar `git bisect run` con una prueba nueva como comprobación. ¿Por qué el archivo de la prueba no debe estar en ningún commit?

- a) Porque Git cambia los archivos en cada paso, y un commit antiguo no tendría la prueba
- b) Porque Git solo lee el código de salida de pytest para archivos que no sigue
- c) Porque el commit con la prueba sería el último, y Git lo consideraría malo
- d) Porque pytest no encuentra pruebas nuevas en los archivos de un commit antiguo

## Pregunta 12

`quiz-mid-12` · Dificultad: difícil

Una versión antigua de `remove_all` retiraba las unidades de un producto cada vez, en el orden del diccionario, y se detenía en el primer rechazo. Esta prueba de regresión falla en esa versión.

```python
def test_a_refused_order_changes_nothing():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
    with pytest.raises(InsufficientStock):
        stock.remove_all({"MOU-001": 5, "CAB-001": 4})
    assert stock.get("CAB-001").quantity == 10
```

¿Verdadero o falso?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Respuestas](answers/README.es.md)
