# Preparar, actuar, verificar

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar la preparación, la acción y la verificación de una prueba

## Prerrequisitos

[assert y su informe de fallo](../assert-and-introspection/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

La mayoría de las pruebas tiene tres partes, y una línea en blanco entre ellas hace visible cada una:

- **Preparar** (en inglés, "arrange"): crear los datos que la regla necesita.
- **Actuar** ("act"): hacer la única cosa que se está probando.
- **Verificar** ("assert"): comparar el resultado con el valor esperado.

La parte del medio es la que más ayuda. Si una prueba tiene dos acciones, el primer `assert` que falla la detiene, y no te enteras de nada sobre la segunda acción. Con una acción por prueba, cada regla da su propia respuesta.

Una prueba puede tener varias líneas de `assert`, siempre que todas comprueben el resultado de la misma acción. Y una regla corta sigue cabiendo en una línea, como en `assert remove(cable, 3).quantity == 7`: las tres partes están ahí, solo que más juntas.

## Ejemplos

`Stock` guarda varios productos y, a diferencia de las reglas, cambia en el propio objeto. La primera prueba de abajo tiene dos acciones. Las otras dos tienen una acción cada una. Todas las expectativas tienen una unidad de más a propósito:

```python
# practice/m01/arrange-act-assert/example/test_two_actions.py
from stockroom.rules import Product
from stockroom.stock import Stock

# Every expectation is one unit too high on purpose.


def make_stock():
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_and_remove():
    stock = make_stock()
    stock.receive("CAB-001", 5)
    cable = stock.get("CAB-001")
    assert cable.quantity == 16
    stock.remove("CAB-001", 3)
    cable = stock.get("CAB-001")
    assert cable.quantity == 13


def test_receive_adds_units():
    stock = make_stock()

    stock.receive("CAB-001", 5)

    cable = stock.get("CAB-001")
    assert cable.quantity == 16


def test_remove_takes_units():
    stock = make_stock()

    stock.remove("CAB-001", 3)

    cable = stock.get("CAB-001")
    assert cable.quantity == 8
```

```bash
python -m pytest -q --tb=short practice/m01/arrange-act-assert/example
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m01/arrange-act-assert/example
FFF                                                                      [100%]
=================================== FAILURES ===================================
___________________________ test_receive_and_remove ____________________________
practice/m01/arrange-act-assert/example/test_two_actions.py:16: in test_receive_and_remove
    assert cable.quantity == 16
E   AssertionError: assert 15 == 16
E    +  where 15 = Product(sku='CAB-001', name='USB cable', quantity=15, reorder_point=4).quantity
___________________________ test_receive_adds_units ____________________________
practice/m01/arrange-act-assert/example/test_two_actions.py:28: in test_receive_adds_units
    assert cable.quantity == 16
E   AssertionError: assert 15 == 16
E    +  where 15 = Product(sku='CAB-001', name='USB cable', quantity=15, reorder_point=4).quantity
___________________________ test_remove_takes_units ____________________________
practice/m01/arrange-act-assert/example/test_two_actions.py:37: in test_remove_takes_units
    assert cable.quantity == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
=========================== short test summary info ============================
FAILED practice/m01/arrange-act-assert/example/test_two_actions.py::test_receive_and_remove
FAILED practice/m01/arrange-act-assert/example/test_two_actions.py::test_receive_adds_units
FAILED practice/m01/arrange-act-assert/example/test_two_actions.py::test_remove_takes_units
3 failed in 0.03s
```

`test_receive_and_remove` se detuvo en el 16. Su última línea espera 13, que también está mal, pero nunca se ejecutó, y el informe no la menciona. Las dos pruebas separadas fallaron una por una, y cada nombre dice qué operación debes mirar.

## Errores comunes

Comprobar antes de la acción y no después: entonces la prueba solo confirma la preparación. Añadir "una comprobación más" a una prueba que ya existe, con una acción nueva. Calcular el valor esperado con el código que se prueba: escribe el número que sale de la regla. Poner comentarios como `# Arrange` en cada prueba: las líneas en blanco bastan.

## Seguridad

Crea el `Stock` dentro de cada prueba, o en una función auxiliar que devuelve uno nuevo. Un `Stock` compartido por todo el archivo llevaría los cambios de una prueba a la siguiente.

## Actividad guiada

`remove_all` quita unidades de varios productos a la vez. Esta prueba la llama y pasa, pero no encuentra ningún defecto:

```python
# practice/m01/arrange-act-assert/start/test_remove_all.py
from stockroom.rules import Product
from stockroom.stock import Stock


def test_remove_all_takes_from_each_product():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
    assert stock.get("CAB-001").quantity == 10
    assert stock.get("MOU-001").quantity == 3
    stock.remove_all({"CAB-001": 4, "MOU-001": 2})
```

Marca dónde empieza cada una de las tres partes. ¿Cuál está en el lugar equivocado? Corrige la prueba en `practice/m01/arrange-act-assert/start`, calcula tú las cantidades esperadas y ejecuta el verificador:

```bash
python practice/check.py m01/arrange-act-assert
```

Uno de los defectos solo cambia el primer producto. ¿Qué necesita tu prueba para encontrarlo? Compara con la [respuesta](../answers/README.es.md#preparar-actuar-verificar).

## Resumen

Prepara, haz una sola cosa, verifica su resultado. Con una acción por prueba, un fallo señala una regla y no esconde otra.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: assert y su informe de fallo](../assert-and-introspection/README.es.md) · [Siguiente: Nombres que explican el comportamiento](../test-names/README.es.md)
