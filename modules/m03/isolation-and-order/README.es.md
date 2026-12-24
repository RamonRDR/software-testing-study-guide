# Aislamiento y orden de las pruebas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar y eliminar estado compartido entre pruebas

## Prerrequisitos

[Fixtures parametrizadas](../parametrized-fixtures/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Una prueba aislada da el mismo resultado sola, con las demás y en cualquier orden. Cuando las pruebas comparten algo que cambia, una puede depender de lo que otra hizo antes. La suite pasa hasta que alguien ejecuta una sola prueba, elimina una o cambia el orden.

Lo compartido suele pasar inadvertido:

- un objeto o diccionario creado al principio del archivo;
- una fixture de alcance mayor cuyo valor cambia;
- un atributo de clase;
- un archivo en un lugar fijo.

pytest ejecuta las pruebas de un archivo de arriba abajo y no tiene una opción propia para invertirlas. Pero, cuando escribes node IDs en la línea de comandos, las ejecuta en el orden en que las escribiste.

## Ejemplos

Este archivo tiene un único inventario, creado cuando se importa el archivo:

```python
# practice/m03/isolation-and-order/example/test_order.py
from stockroom.rules import Product
from stockroom.stock import Stock

STOCK = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_adds_units():
    STOCK.receive("CAB-001", 5)
    cable = STOCK.get("CAB-001")
    assert cable.quantity == 15


def test_remove_takes_units():
    STOCK.remove("CAB-001", 3)
    cable = STOCK.get("CAB-001")
    assert cable.quantity == 12
```

Ejecútalo normalmente y después con las dos pruebas en el orden contrario:

```bash
python -m pytest -q practice/m03/isolation-and-order/example/test_order.py
python -m pytest -q --tb=short practice/m03/isolation-and-order/example/test_order.py::test_remove_takes_units practice/m03/isolation-and-order/example/test_order.py::test_receive_adds_units
```

## Resultados esperados

En el orden del archivo, todo parece bien:

```text
$ python -m pytest -q practice/m03/isolation-and-order/example/test_order.py
..                                                                       [100%]
2 passed in 0.01s
```

En el orden contrario, las dos fallan:

```text
$ python -m pytest -q --tb=short practice/m03/isolation-and-order/example/test_order.py::test_remove_takes_units practice/m03/isolation-and-order/example/test_order.py::test_receive_adds_units
FF                                                                       [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m03/isolation-and-order/example/test_order.py:17: in test_remove_takes_units
    assert cable.quantity == 12
E   AssertionError: assert 7 == 12
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
___________________________ test_receive_adds_units ____________________________
practice/m03/isolation-and-order/example/test_order.py:11: in test_receive_adds_units
    assert cable.quantity == 15
E   AssertionError: assert 12 == 15
E    +  where 12 = Product(sku='CAB-001', name='USB cable', quantity=12, reorder_point=4).quantity
=========================== short test summary info ============================
FAILED practice/m03/isolation-and-order/example/test_order.py::test_remove_takes_units
FAILED practice/m03/isolation-and-order/example/test_order.py::test_receive_adds_units
2 failed in 0.02s
```

El número 12 era la pista. La prueba dice que retira 3 unidades, pero nada en ella explica el 12: son 10, más las 5 de la otra prueba, menos 3. La solución es dar a cada prueba su propio inventario, con una fixture de alcance `function`, y esperar 7.

## Errores comunes

Fijar el orden para que la suite pase: la dependencia sigue ahí, solo que escondida. Deshacer el cambio al final de la prueba: eso no se ejecuta si la prueba falla. Copiar en el `assert` el número del fallo: primero averigua quién cambió los datos. Mirar solo la prueba que falló: muchas veces la que cambió el estado compartido pasó.

## Seguridad

Cuando las pruebas comparten algo real, como un archivo o una base de datos, el orden también puede decidir qué se borra. Aísla eso primero.

## Actividad guiada

Este archivo pasa en su propio orden, pero comparte dos cosas entre las pruebas:

```python
# practice/m03/isolation-and-order/start/test_orders.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

ORDER = {"CAB-001": 2, "MOU-001": 1}


@pytest.fixture(scope="module")
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove_all_takes_the_units(stock):
    stock.remove_all(ORDER)
    assert stock.get("CAB-001").quantity == 8


def test_refused_order_changes_nothing(stock):
    ORDER["MOU-001"] = 4
    with pytest.raises(InsufficientStock):
        stock.remove_all(ORDER)
    assert stock.get("CAB-001").quantity == 8
```

En este ejercicio el verificador también ejecuta la suite desde la última prueba hasta la primera. Ejecuta los tres comandos:

```bash
python -m pytest -q practice/m03/isolation-and-order/start
python -m pytest -q --tb=short practice/m03/isolation-and-order/start/test_orders.py::test_refused_order_changes_nothing practice/m03/isolation-and-order/start/test_orders.py::test_remove_all_takes_the_units
python practice/check.py m03/isolation-and-order
```

Encuentra las dos cosas compartidas y da a cada prueba sus propios datos. También tiene que cambiar un número esperado. Termina cuando el verificador acepte la suite. ¿Por qué no basta con corregir el alcance de la fixture? Compara con la [respuesta](../answers/README.es.md#aislamiento-y-orden-de-las-pruebas).

## Resumen

Si una prueba solo pasa después de otra, comparten estado. Ejecútala sola y en otro orden, encuentra qué cambia y da a cada prueba sus propios datos. El próximo módulo muestra qué hacer cuando el código depende de algo que una prueba no puede crear.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Fixtures parametrizadas](../parametrized-fixtures/README.es.md)
