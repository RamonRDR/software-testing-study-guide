# Archivos de prueba y estructura del proyecto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Organizar código y pruebas para que pytest encuentre e importe ambos

## Prerrequisitos

[Ver fallar una prueba](../watching-a-test-fail/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Encontrar las pruebas se llama recolección. Por defecto, pytest entra en las carpetas que recibe, abre los archivos llamados `test_*.py` o `*_test.py` y recolecta las funciones cuyo nombre empieza con `test`. Lo demás se ignora sin aviso, y una prueba olvidada se ve igual que una prueba que no existe.

Código y pruebas viven en carpetas separadas, para que el producto no dependa de sus pruebas:

```text
stockroom/
  pyproject.toml
  stockroom/
    __init__.py
    rules.py
    ...
  tests/
    test_rules.py
    ...
  practice/
    check.py
    m00/
```

El `stockroom` de fuera es la carpeta del proyecto. El de dentro es el paquete, el código que importas.

## Ejemplos

El proyecto le dice a pytest cómo trabajar en el archivo `pyproject.toml`:

```toml
# pyproject.toml
[tool.pytest.ini_options]
# Run pytest from this folder: python -m pytest
testpaths = ["tests"]
pythonpath = ["."]
addopts = ["--strict-markers", "--strict-config", "--import-mode=importlib"]
xfail_strict = true
markers = ["slow: takes longer than the others"]
```

- `testpaths`: dónde buscar cuando no indicas una ruta. Por eso `practice`, con pruebas que fallan a propósito, no entra en la ejecución normal.
- `pythonpath`: añade esta carpeta a la ruta de importación, para que `from stockroom.rules import ...` funcione.
- `--import-mode=importlib`: permite que dos carpetas tengan archivos de prueba con el mismo nombre.
- Las dos opciones `--strict` convierten en error las faltas de escritura en marcadores y configuración. `xfail_strict` trata de las pruebas marcadas como fallo esperado. `markers` enumera los marcadores que el proyecto acepta. El módulo M01 vuelve a ellos.

Esta carpeta de ejemplo tiene dos archivos, `test_receive.py` y `remove_checks.py`. El primero tiene dos comprobaciones:

```python
# practice/m00/test-layout/example/test_receive.py
from stockroom.rules import Product, receive


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def receive_keeps_the_original():
    cable = make_cable()
    receive(cable, 5)
    assert cable.quantity == 10
```

Pregúntale a pytest qué encuentra, sin ejecutar nada:

```bash
python -m pytest --collect-only -q practice/m00/test-layout/example
```

## Resultados esperados

```text
$ python -m pytest --collect-only -q practice/m00/test-layout/example
practice/m00/test-layout/example/test_receive.py::test_receive_adds_units

1 test collected in 0.01s
```

Una prueba de tres comprobaciones. `receive_keeps_the_original` no empieza con `test`, y el archivo `remove_checks.py` entero se ignoró por su nombre. Nada falló, y nada te avisó.

## Errores comunes

Ejecutar pytest en la carpeta que está encima de `stockroom`: no encuentra este `pyproject.toml`, y los imports fallan con "No module named stockroom.rules". Confiar en "passed" sin mirar el número de pruebas. Llamar `test_algo` a una función auxiliar: pytest la ejecutará como prueba.

## Seguridad

La recolección importa los archivos de prueba, así que todo código fuera de las funciones se ejecuta, incluso con `--collect-only`. No dejes ahí acciones que cambien archivos.

## Actividad guiada

La carpeta `practice/m00/test-layout/start` tiene un archivo con dos comprobaciones, y pytest no encuentra ninguna:

```python
# practice/m00/test-layout/start/stock_checks.py
from stockroom.rules import Product, receive, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def test_remove_takes_units():
    assert remove(make_cable(), 3).quantity == 7
```

Sin cambiar lo que hacen las comprobaciones, renombra lo necesario para que pytest encuentre las dos. Después confirma:

```bash
python -m pytest --collect-only -q practice/m00/test-layout/start
python practice/check.py m00/test-layout
```

Compara con la [respuesta](../answers/README.es.md#archivos-de-prueba-y-estructura-del-proyecto).

## Resumen

Los nombres deciden qué ejecuta pytest. Mantén código y pruebas separados, ejecuta en la carpeta del proyecto y comprueba el número de pruebas, no solo el color.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Ver fallar una prueba](../watching-a-test-fail/README.es.md) · [Siguiente: El ciclo diario de pruebas](../daily-test-loop/README.es.md)
