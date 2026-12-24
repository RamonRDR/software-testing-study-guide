# Preparación y limpieza con yield

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Liberar un recurso después de la prueba, aunque falle

## Prerrequisitos

[Tu primera fixture](../first-fixture/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Algunas preparaciones ocupan algo que hay que devolver: un archivo abierto, una conexión, un aparato. Devolverlo se llama limpieza.

Una limpieza escrita en la última línea de la prueba no se ejecuta cuando falla un `assert` anterior. El recurso sigue ocupado, y la siguiente prueba falla por un motivo que no tiene nada que ver con ella.

En la fixture, cambia `return` por `yield`. Las líneas antes de `yield` preparan, `yield` entrega el valor a la prueba, y las líneas posteriores limpian. pytest las ejecuta cuando termina la prueba, haya pasado o fallado.

## Ejemplos

El almacén de este ejemplo tiene un único lector de código de barras. Abrirlo dos veces sin cerrarlo es un error. La primera prueba tiene una expectativa equivocada a propósito:

```python
# practice/m03/setup-and-cleanup/example/test_close_in_test.py
class Scanner:
    """The only barcode scanner of the stockroom: one user at a time."""

    in_use = False

    def open(self):
        if Scanner.in_use:
            raise RuntimeError("the scanner is in use")
        Scanner.in_use = True

    def close(self):
        Scanner.in_use = False

    def read(self, label):
        return label.strip().upper()


def test_read_removes_spaces():
    scanner = Scanner()
    scanner.open()
    code = scanner.read(" CAB-001 ")
    # Wrong on purpose: the lesson uses this failure.
    assert len(code) == 8
    scanner.close()


def test_read_uses_capital_letters():
    scanner = Scanner()
    scanner.open()
    assert scanner.read("cab-001") == "CAB-001"
    scanner.close()
```

El segundo archivo tiene la misma clase y las mismas comprobaciones, pero una fixture abre y cierra el lector:

```python
# from practice/m03/setup-and-cleanup/example/test_close_in_fixture.py
@pytest.fixture
def scanner():
    device = Scanner()
    device.open()
    yield device
    device.close()


def test_read_removes_spaces(scanner):
    code = scanner.read(" CAB-001 ")
    # Wrong on purpose: the lesson uses this failure.
    assert len(code) == 8


def test_read_uses_capital_letters(scanner):
    assert scanner.read("cab-001") == "CAB-001"
```

```bash
python -m pytest -q --tb=short practice/m03/setup-and-cleanup/example/test_close_in_test.py
python -m pytest -q --tb=short practice/m03/setup-and-cleanup/example/test_close_in_fixture.py
```

## Resultados esperados

En el primer archivo, las dos pruebas fallan. Solo la primera tiene una expectativa equivocada; la segunda encontró el lector todavía abierto:

```text
$ python -m pytest -q --tb=short practice/m03/setup-and-cleanup/example/test_close_in_test.py
FF                                                                       [100%]
=================================== FAILURES ===================================
___________________________ test_read_removes_spaces ___________________________
practice/m03/setup-and-cleanup/example/test_close_in_test.py:24: in test_read_removes_spaces
    assert len(code) == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = len('CAB-001')
________________________ test_read_uses_capital_letters ________________________
practice/m03/setup-and-cleanup/example/test_close_in_test.py:30: in test_read_uses_capital_letters
    scanner.open()
practice/m03/setup-and-cleanup/example/test_close_in_test.py:9: in open
    raise RuntimeError("the scanner is in use")
E   RuntimeError: the scanner is in use
=========================== short test summary info ============================
FAILED practice/m03/setup-and-cleanup/example/test_close_in_test.py::test_read_removes_spaces
FAILED practice/m03/setup-and-cleanup/example/test_close_in_test.py::test_read_uses_capital_letters
2 failed in 0.02s
```

En el segundo archivo, la primera prueba falla de la misma manera, pero la fixture cierra el lector después del fallo, y la segunda prueba pasa:

```text
$ python -m pytest -q --tb=short practice/m03/setup-and-cleanup/example/test_close_in_fixture.py
F.                                                                       [100%]
=================================== FAILURES ===================================
___________________________ test_read_removes_spaces ___________________________
practice/m03/setup-and-cleanup/example/test_close_in_fixture.py:33: in test_read_removes_spaces
    assert len(code) == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = len('CAB-001')
=========================== short test summary info ============================
FAILED practice/m03/setup-and-cleanup/example/test_close_in_fixture.py::test_read_removes_spaces
1 failed, 1 passed in 0.02s
```

Ahora un problema produce un fallo, y no pierdes tiempo con el otro.

## Errores comunes

Dejar `return` en la fixture y escribir la limpieza después: esas líneas nunca se ejecutan. Hacer varias cosas antes de `yield`: si falla la propia preparación, el código posterior a `yield` no se ejecuta, así que ocupa un recurso por fixture. Usar `yield` cuando no hay nada que devolver: un `Stock` en memoria solo necesita `return`.

## Seguridad

Limpia solo lo que creó la fixture. Una limpieza que borra una carpeta con nombre fijo puede borrar un trabajo que ya estaba ahí antes de la prueba.

## Actividad guiada

La carpeta `practice/m03/setup-and-cleanup/start` tiene dos pruebas que leen un producto con el lector. Las dos son correctas, pero una termina en ERROR por culpa de esta fixture:

```python
# from practice/m03/setup-and-cleanup/start/test_scanner.py
@pytest.fixture
def scanner():
    device = Scanner()
    device.open()
    return device
```

Mira el problema:

```bash
python -m pytest -q --tb=short practice/m03/setup-and-cleanup/start
```

Cambia solo la fixture `scanner` para que cierre el aparato después de cada prueba, y ejecuta el verificador:

```bash
python practice/check.py m03/setup-and-cleanup
```

Después comprueba que la limpieza resiste un fallo: cambia `== 15` por `== 16`, ejecuta de nuevo las pruebas y cuenta los fallos. Al final, deshaz ese cambio. Compara con la [respuesta](../answers/README.es.md#preparación-y-limpieza-con-yield).

## Resumen

Lo que la fixture ocupa antes de `yield`, lo devuelve después, aunque la prueba falle. Así un fallo no se extiende a la siguiente prueba.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tu primera fixture](../first-fixture/README.es.md) · [Siguiente: Alcance de las fixtures](../fixture-scope/README.es.md)
