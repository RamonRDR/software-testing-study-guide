# Probar excepciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comprobar el tipo y el mensaje relevante de una excepción esperada

## Prerrequisitos

[Elegir qué pruebas ejecutar](../selecting-tests/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Algunas reglas dicen que una operación debe rechazarse. En Stockroom, el rechazo es una excepción: retirar 11 unidades de 10 genera `InsufficientStock`. Para probarlo, pon la llamada dentro de `with pytest.raises(InsufficientStock):`. La prueba pasa si la llamada genera esa excepción y falla si no genera nada o genera otra.

Dos decisiones determinan cuánto comprueba la prueba:

- **El tipo.** Usa el tipo exacto de la regla. `pytest.raises` también acepta los tipos derivados de él, así que `Exception` acepta casi cualquier error en el código.
- **El mensaje.** Con `match`, el mensaje también debe coincidir. Esto importa cuando el tipo es común: en Stockroom, `ValueError` puede venir de la cantidad, del SKU o del nombre.

Deja dentro del bloque `with` solo la llamada que debe fallar. Si otra línea genera antes el mismo tipo, la prueba pasa y la llamada nunca se ejecuta.

## Ejemplos

La primera prueba es buena. La segunda espera un rechazo que la regla no pide:

```python
# practice/m01/testing-exceptions/example/test_remove_errors.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove


def test_remove_refuses_more_than_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(InsufficientStock, match="has 10 units, cannot remove 11"):
        remove(cable, 11)


def test_remove_refuses_the_last_unit():
    # Wrong on purpose: the rule allows taking all 10 units.
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(InsufficientStock):
        remove(cable, 10)
```

Esta otra prueba pasa, pero por el motivo equivocado:

```python
# practice/m01/testing-exceptions/example/test_wrong_reason.py
import pytest

from stockroom.rules import Product, remove


def test_remove_refuses_zero_units():
    with pytest.raises(ValueError):
        cable = Product("CAB-1", "USB cable", quantity=10, reorder_point=4)
        remove(cable, 0)
        assert cable.quantity == 999
```

```bash
python -m pytest -q practice/m01/testing-exceptions/example/test_remove_errors.py
python -m pytest -q practice/m01/testing-exceptions/example/test_wrong_reason.py
```

El texto de `match` es una expresión regular, un patrón para textos, y pytest lo busca en cualquier parte del mensaje. No es una comparación con el mensaje entero, como muestra esta sesión:

```pycon
>>> import re
>>> message = "CAB-001 has 10 units, cannot remove 11"
>>> re.search("cannot remove 1", message) is not None
True
>>> re.search("cannot remove 1$", message) is not None
False
```

El patrón que termina en 1 también acepta 11. El signo `$` significa "el final del texto".

## Resultados esperados

```text
$ python -m pytest -q practice/m01/testing-exceptions/example/test_remove_errors.py
.F                                                                       [100%]
=================================== FAILURES ===================================
______________________ test_remove_refuses_the_last_unit _______________________

    def test_remove_refuses_the_last_unit():
        # Wrong on purpose: the rule allows taking all 10 units.
        cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
>       with pytest.raises(InsufficientStock):
E       Failed: DID NOT RAISE InsufficientStock

practice/m01/testing-exceptions/example/test_remove_errors.py:16: Failed
=========================== short test summary info ============================
FAILED practice/m01/testing-exceptions/example/test_remove_errors.py::test_remove_refuses_the_last_unit
1 failed, 1 passed in 0.02s
```

"DID NOT RAISE" ("no generó") es el fallo de una excepción que no llegó. El otro archivo pasa:

```text
$ python -m pytest -q practice/m01/testing-exceptions/example/test_wrong_reason.py
.                                                                        [100%]
1 passed in 0.01s
```

Pero `CAB-1` no es un SKU válido, así que `Product` generó su propio `ValueError`. El bloque terminó ahí. `remove` nunca se llamó, y el `assert` que espera 999 tampoco se ejecutó. Con `match="amount must be at least 1"`, esta prueba habría fallado y mostrado el mensaje real.

## Errores comunes

Preparar datos dentro del bloque `with`. Escribir un `assert` dentro del bloque, después de la llamada que falla: nunca se ejecuta. Usar `pytest.raises(Exception)`. Copiar el mensaje entero en `match`: la prueba se rompe con cada cambio de redacción, así que comprueba solo la parte que le importa a la regla. Olvidar que signos como `.`, `(` y `+` tienen un significado especial en una expresión regular: `re.escape` convierte un texto en un patrón que significa exactamente ese texto.

## Seguridad

Un mensaje suele mostrar datos para ayudar a quien lee. Comprueba que ayuda, y nunca pongas contraseñas ni datos privados en una excepción, porque termina en logs e informes de pruebas.

## Actividad guiada

Estas dos pruebas pasan, y el verificador muestra lo que no encuentran:

```python
# practice/m01/testing-exceptions/start/test_errors.py
import pytest

from stockroom.rules import Product, receive, remove


def test_receive_refuses_zero_units():
    with pytest.raises(ValueError):
        cable = Product("CAB-1", "USB cable", quantity=10, reorder_point=4)
        receive(cable, 0)


def test_remove_refuses_more_than_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(Exception):
        remove(cable, 11)
```

```bash
python practice/check.py m01/testing-exceptions
```

```text
$ python practice/check.py m01/testing-exceptions
Tests that pass on the correct code: 2
MISSED  m01-receive-accepts-zero: receive accepts zero units
MISSED  m01-remove-loses-its-error: remove no longer raises InsufficientStock
MISSED  m01-error-shows-wrong-stock: the InsufficientStock message shows the wrong stock
Planted defects caught: 0 of 3
```

Para cada prueba, di qué la hace pasar cuando la regla está rota. Después corrige el archivo en `practice/m01/testing-exceptions/start`: el tipo correcto, la parte relevante del mensaje y una sola llamada dentro de cada bloque. Compara con la [respuesta](../answers/README.es.md#probar-excepciones).

## Resumen

Espera el tipo exacto, comprueba la parte del mensaje que importa y deja dentro del bloque solo la llamada que debe fallar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Elegir qué pruebas ejecutar](../selecting-tests/README.es.md) · [Siguiente: Comparar números y colecciones](../comparing-values/README.es.md)
