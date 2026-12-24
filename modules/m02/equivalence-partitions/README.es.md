# Particiones de equivalencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Agrupar entradas que deben comportarse igual y elegir un caso de cada grupo

## Prerrequisitos

[De la regla a los casos de prueba](../from-rule-to-cases/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

No se pueden probar todas las cantidades. Tampoco hace falta: muchas entradas siguen el mismo camino y reciben el mismo tipo de respuesta. Un conjunto de entradas que deben comportarse igual se llama partición de equivalencia, o simplemente grupo.

Si una entrada del grupo funciona, las demás probablemente también. Por eso, elige un caso de cada grupo, en lugar de varios del mismo. Diez pruebas en un grupo cuestan diez veces más y encuentran casi los mismos defectos.

Busca los grupos en la regla, en tres lugares:

- las entradas válidas;
- las entradas inválidas, un grupo para cada motivo de rechazo;
- los resultados: dos entradas válidas que dan tipos distintos de respuesta son de grupos distintos.

## Ejemplos

Con 10 unidades en existencias, las cantidades que alguien puede pasar a `remove` forman cuatro grupos:

| Grupo | Algunas entradas | Resultado esperado | Caso elegido |
|---|---|---|---|
| De 1 hasta las existencias | 1, 2, 4, 9, 10 | Las unidades se retiran | 4 |
| Más que las existencias | 11, 25, 5000 | `InsufficientStock` | 25 |
| Menos de 1 | 0, -3, -100 | `ValueError` | -3 |
| No es un número entero | 2.5, `"4"`, `None` | `TypeError` | 2.5 |

Una prueba para cada grupo:

```python
# practice/m02/equivalence-partitions/example/test_remove_groups.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_an_amount_in_stock_is_taken():
    assert remove(CABLE, 4).quantity == 6


def test_an_amount_above_the_stock_is_refused():
    with pytest.raises(InsufficientStock, match="CAB-001 has 10 units, cannot remove 25"):
        remove(CABLE, 25)


def test_an_amount_below_one_is_refused():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        remove(CABLE, -3)


def test_an_amount_that_is_not_a_whole_number_is_refused():
    with pytest.raises(TypeError, match="amount must be a whole number"):
        remove(CABLE, 2.5)
```

## Resultados esperados

```text
$ python -m pytest -q practice/m02/equivalence-partitions/example
....                                                                     [100%]
4 passed in 0.02s
```

Ahora imagina una suite que retira 1, 2, 4 y 9 unidades. También tiene cuatro pruebas que pasan, pero todas en el primer grupo. Si alguien borrara la comparación con las existencias, esa suite seguiría pasando. Aquí, la segunda prueba fallaría.

## Errores comunes

Elegir las primeras entradas que se te ocurren: casi siempre son válidas y del mismo grupo. Poner todas las entradas inválidas en un solo grupo: cada motivo de rechazo es una comprobación separada en el código. Tratar los grupos como una certeza: son tu lectura de la regla. Si dos entradas de un grupo dan tipos distintos de respuesta, divídelo.

## Seguridad

Un caso para cada grupo es una elección que acepta cierto riesgo. Donde un error cuesta mucho, prueba más de una entrada del grupo.

## Actividad guiada

`days_left` dice cuántos días duran las existencias:

```python
# from stockroom/forecast.py
def days_left(product, daily_use):
    """Return how many days the stock lasts when daily_use units leave each day."""
    if isinstance(daily_use, bool) or not isinstance(daily_use, (int, float)):
        raise TypeError("daily_use must be a number")
    if not daily_use > 0:
        raise ValueError("daily_use must be greater than 0")
    return product.quantity / daily_use
```

La carpeta start tiene tres pruebas para esa función, con 10 unidades en existencias:

```python
# practice/m02/equivalence-partitions/start/test_days_left.py
from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_one_unit_a_day():
    assert days_left(CABLE, 1) == 10


def test_two_units_a_day():
    assert days_left(CABLE, 2) == 5


def test_five_units_a_day():
    assert days_left(CABLE, 5) == 2
```

Anota los grupos de `daily_use` y mira también los resultados. ¿En qué grupo están las tres pruebas? En `practice/m02/equivalence-partitions/start/test_days_left.py`, conserva una de ellas y añade una prueba para cada grupo que falta. Después ejecuta:

```bash
python practice/check.py m02/equivalence-partitions
```

Compara con la [respuesta](../answers/README.es.md#particiones-de-equivalencia).

## Resumen

Las entradas que deben comportarse igual forman un grupo, y un caso lo representa. Busca grupos en las entradas válidas, en cada motivo de rechazo y en los tipos de resultado.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: De la regla a los casos de prueba](../from-rule-to-cases/README.es.md) · [Siguiente: Valores límite](../boundary-values/README.es.md)
