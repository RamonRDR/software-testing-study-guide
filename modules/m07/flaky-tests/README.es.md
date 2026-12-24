# Pruebas inestables

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Identificar la causa de un fallo intermitente en lugar de repetir hasta que pase

## Prerrequisitos

[Evaluar la suite con defectos plantados](../planted-defects/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Una prueba inestable pasa y falla con el mismo código. Ejecutarla otra vez hasta que pase quita el rojo y conserva la causa. La causa puede estar en la prueba, pero también puede ser un defecto real que solo aparece a veces.

Algo cambia entre las ejecuciones. Estos son los sospechosos habituales y la evidencia que apunta a cada uno:

| Causa | Evidencia |
|---|---|
| Reloj | Falla a ciertas horas o ciertos días, y el mensaje muestra fechas |
| Azar | Los valores del mensaje cambian en cada fallo |
| Orden de un conjunto | Los mismos elementos aparecen en otro orden |
| Estado compartido | Pasa sola y falla con las demás. Es el tema de la próxima lección |
| Tiempo límite corto | Falla cuando la computadora está ocupada, y el mensaje menciona un límite de tiempo |

Para confirmar un sospechoso, contrólalo. Si el fallo pasa a ocurrir siempre, o siempre con los mismos valores, encontraste la causa.

## Ejemplos

`pick_to_count` elige dos productos para que alguien los cuente hoy:

```python
# practice/m07/flaky-tests/example/test_pick.py
import random

SKUS = ["CAB-001", "HUB-001", "KEY-001", "MOU-001", "PEN-001"]


def pick_to_count(skus, rng=random):
    """Choose two different products to count today."""
    return [rng.choice(skus), rng.choice(skus)]


def test_the_two_products_are_different():
    first, second = pick_to_count(SKUS)
    assert first != second
```

Esta prueba falla más o menos una de cada cinco veces, y ejecutarla de nuevo casi siempre lo arregla. El mensaje muestra dos productos iguales, que cambian de un fallo a otro, así que el sospechoso es el azar. Una semilla (seed) es el número del que parte `random`: la misma semilla da siempre las mismas elecciones. Esta prueba usa ocho semillas fijas, en lugar de una elección desconocida:

```python
# from practice/m07/flaky-tests/example/test_pick_seeds.py
@pytest.mark.parametrize("seed", range(8))
def test_the_two_products_are_different(seed):
    first, second = pick_to_count(SKUS, random.Random(seed))
    assert first != second
```

```bash
python -m pytest -q --tb=short practice/m07/flaky-tests/example/test_pick_seeds.py
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m07/flaky-tests/example/test_pick_seeds.py
F.F.....                                                                 [100%]
=================================== FAILURES ===================================
____________________ test_the_two_products_are_different[0] ____________________
practice/m07/flaky-tests/example/test_pick_seeds.py:17: in test_the_two_products_are_different
    assert first != second
E   AssertionError: assert 'MOU-001' != 'MOU-001'
____________________ test_the_two_products_are_different[2] ____________________
practice/m07/flaky-tests/example/test_pick_seeds.py:17: in test_the_two_products_are_different
    assert first != second
E   AssertionError: assert 'CAB-001' != 'CAB-001'
=========================== short test summary info ============================
FAILED practice/m07/flaky-tests/example/test_pick_seeds.py::test_the_two_products_are_different[0]
FAILED practice/m07/flaky-tests/example/test_pick_seeds.py::test_the_two_products_are_different[2]
2 failed, 6 passed in 0.02s
```

Ahora el fallo se repite. Las semillas 0 y 2 fallan en todas las ejecuciones, en cualquier computadora, y el mensaje explica por qué: cada `rng.choice` elige entre todos los productos, así que la segunda elección puede repetir la primera. La prueba tenía razón. El defecto está en el código, y mandaría a una persona a contar dos veces el mismo producto.

`sample` elige sin repetir:

```python
# from practice/m07/flaky-tests/example/test_pick_fixed.py
def pick_to_count(skus, rng=random):
    """Choose two different products to count today."""
    return rng.sample(skus, 2)
```

```text
$ python -m pytest -q practice/m07/flaky-tests/example/test_pick_fixed.py
........                                                                 [100%]
8 passed in 0.02s
```

Las semillas que fallaban siguen en la prueba, así que este verde significa algo.

## Errores comunes

Añadir un bucle o un plugin que lo intenta de nuevo: el defecto se queda, y ahora nadie lo ve. Elegir una semilla que pasa y quedarse solo con ella: la prueba se vuelve estable porque esconde el fallo. Culpar a la prueba antes de leer el mensaje. Alargar un tiempo límite sin averiguar qué era lento. Concluir que está corregida porque pasó tres veces: una prueba que falla una de cada cinco veces pasa tres veces seguidas en cerca de la mitad de los intentos.

## Seguridad

Mientras buscas la causa, quizá debas separar la prueba para no frenar el trabajo de los demás. Anota quién se ocupará de ella y hasta cuándo. Una prueba inestable apartada sin fecha es una prueba borrada.

## Actividad guiada

Esta prueba es inestable:

```python
# practice/m07/flaky-tests/start/test_sku_list.py
def sku_list(skus):
    """Return each SKU once, for the text of a message."""
    return ", ".join(set(skus))


def test_a_repeated_sku_appears_once():
    skus = ["MOU-001", "CAB-001", "MOU-001"]
    assert sku_list(skus) == "CAB-001, MOU-001"
```

Ejecútala hasta que la hayas visto pasar y fallar, lo que rara vez exige más de diez ejecuciones:

```bash
python -m pytest -q --tb=short practice/m07/flaky-tests/start
```

1. ¿Qué causa de la tabla encaja con el mensaje? ¿Cuál es la evidencia?
2. Haz que falle siempre, con un cambio temporal que controle al sospechoso.
3. Corrige la causa. ¿Está en la prueba o en la función?

Después di la causa de otros dos informes y qué harías para confirmarla:

- A. Una prueba compara dos fechas. Falló una vez, en una ejecución que empezó a las 23:59, y el mensaje muestra dos días seguidos.
- B. Una prueba inicia un proceso con un límite de 0.2 segundos. Falla con `TimeoutExpired`, solo mientras la computadora ejecuta otra tarea pesada.

Compara con la [respuesta](../answers/README.es.md#pruebas-inestables).

## Resumen

Lee qué cambia en el mensaje, elige un sospechoso y contrólalo hasta que el fallo se repita. Después corrige la causa, en la prueba o en el código, y nunca el color.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Evaluar la suite con defectos plantados](../planted-defects/README.es.md) · [Siguiente: Pruebas que dependen del orden](../order-dependence/README.es.md)
