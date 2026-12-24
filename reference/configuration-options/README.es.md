# Opciones de configuración

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Ajustes del proyecto, guardados en la tabla `[tool.pytest.ini_options]` de `pyproject.toml`, para que todos ejecuten las pruebas de la misma manera.

## `testpaths`

**Finalidad:** Indica dónde buscar pruebas cuando el comando no tiene ruta. Un comando con ruta ignora esta opción.

**Firma:** `testpaths = ["folder", ...]`

**Ejemplo:**

```toml
# from pyproject.toml
# Run pytest from this folder: python -m pytest
testpaths = ["tests"]
```

**Lección:** [Archivos de prueba y estructura del proyecto](../../modules/m00/test-layout/README.es.md)

## `pythonpath`

**Finalidad:** Añade carpetas a la ruta de importación, para que `from stockroom.rules import Product` funcione. Las carpetas son relativas a la que contiene `pyproject.toml`.

**Firma:** `pythonpath = ["folder", ...]`

**Ejemplo:**

```toml
# from pyproject.toml
pythonpath = ["."]
```

**Lección:** [Archivos de prueba y estructura del proyecto](../../modules/m00/test-layout/README.es.md)

## `addopts`

**Finalidad:** Añade opciones a todos los comandos. Deja aquí solo lo que toda ejecución necesita: una opción que oculta pruebas las ocultaría a todos.

**Firma:** `addopts = ["option", ...]`

**Ejemplo:**

```toml
# from pyproject.toml
addopts = ["--strict-markers", "--strict-config", "--import-mode=importlib"]
```

**Lección:** [Archivos de prueba y estructura del proyecto](../../modules/m00/test-layout/README.es.md)

## `markers`

**Finalidad:** Registra los marcadores del proyecto. El texto después de los dos puntos aparece en `python -m pytest --markers`.

**Firma:** `markers = ["name: description", ...]`

**Ejemplo:**

```toml
# from pyproject.toml
markers = ["slow: takes longer than the others"]
```

**Lección:** [Marcadores, skip y xfail](../../modules/m01/markers-skip-xfail/README.es.md)

## `--strict-markers`

**Finalidad:** Detiene la ejecución ante un marcador que no está registrado. Sin esta opción, el nombre equivocado de abajo solo da un aviso, y `-m "not slow"` sigue ejecutando la prueba.

**Firma:** `addopts = ["--strict-markers"]`

**Ejemplo:**

```python
# from practice/m01/markers-skip-xfail/example/test_typo.py
@pytest.mark.slwo
def test_receive_adds_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(cable, 5).quantity == 15
```

**Lección:** [Marcadores, skip y xfail](../../modules/m01/markers-skip-xfail/README.es.md)

## `--strict-config`

**Finalidad:** Convierte un ajuste desconocido en un error, para que un error de escritura no pase inadvertido. Aquí, `-o` define un `testpaths` mal escrito para una sola ejecución.

**Firma:** `addopts = ["--strict-config"]`

**Ejemplo:**

```text
$ python -m pytest -q -o testpats=tests practice/m10/configuration-options/full
no tests ran in 0.01s
ERROR: Unknown config option: testpats
```

**Lección:** [Archivos de prueba y estructura del proyecto](../../modules/m00/test-layout/README.es.md)

## `--import-mode`

**Finalidad:** Elige cómo se importan los archivos de prueba. Con `importlib`, dos carpetas pueden tener un archivo con el mismo nombre. Con el valor por defecto, `prepend`, dos archivos así, sin `__init__.py`, provocan el error "import file mismatch".

**Firma:** `--import-mode=mode`, `mode`: `prepend`, `append`, `importlib`

**Ejemplo:**

```python
# from practice/m10/configuration-options/low/test_stock.py
# The folder "full" has a file with this same name.
from stockroom.rules import Product
from stockroom.stock import Stock


def test_a_low_stock_needs_cables():
    cable = Product("CAB-001", "USB cable", quantity=2, reorder_point=4)
    assert Stock([cable]).to_restock() == ["CAB-001"]
```

**Lección:** [Archivos de prueba y estructura del proyecto](../../modules/m00/test-layout/README.es.md)

## `xfail_strict`

**Finalidad:** Hace fallar una prueba marcada con `xfail` que pasa, para que nadie olvide un marcador antiguo. En pytest 9, el ajuste también se llama `strict_xfail`.

**Firma:** `xfail_strict = true`

**Ejemplo:**

```python
# from practice/m10/configuration-options/test_xfail.py
@pytest.mark.xfail(reason="remove refuses the last unit")
def test_remove_can_empty_the_stock():
    # Wrong on purpose: the reason is no longer true, so the test passes.
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0
```

**Lección:** [Marcadores, skip y xfail](../../modules/m01/markers-skip-xfail/README.es.md)

## Ejecutar los ejemplos

Los dos archivos llamados `test_stock.py` pasan. La prueba con el `xfail` olvidado falla a propósito:

```text
$ python -m pytest -q practice/m10/configuration-options
..F                                                                      [100%]
=================================== FAILURES ===================================
_______________________ test_remove_can_empty_the_stock ________________________
[XPASS(strict)] remove refuses the last unit
=========================== short test summary info ============================
FAILED practice/m10/configuration-options/test_xfail.py::test_remove_can_empty_the_stock
1 failed, 2 passed in 0.01s
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Opciones de línea de comandos](../command-line-options/README.es.md) · [Siguiente: Aserciones y excepciones](../assertions-and-exceptions/README.es.md)
