# Tu primera fixture

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Mover una preparación repetida a una fixture y pedirla por su nombre

## Prerrequisitos

[Invariantes y razonamiento por propiedades](../../../modules/m02/invariants-and-properties/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Muchas pruebas empiezan con la misma preparación. Cuando se copia de prueba en prueba, las copias se van volviendo distintas, y nadie nota qué diferencia era intencional.

Una fixture es una función que prepara algo para una prueba. La marcas con `@pytest.fixture`, y la prueba la pide escribiendo su nombre como parámetro. Antes de ejecutar la prueba, pytest llama a la fixture y pasa el valor devuelto a ese parámetro.

Por defecto, cada prueba recibe un valor nuevo. Esto importa aquí, porque un `Stock` guarda varios productos y cambia en su lugar: `stock.receive` modifica el propio objeto, a diferencia de la función `receive` de las reglas.

```pycon
>>> from stockroom.rules import Product
>>> from stockroom.stock import Stock
>>> stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
>>> stock.receive("CAB-001", 5)
>>> stock.get("CAB-001").quantity
15
```

Si dos pruebas usaran el mismo inventario, la primera cambiaría lo que ve la segunda.

## Ejemplos

Las dos pruebas piden `stock`. Ninguna llama a la fixture: basta con el nombre del parámetro.

```python
# practice/m03/first-fixture/example/test_stock_fixture.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_adds_units(stock):
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7
```

```bash
python -m pytest -q practice/m03/first-fixture/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m03/first-fixture/example
..                                                                       [100%]
2 passed in 0.01s
```

La primera prueba deja su inventario con 15 unidades. Aun así, la segunda empieza con 10 y termina con 7, porque pytest llamó de nuevo a la fixture para ella.

## Errores comunes

"fixture 'stok' not found": el parámetro no tiene el mismo nombre que ninguna fixture. pytest muestra un ERROR, no un fallo, porque la prueba ni siquiera empezó. "Fixture "stock" called directly": escribiste `stock()` dentro de la prueba; escribe `stock` como parámetro. Llevar a la fixture un valor que explica el resultado: si quien lee lo necesita para entender el `assert`, déjalo en la prueba.

## Seguridad

Una fixture ejecuta código de verdad antes de cada prueba que la pide. Aquí solo crea objetos en memoria. Nunca prepares una prueba con datos de personas o clientes reales.

## Actividad guiada

Las tres pruebas de `practice/m03/first-fixture/start` copian la misma preparación. La última usa `decide_order`, que dice qué ocurre con un pedido: un pedido pagado se envía cuando hay existencias suficientes.

```python
# practice/m03/first-fixture/start/test_stock.py
from stockroom.orders import decide_order
from stockroom.rules import Product
from stockroom.stock import Stock


def test_receive_adds_units():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_takes_units():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7


def test_order_for_all_ten_units_ships():
    stock = Stock([Product("CAB-001", "USB cable", quantity=12, reorder_point=4)])
    cable = stock.get("CAB-001")
    assert decide_order(cable, 10, paid=True, backorder_allowed=False) == "ship"
```

Ejecuta el verificador y mira qué defecto pasa sin ser encontrado:

```bash
python practice/check.py m03/first-fixture
```

Mueve la preparación a una sola fixture llamada `stock`, con 10 unidades, y haz que las tres pruebas la pidan. Ejecuta de nuevo el verificador. ¿Qué copia era distinta, y por qué escondía un defecto? Compara con la [respuesta](../answers/README.es.md#tu-primera-fixture).

## Resumen

Una fixture da un solo lugar y un nombre a una preparación. La prueba la pide con un parámetro y, por defecto, recibe un valor nuevo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Preparación y limpieza con yield](../setup-and-cleanup/README.es.md)
