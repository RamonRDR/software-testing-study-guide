# Leer informes y códigos de salida

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Interpretar el resumen, las letras de resultado y el código de salida de una ejecución

## Prerrequisitos

[Marcadores, skip y xfail](../markers-skip-xfail/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Una ejecución da su resultado en tres formas: una letra para cada prueba, un resumen para las personas y un número para otros programas.

Las letras son:

- `.` pasó, y `F` falló;
- `E` es un error fuera de la prueba en sí, en su preparación o su limpieza, tema del módulo M03;
- `s` se omitió, y `x` falló como se esperaba;
- `X` pasó cuando se esperaba un fallo. En Stockroom esto aparece como `F`, por `xfail_strict`.

La opción `-ra` añade al resumen una línea para cada prueba con un resultado distinto de "pasó", con el motivo.

El número es el código de salida, que todo programa deja cuando termina. Un sistema automático, como el que ejecuta las pruebas de un proyecto después de cada cambio, no lee el informe. Solo mira ese número, en el que 0 significa éxito:

- 0: las pruebas que se ejecutaron pasaron;
- 1: al menos una prueba falló o tuvo un error;
- 2: la ejecución se interrumpió, por ejemplo por un archivo de prueba roto o por Ctrl+C;
- 4: el comando estaba mal, como una opción o una ruta que no existe;
- 5: no se ejecutó ninguna prueba, porque no se encontró o no se eligió ninguna.

Existen otros, pero son raros.

## Ejemplos

Este archivo tiene un resultado distinto en casi todas las pruebas:

```python
# practice/m01/reading-reports/example/test_outcomes.py
import pytest

from stockroom.rules import Product, needs_restock, receive, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def test_remove_takes_units():
    # Wrong on purpose: the lesson uses this failure.
    assert remove(make_cable(), 3).quantity == 8


@pytest.mark.skip(reason="the supplier list does not exist yet")
def test_supplier_of_a_product():
    assert make_cable().supplier == "Example Cables"


@pytest.mark.xfail(raises=AssertionError, reason="spaces around a name are not removed yet")
def test_name_loses_the_spaces_around_it():
    cable = Product("CAB-001", " USB cable ", quantity=10, reorder_point=4)
    assert cable.name == "USB cable"


@pytest.mark.xfail(reason="a full stock asked for restock")
def test_full_stock_does_not_need_restock():
    assert needs_restock(make_cable()) is False
```

La terminal no muestra el código de salida por sí sola. Pídelo justo después del comando. En Bash:

```bash
python -m pytest -q -ra --tb=short practice/m01/reading-reports/example/test_outcomes.py
echo $?
```

En PowerShell:

```powershell
python -m pytest -q -ra --tb=short practice/m01/reading-reports/example/test_outcomes.py
$LASTEXITCODE
```

## Resultados esperados

```text
$ python -m pytest -q -ra --tb=short practice/m01/reading-reports/example/test_outcomes.py
.FsxF                                                                    [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m01/reading-reports/example/test_outcomes.py:17: in test_remove_takes_units
    assert remove(make_cable(), 3).quantity == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)
E    +      where Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4) = make_cable()
____________________ test_full_stock_does_not_need_restock _____________________
[XPASS(strict)] a full stock asked for restock
=========================== short test summary info ============================
SKIPPED [1] practice/m01/reading-reports/example/test_outcomes.py:20: the supplier list does not exist yet
XFAIL practice/m01/reading-reports/example/test_outcomes.py::test_name_loses_the_spaces_around_it - spaces around a name are not removed yet
FAILED practice/m01/reading-reports/example/test_outcomes.py::test_remove_takes_units
FAILED practice/m01/reading-reports/example/test_outcomes.py::test_full_stock_does_not_need_restock
2 failed, 1 passed, 1 skipped, 1 xfailed in 0.03s
```

El código de salida es 1. Lee desde el final: la última línea tiene los recuentos. Después el resumen dice por qué están ahí la prueba omitida y el fallo esperado, y cuáles son las dos pruebas que fallaron. La segunda es un XPASS: `reason` describe un problema que ya no existe.

La misma carpeta tiene `test_broken.py`, que usa `Prodct` en lugar de `Product` fuera de cualquier función. Si ejecutas la carpeta completa, el código de salida es 2:

```text
$ python -m pytest -q --tb=short practice/m01/reading-reports/example
==================================== ERRORS ====================================
_____ ERROR collecting practice/m01/reading-reports/example/test_broken.py _____
practice/m01/reading-reports/example/test_broken.py:4: in <module>
    CABLE = Prodct("CAB-001", "USB cable", quantity=10, reorder_point=4)
            ^^^^^^
E   NameError: name 'Prodct' is not defined
=========================== short test summary info ============================
ERROR practice/m01/reading-reports/example/test_broken.py - NameError: name '...
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.07s
```

Un archivo roto lo detuvo todo. No hay letras, porque ninguna de las otras pruebas se ejecutó.

## Errores comunes

Ejecutar otro comando antes de pedir el código de salida: ves el código de ese otro comando. Usar `$?` en PowerShell, que solo responde `True` o `False`. Leer un 0 como "todo se comprobó": las pruebas omitidas también dan 0. Tratar el 5 como éxito: un error en un nombre puede haber dejado fuera todas las pruebas.

## Seguridad

No cambies un script para ignorar un código distinto de 0 solo para que quede en verde. El número es lo único que ve el paso siguiente.

## Actividad guiada

Antes de ejecutar cada comando, anota qué código de salida esperas. Después ejecútalo y pide el código:

```bash
python -m pytest -q tests/test_rules.py
python -m pytest -q -ra practice/m01/reading-reports/example/test_all_skipped.py
python -m pytest -q -k supplyer practice/m01/reading-reports/example/test_outcomes.py
python -m pytest -q practice/m01/reading-reports/example/test_outcome.py
```

¿Cuál da 0 sin comprobar ninguna regla? ¿Qué mirarías en el informe para notarlo? Compara con la [respuesta](../answers/README.es.md#leer-informes-y-códigos-de-salida).

## Resumen

Letras para cada prueba, `-ra` para los motivos y un código de salida para los programas. Un 0 dice que nada falló, así que mira también cuántas pruebas se ejecutaron de verdad.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Marcadores, skip y xfail](../markers-skip-xfail/README.es.md)
