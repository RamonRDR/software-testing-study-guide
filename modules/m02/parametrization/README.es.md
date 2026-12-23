# Pruebas parametrizadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ejecutar una prueba con varios casos e IDs legibles

## Prerrequisitos

[Valores límite](../boundary-values/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Las últimas lecciones te dieron listas de casos. Cuando los casos solo difieren en sus valores, copiar la prueba para cada uno es lento y es fácil equivocarse. Un bucle dentro de una prueba es más corto, pero se detiene en el primer fallo y no dice nada de los demás casos.

Una prueba parametrizada es una función que pytest ejecuta una vez para cada caso. Cada ejecución es una prueba separada: pasa o falla sola y tiene su propio ID, un nombre entre corchetes después del nombre de la función.

El marcador `@pytest.mark.parametrize` recibe los nombres de los parámetros y la lista de casos. `pytest.param` guarda los valores de un caso y, en `id`, su nombre.

## Ejemplos

Los mismos tres casos, primero en un bucle:

```python
# practice/m02/parametrization/example/test_loop.py
from stockroom.rules import Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_remove_leaves_the_rest():
    # Two expectations are wrong on purpose: 3 leaves 7, and 10 leaves 0.
    for amount, left in [(1, 9), (3, 8), (10, 1)]:
        assert remove(CABLE, amount).quantity == left
```

Y ahora parametrizados:

```python
# practice/m02/parametrization/example/test_cases.py
import pytest

from stockroom.rules import Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


# The same two expectations are wrong on purpose.
@pytest.mark.parametrize(("amount", "left"), [
    pytest.param(1, 9, id="one unit"),
    pytest.param(3, 8, id="part of the stock"),
    pytest.param(10, 1, id="whole stock"),
])
def test_remove_leaves_the_rest(amount, left):
    assert remove(CABLE, amount).quantity == left
```

Los dos nombres en el marcador, `amount` y `left`, son también los parámetros de la función. Ejecuta cada archivo. La opción `--tb=no` esconde los detalles de los fallos, para comparar solo los resúmenes.

## Resultados esperados

```text
$ python -m pytest -q --tb=no practice/m02/parametrization/example/test_loop.py
F                                                                        [100%]
=========================== short test summary info ============================
FAILED practice/m02/parametrization/example/test_loop.py::test_remove_leaves_the_rest
1 failed in 0.01s
```

```text
$ python -m pytest -q --tb=no practice/m02/parametrization/example/test_cases.py
.FF                                                                      [100%]
=========================== short test summary info ============================
FAILED practice/m02/parametrization/example/test_cases.py::test_remove_leaves_the_rest[part of the stock]
FAILED practice/m02/parametrization/example/test_cases.py::test_remove_leaves_the_rest[whole stock]
2 failed, 1 passed in 0.01s
```

El código es correcto en los dos, y dos expectativas están equivocadas. El bucle informa de un fallo: se detuvo en el 3 y nunca probó el 10. La prueba parametrizada muestra los dos, dice qué casos son y que el primero pasó.

Sin `id`, pytest forma el ID con los valores simples, y `[part of the stock]` sería `[3-8]`. Un buen ID dice por qué existe el caso, como el nombre de una prueba.

## Errores comunes

Poner reglas distintas en una prueba parametrizada, con un `if` que elige la comprobación: escribe dos pruebas. ID como `case1`: cuando falla, tienes que volver a la lista. Añadir casos porque ahora es barato: cada uno sigue necesitando un motivo, como un grupo o un límite. Pasar una lista de casos vacía: pytest omite la prueba en lugar de fallar.

## Seguridad

Los ID aparecen en los informes, y los informes se comparten. No pongas en ellos nombres reales ni otros datos personales.

## Actividad guiada

Alguien escribió tres pruebas para `days_left` copiando y pegando:

```python
# practice/m02/parametrization/start/test_days_left.py
from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_whole_days():
    assert days_left(CABLE, 5) == 2


def test_fraction_of_a_day():
    assert days_left(CABLE, 4) == 2.5


def test_fraction_of_a_day():
    assert days_left(CABLE, 0.5) == 20
```

Cuenta las funciones y después mira el resultado:

```text
$ python -m pytest -q practice/m02/parametrization/start
..                                                                       [100%]
2 passed in 0.01s
```

¿Qué prueba falta, y por qué nadie lo notó? En `practice/m02/parametrization/start/test_days_left.py`, convierte las tres en una prueba parametrizada, con un ID que explique cada caso. Confirma que pytest encuentra los tres casos y después ejecuta el verificador:

```bash
python -m pytest --collect-only -q practice/m02/parametrization/start
python practice/check.py m02/parametrization
```

Compara con la [respuesta](../answers/README.es.md#pruebas-parametrizadas).

## Resumen

Una función, una lista de casos, un ID para cada uno. Parametriza los casos que comparten la misma comprobación, y deja que el ID diga por qué está ahí el caso.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Valores límite](../boundary-values/README.es.md) · [Siguiente: Tablas de decisión](../decision-tables/README.es.md)
