# Fixtures parametrizadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ejecutar las mismas pruebas en más de un contexto preparado

## Prerrequisitos

[Fábricas de datos](../data-factories/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Parametrizar una prueba, como en M02, cambia sus entradas. A veces las entradas son las mismas y lo que cambia es el punto de partida: el mismo inventario puede estar recién creado o haberse leído de un archivo. Las reglas deben cumplirse en los dos contextos.

Una fixture también puede tener parámetros. Con `@pytest.fixture(params=[...])`, pytest la prepara una vez para cada valor y repite cada prueba que la pide. Dentro de la fixture, `request.param` es el valor actual. `request` es un parámetro que rellena el propio pytest.

Elige esto cuando todas las pruebas deben cumplirse en todos los contextos. Si el resultado esperado cambia con el caso, parametriza la prueba.

## Ejemplos

Dos pruebas, dos contextos, cuatro ejecuciones:

```python
# practice/m03/parametrized-fixtures/example/test_contexts.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.fixture(params=["new", "loaded"])
def stock(request, tmp_path):
    if request.param == "new":
        return make_stock()
    path = tmp_path / "stock.json"
    save(make_stock(), path)
    return load(path)


def test_only_the_mouse_needs_restock(stock):
    assert stock.to_restock() == ["MOU-001"]


def test_all_the_cables_can_leave(stock):
    stock.remove("CAB-001", 10)
    assert stock.get("CAB-001").quantity == 0
```

```bash
python -m pytest --collect-only -q practice/m03/parametrized-fixtures/example
python -m pytest -q practice/m03/parametrized-fixtures/example
```

## Resultados esperados

El contexto aparece entre corchetes en el nombre de cada prueba:

```text
$ python -m pytest --collect-only -q practice/m03/parametrized-fixtures/example
practice/m03/parametrized-fixtures/example/test_contexts.py::test_only_the_mouse_needs_restock[new]
practice/m03/parametrized-fixtures/example/test_contexts.py::test_only_the_mouse_needs_restock[loaded]
practice/m03/parametrized-fixtures/example/test_contexts.py::test_all_the_cables_can_leave[new]
practice/m03/parametrized-fixtures/example/test_contexts.py::test_all_the_cables_can_leave[loaded]

4 tests collected in 0.01s
```

```text
$ python -m pytest -q practice/m03/parametrized-fixtures/example
....                                                                     [100%]
4 passed in 0.02s
```

Supón que `save` perdiera el punto de reposición. El ratón volvería del archivo con 0, y solo fallaría `test_only_the_mouse_needs_restock[loaded]`. El nombre ya dice dónde buscar: en el archivo, no en la regla.

## Errores comunes

Escribir `if` en la prueba para saber qué contexto se está ejecutando: entonces las pruebas ya no son las mismas, y es mejor separarlas. Añadir contextos que no pueden romper nada nuevo: cada uno repite todas las pruebas, y la ejecución se vuelve más lenta. Combinar dos fixtures con parámetros sin darse cuenta: con dos contextos en una y tres en la otra, cada prueba que pide las dos se ejecuta seis veces.

## Seguridad

Cada contexto debe partir de sus propios datos. Aquí `make_stock()` crea un inventario nuevo cada vez, y `tmp_path` da una carpeta nueva a cada ejecución. No reutilices un objeto entre contextos.

## Actividad guiada

Un inventario debe funcionar con normalidad después de rechazar un pedido. En `practice/m03/parametrized-fixtures/start`, las pruebas solo usan un inventario nuevo. Los datos y las dos pruebas son los mismos del ejemplo, y la fixture es esta:

```python
# from practice/m03/parametrized-fixtures/start/test_refusal.py
@pytest.fixture
def stock():
    return make_stock()
```

Ejecuta el verificador y mira qué pasa sin ser encontrado. Después da a la fixture dos contextos, `new` y `after_refusal`. En el segundo, antes de devolver el inventario, llama a `remove_all` con 2 cables y 4 ratones, y espera el rechazo con `pytest.raises(InsufficientStock)`. Solo hay 3 ratones, así que no debería salir nada. No cambies las pruebas.

```bash
python practice/check.py m03/parametrized-fixtures
```

¿Qué prueba encuentra el defecto, y en qué contexto? Compara con la [respuesta](../answers/README.es.md#fixtures-parametrizadas).

## Resumen

Una fixture con parámetros repite las mismas pruebas desde puntos de partida distintos. Úsala cuando el resultado esperado no cambia, y da un nombre claro a cada contexto.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Fábricas de datos](../data-factories/README.es.md) · [Siguiente: Aislamiento y orden de las pruebas](../isolation-and-order/README.es.md)
