# Ver fallar una prueba

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Hacer fallar una prueba a propósito para confirmar que detecta un defecto

## Prerrequisitos

[Tu primera prueba](../first-test/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Una prueba que nunca falló no ha mostrado que puede fallar. Quizá no comprueba nada: falta un `assert`, pytest nunca ejecutó la función, o la entrada esconde el defecto. Antes de confiar en una prueba nueva, mírala fallar una vez.

Hay dos maneras:

- **Cambiar la expectativa.** Es rápido, y muestra que el `assert` se ejecuta y que sabes leer el mensaje.
- **Romper el código.** Es más fuerte, porque muestra que la prueba encuentra un defecto real en la regla.

Después de cualquiera de las dos, deshaz el cambio y comprueba que la prueba vuelve a pasar.

## Ejemplos

Este archivo tiene una expectativa equivocada a propósito. Retirar 3 de 10 deja 7, no 8:

```python
# practice/m00/watching-a-test-fail/example/test_wrong_expectation.py
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 8
```

El segundo comando, en cambio, rompe el código. Planta un defecto en una copia, donde `remove` siempre quita una unidad, y ejecuta contra ella las pruebas de las reglas del propio proyecto:

```bash
python -m pytest -q practice/m00/watching-a-test-fail/example
python practice/check.py tests/test_rules.py --show remove-ignores-amount
```

## Resultados esperados

```text
$ python -m pytest -q practice/m00/watching-a-test-fail/example
F                                                                        [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________

    def test_remove_takes_units():
        cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
>       assert remove(cable, 3).quantity == 8
E       AssertionError: assert 7 == 8
E        +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
E        +    where Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)

practice/m00/watching-a-test-fail/example/test_wrong_expectation.py:7: AssertionError
=========================== short test summary info ============================
FAILED practice/m00/watching-a-test-fail/example/test_wrong_expectation.py::test_remove_takes_units
1 failed in 0.02s
```

Lee el fallo en este orden: la última línea dice cuántas fallaron; la línea con `>` es el `assert` que detuvo la prueba; las líneas con `E` muestran los valores, 7 obtenido y 8 esperado. Aquí la que está mal es la prueba, no el código.

```text
$ python practice/check.py tests/test_rules.py --show remove-ignores-amount
.FF.........................                                             [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
suite/test_rules.py:18: in test_remove_takes_units
    assert remove(make_product(quantity=10), 3).quantity == 7
E   AssertionError: assert 9 == 7
E    +  where 9 = Product(sku='CAB-001', name='USB cable', quantity=9, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=9, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)
E    +      where Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4) = make_product(quantity=10)
_______________________ test_remove_can_empty_the_stock ________________________
suite/test_rules.py:22: in test_remove_can_empty_the_stock
    assert remove(make_product(quantity=10), 10).quantity == 0
E   AssertionError: assert 9 == 0
E    +  where 9 = Product(sku='CAB-001', name='USB cable', quantity=9, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=9, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 10)
E    +      where Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4) = make_product(quantity=10)
=========================== short test summary info ============================
FAILED suite/test_rules.py::test_remove_takes_units - AssertionError: assert ...
FAILED suite/test_rules.py::test_remove_can_empty_the_stock - AssertionError:...
2 failed, 26 passed in 0.04s
```

Dos pruebas notaron el defecto. En la primera, el valor esperado, 7, es correcto, y el código devolvió 9. El mensaje es parecido en los dos casos. pytest muestra que los dos lados son distintos; decidir cuál está mal es tu trabajo, y quien decide es la regla.

## Errores comunes

Cambiar el valor esperado hasta que la prueba pase, sin preguntar qué lado está mal. Romper el código y olvidar deshacerlo. Ver un error de import y creer que la prueba falló por el motivo correcto: el fallo debe venir del `assert` que comprueba la regla.

## Seguridad

Si rompes el código a mano, comprueba que `stockroom/rules.py` no tiene otros cambios y deshazlo con `git restore stockroom/rules.py`. Ese comando descarta todos los cambios de ese archivo. El verificador evita el riesgo, porque solo rompe una copia.

## Actividad guiada

Esta prueba pasa, pero no encuentra ninguno de los defectos plantados:

```python
# practice/m00/watching-a-test-fail/start/test_restock.py
from stockroom.rules import Product, needs_restock


def test_low_stock_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=1, reorder_point=4)
    assert needs_restock(cable) is True
```

Ejecuta el verificador y mira el resultado:

```bash
python practice/check.py m00/watching-a-test-fail
```

```text
$ python practice/check.py m00/watching-a-test-fail
Tests that pass on the correct code: 1
MISSED  restock-ignores-reorder-point: a product at its reorder point does not need restock
MISSED  restock-always: every product needs restock
Planted defects caught: 0 of 2
```

Cambia el archivo en `practice/m00/watching-a-test-fail/start` hasta que se encuentren los dos defectos. Puedes escribir más de una prueba. Compara con la [respuesta](../answers/README.es.md#ver-fallar-una-prueba).

## Resumen

Mira fallar cada prueba nueva al menos una vez, por el motivo correcto. Una prueba que sigue en verde cuando la regla se rompe no está comprobando esa regla.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tu primera prueba](../first-test/README.es.md) · [Siguiente: Archivos de prueba y estructura del proyecto](../test-layout/README.es.md)
