# Alcance de las fixtures

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir un alcance sopesando velocidad y aislamiento

## Prerrequisitos

[Preparación y limpieza con yield](../setup-and-cleanup/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

El alcance (scope) de una fixture dice cuánto dura su valor. Por defecto, con `function`, cada prueba recibe uno nuevo. Con `scope="module"`, todas las pruebas de un archivo comparten un valor, y con `scope="session"`, todas las de la ejecución. El código posterior a `yield` se ejecuta entonces una sola vez, cuando termina la última de esas pruebas.

Un alcance mayor ahorra tiempo cuando la preparación es lenta. A cambio, pierdes aislamiento: una prueba pasa a poder afectar el resultado de otra. Haz dos preguntas, en este orden:

1. ¿Puede una prueba cambiar el valor? Si puede, mantén `function`.
2. Si no puede, ¿la preparación es tan lenta como para importar? Si no lo es, mantén también `function`.

Un `Product` no se puede cambiar, así que las pruebas pueden compartirlo. Un `Stock` sí cambia, así que no pueden compartirlo.

## Ejemplos

Aquí un archivo entero comparte un inventario:

```python
# practice/m03/fixture-scope/example/test_shared_stock.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture(scope="module")
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_adds_units(stock):
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    cable = stock.get("CAB-001")
    assert cable.quantity == 7
```

En el segundo archivo, solo se comparten los productos, y cada prueba construye su propio inventario con ellos. Una fixture pide otra igual que una prueba, con un parámetro:

```python
# from practice/m03/fixture-scope/example/test_shared_products.py
@pytest.fixture(scope="module")
def products():
    return (Product("CAB-001", "USB cable", quantity=10, reorder_point=4),)


@pytest.fixture
def stock(products):
    return Stock(products)
```

La opción `--setup-show` muestra cuándo se prepara (SETUP) y se limpia (TEARDOWN) cada fixture. La letra es el alcance: `M` de module, `F` de function.

```bash
python -m pytest -q --tb=short --setup-show practice/m03/fixture-scope/example/test_shared_stock.py
python -m pytest -q --setup-show practice/m03/fixture-scope/example/test_shared_products.py
```

## Resultados esperados

Con el inventario compartido, hay un SETUP para dos pruebas. La segunda prueba esperaba 10 menos 3, pero la primera ya había sumado 5, así que encontró 12:

```text
$ python -m pytest -q --tb=short --setup-show practice/m03/fixture-scope/example/test_shared_stock.py
    SETUP    M stock
        practice/m03/fixture-scope/example/test_shared_stock.py::test_receive_adds_units (fixtures used: stock) .
        practice/m03/fixture-scope/example/test_shared_stock.py::test_remove_takes_units (fixtures used: stock) F
    TEARDOWN M stock
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m03/fixture-scope/example/test_shared_stock.py:21: in test_remove_takes_units
    assert cable.quantity == 7
E   AssertionError: assert 12 == 7
E    +  where 12 = Product(sku='CAB-001', name='USB cable', quantity=12, reorder_point=4).quantity
=========================== short test summary info ============================
FAILED practice/m03/fixture-scope/example/test_shared_stock.py::test_remove_takes_units
1 failed, 1 passed in 0.02s
```

En el segundo archivo, `products` se prepara una vez y `stock`, dos:

```text
$ python -m pytest -q --setup-show practice/m03/fixture-scope/example/test_shared_products.py
    SETUP    M products
        SETUP    F stock (fixtures used: products)
        practice/m03/fixture-scope/example/test_shared_products.py::test_receive_adds_units (fixtures used: products, stock) .
        TEARDOWN F stock
        SETUP    F stock (fixtures used: products)
        practice/m03/fixture-scope/example/test_shared_products.py::test_remove_takes_units (fixtures used: products, stock) .
        TEARDOWN F stock
    TEARDOWN M products
2 passed in 0.01s
```

## Errores comunes

Ampliar el alcance para ganar tiempo sin medir: crear un objeto pequeño no cuesta casi nada. "ScopeMismatch": una fixture de alcance mayor pidió otra de alcance menor, que terminaría demasiado pronto. Corregir el número esperado para que pase la versión compartida: 12 solo sería correcto mientras la otra prueba se ejecute antes.

## Seguridad

Con un alcance mayor, el recurso sigue abierto hasta la última prueba que lo comparte. Ten aún más cuidado cuando es algo externo a la prueba, como un archivo.

## Actividad guiada

Este archivo pasa, y aun así el inventario compartido esconde un defecto:

```python
# practice/m03/fixture-scope/start/test_restock.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture(scope="module")
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=4, reorder_point=4)])


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 2)
    assert stock.get("CAB-001").quantity == 2


def test_product_at_its_reorder_point_needs_restock(stock):
    assert stock.to_restock() == ["CAB-001"]
```

Ejecuta el verificador. ¿Qué regla queda sin comprobar, y cuántas unidades ve en realidad la segunda prueba? Corrige el alcance y ejecuta de nuevo el verificador:

```bash
python practice/check.py m03/fixture-scope
```

Después elige un alcance para cada fixture y di por qué:

1. Una tupla con tres productos.
2. Una tabla de precios que tarda cuatro segundos en construirse y que las pruebas solo leen.
3. Un `Stock` que tarda cuatro segundos en construirse y que algunas pruebas cambian.

Compara con la [respuesta](../answers/README.es.md#alcance-de-las-fixtures).

## Resumen

Empieza con `function`. Amplía el alcance solo para algo lento que ninguna prueba cambia. Un objeto compartido que cambia puede hacer fallar una prueba, o hacerla pasar escondiendo un defecto.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Preparación y limpieza con yield](../setup-and-cleanup/README.es.md) · [Siguiente: Compartir fixtures con conftest.py](../conftest/README.es.md)
