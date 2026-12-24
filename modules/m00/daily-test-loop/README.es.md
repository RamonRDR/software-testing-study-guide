# El ciclo diario de pruebas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar un ciclo corto de ejecutar, leer y corregir mientras cambias el código

## Prerrequisitos

[Archivos de prueba y estructura del proyecto](../test-layout/README.es.md), con el entorno activo, la terminal en la carpeta `stockroom` y ningún cambio tuyo en `stockroom/rules.py`.

## Conceptos

Las pruebas ayudan más cuando se ejecutan a menudo. El ciclo diario es corto:

1. Haz un cambio pequeño.
2. Ejecuta las pruebas más cercanas.
3. Lee el primer fallo y decide qué lado está mal.
4. Corrige y ejecuta de nuevo las pruebas que fallaron.
5. Cuando pasen, ejecuta la suite completa y solo entonces haz el commit.

El tamaño del paso importa más que la velocidad. Si cambiaron diez líneas y una prueba falló, la causa está en diez líneas. Si cambiaron doscientas, tendrás que buscar.

Tres opciones mantienen rápido el ciclo: `-x` se detiene en el primer fallo, `--lf` ejecuta solo las pruebas que fallaron la última vez, y `--tb=short` acorta cada fallo.

## Ejemplos

En este archivo una expectativa está mal a propósito, para que veas el ciclo:

```python
# practice/m00/daily-test-loop/example/test_loop.py
from stockroom.rules import Product, needs_restock, receive, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def test_remove_takes_units():
    # Wrong on purpose: the lesson uses this failure.
    assert remove(make_cable(), 3).quantity == 8


def test_full_stock_does_not_need_restock():
    assert needs_restock(make_cable()) is False
```

Ejecuta el archivo, después solo lo que falló, y termina con la suite completa:

```bash
python -m pytest -q --tb=short practice/m00/daily-test-loop/example
python -m pytest -q --tb=short --lf practice/m00/daily-test-loop/example
python -m pytest -q
```

## Resultados esperados

El primer comando ejecuta tres pruebas, y una falla:

```text
$ python -m pytest -q --tb=short practice/m00/daily-test-loop/example
.F.                                                                      [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m00/daily-test-loop/example/test_loop.py:15: in test_remove_takes_units
    assert remove(make_cable(), 3).quantity == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)
E    +      where Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4) = make_cable()
=========================== short test summary info ============================
FAILED practice/m00/daily-test-loop/example/test_loop.py::test_remove_takes_units
1 failed, 2 passed in 0.02s
```

El segundo repite el mismo fallo y termina con "1 failed": las dos pruebas que pasaron quedaron fuera. El tercero ejecuta la suite del proyecto, que no incluye esta carpeta, y todas sus pruebas pasan.

## Errores comunes

Terminar con `--lf`: la corrección puede haber roto otra prueba, así que la última ejecución es siempre la suite completa. Corregir varios fallos a la vez: empieza por el primero, porque los demás suelen tener la misma causa. Hacer un cambio grande y ejecutar las pruebas solo al final del día.

## Seguridad

`--lf` guarda sus notas en la carpeta `.pytest_cache`, que Git ignora y que puedes borrar. Haz un commit antes de un experimento: así, volver atrás es un solo comando.

## Actividad guiada

Recorre el ciclo con un cambio real. En `stockroom/rules.py`, dentro de `remove`, cambia `if amount > product.quantity:` por `if amount >= product.quantity:`. Antes de ejecutar, anota qué prueba crees que fallará. Después ejecuta:

```bash
python -m pytest -q -x --tb=short tests/test_rules.py
```

Lee el fallo y di en una frase qué regla se rompió. Después deshaz el cambio, guarda el archivo y ejecuta:

```bash
python -m pytest -q --lf
python -m pytest -q
git diff stockroom/rules.py
```

Al final, `git diff stockroom/rules.py` no debe mostrar nada. Compara con la [respuesta](../answers/README.es.md#el-ciclo-diario-de-pruebas).

## Resumen

Cambio pequeño, pruebas cercanas, primer fallo, corrección, suite completa, commit. El próximo módulo profundiza en cómo escribir y leer cada prueba.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Archivos de prueba y estructura del proyecto](../test-layout/README.es.md)
