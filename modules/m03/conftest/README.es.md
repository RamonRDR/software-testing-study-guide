# Compartir fixtures con conftest.py

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Compartir fixtures por carpeta y explicar de dónde viene cada una

## Prerrequisitos

[Alcance de las fixtures](../fixture-scope/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Una fixture escrita en un archivo de prueba solo está disponible en ese archivo. Para compartirla, escríbela en un archivo llamado `conftest.py`. Las pruebas de la misma carpeta, y de las carpetas que contiene, pueden entonces pedirla por su nombre, sin ningún import. pytest encuentra el archivo por su nombre.

Cuando una prueba pide una fixture, pytest busca el nombre en el archivo de prueba, luego en el `conftest.py` de la misma carpeta, luego en la carpeta de arriba, y así sucesivamente. Gana la más cercana. Por eso el mismo nombre puede significar datos distintos en dos carpetas, y quien mira el `conftest.py` equivocado entiende mal la prueba.

Deja la fixture lo más cerca posible de las pruebas que la usan: en el archivo de prueba mientras un solo archivo la necesita, y en `conftest.py` cuando la necesitan dos.

## Ejemplos

Esta carpeta tiene dos archivos `conftest.py`, y cada uno define `stock`:

```text
example/
  conftest.py
  test_full.py
  low/
    conftest.py
    test_low.py
```

El primero está en `example`:

```python
# practice/m03/conftest/example/conftest.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    """Ten cables, above the reorder point."""
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
```

El que está en `low` usa el mismo nombre:

```python
# from practice/m03/conftest/example/low/conftest.py
@pytest.fixture
def stock():
    """Two cables, below the reorder point."""
    return Stock([Product("CAB-001", "USB cable", quantity=2, reorder_point=4)])
```

Dos pruebas piden `stock`:

```python
# practice/m03/conftest/example/test_full.py
def test_full_stock_needs_nothing(stock):
    assert stock.to_restock() == []
```

```python
# practice/m03/conftest/example/low/test_low.py
def test_low_stock_needs_cables(stock):
    assert stock.to_restock() == ["CAB-001"]
```

El segundo comando de abajo no ejecuta las pruebas. Muestra qué fixtures usa cada prueba y dónde se escribió cada una:

```bash
python -m pytest -q practice/m03/conftest/example
python -m pytest -q --fixtures-per-test practice/m03/conftest/example
```

## Resultados esperados

Las dos pruebas pasan, aunque esperan respuestas opuestas de una fixture con el mismo nombre:

```text
$ python -m pytest -q practice/m03/conftest/example
..                                                                       [100%]
2 passed in 0.01s
```

Estas son las líneas del segundo comando que importan: el archivo, la línea y el texto de cada fixture.

```text
stock -- practice/m03/conftest/example/low/conftest.py:8
    Two cables, below the reorder point.
stock -- practice/m03/conftest/example/conftest.py:8
    Ten cables, above the reorder point.
```

`test_low.py` recibió la de su propia carpeta. `test_full.py` recibió la de `example`, porque pytest nunca busca en las carpetas de abajo.

## Errores comunes

Escribir `from conftest import stock`: pide la fixture con un parámetro, sin importarla. Llamar al archivo `conftests.py` o `fixtures.py`: pytest no busca esos nombres. Poner todas las fixtures en el `conftest.py` de arriba: el archivo crece, y nadie sabe quién usa cada una. Repetir un nombre para datos distintos sin necesidad: dos nombres, como `full_stock` y `low_stock`, son más claros.

## Seguridad

Una fixture en `conftest.py` puede afectar a muchas pruebas. Antes de cambiar sus datos, ejecuta la suite completa, no solo el archivo que tienes delante.

## Actividad guiada

En `practice/m03/conftest/start`, la fixture está dentro de `test_add.py`:

```python
# practice/m03/conftest/start/test_add.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_add_rejects_a_repeated_sku(stock):
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))
```

Las pruebas de `test_remove_all.py` necesitan los mismos datos:

```python
# practice/m03/conftest/start/test_remove_all.py
import pytest

from stockroom.rules import InsufficientStock


def test_refused_remove_all_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10
```

Ejecuta el verificador y lee el error. Después comparte la fixture sin copiarla, elimina los imports que ya no se usan y ejecuta de nuevo el verificador:

```bash
python practice/check.py m03/conftest
```

Ahora vuelve al ejemplo. Si borraras `low/conftest.py`, ¿qué `stock` recibiría `test_low.py`, y pasaría? Compara con la [respuesta](../answers/README.es.md#compartir-fixtures-con-conftestpy).

## Resumen

`conftest.py` comparte fixtures con su carpeta y con las carpetas que contiene, y gana la definición más cercana. Ante la duda, `--fixtures-per-test` dice de dónde viene cada una.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Alcance de las fixtures](../fixture-scope/README.es.md) · [Siguiente: Archivos temporales con tmp_path](../tmp-path/README.es.md)
