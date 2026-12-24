# Nombres que explican el comportamiento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Nombrar pruebas por la regla y el resultado esperado, no por la función llamada

## Prerrequisitos

[Preparar, actuar, verificar](../arrange-act-assert/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

El nombre de una prueba es lo primero que lees cuando falla, muchas veces antes que el código. Un nombre útil dice dos cosas: la situación y el resultado esperado.

`test_needs_restock` solo repite el nombre de la función. Cuando falla, todavía tienes que abrir el archivo para saber qué regla se rompió. `test_product_at_the_reorder_point_needs_restock` ("producto en el punto de reposición necesita reposición") ya es la regla. Aquí los nombres largos no son un problema, porque nadie tiene que llamar a esas funciones.

Una comprobación rápida: lee el nombre sin `test_`, como una frase. Si pudiera ser falsa, el nombre es bueno. "Necesita reposición 2" no puede ser verdadero ni falso.

El nombre también debe ser único en su archivo. Cuando Python encuentra dos funciones con el mismo nombre, la segunda reemplaza a la primera, y pytest nunca ve la que fue reemplazada.

## Ejemplos

Estos dos archivos tienen las mismas comprobaciones. Solo cambian los nombres:

```python
# practice/m01/test-names/example/test_vague.py
from stockroom.rules import Product, needs_restock


def test_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True


def test_needs_restock_2():
    cable = Product("CAB-001", "USB cable", quantity=5, reorder_point=4)
    assert needs_restock(cable) is False
```

```python
# practice/m01/test-names/example/test_clear.py
from stockroom.rules import Product, needs_restock


def test_product_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True


def test_product_above_the_reorder_point_does_not_need_restock():
    cable = Product("CAB-001", "USB cable", quantity=5, reorder_point=4)
    assert needs_restock(cable) is False
```

Pide a pytest la lista de pruebas:

```bash
python -m pytest -q --collect-only practice/m01/test-names/example
```

## Resultados esperados

```text
$ python -m pytest -q --collect-only practice/m01/test-names/example
practice/m01/test-names/example/test_clear.py::test_product_at_the_reorder_point_needs_restock
practice/m01/test-names/example/test_clear.py::test_product_above_the_reorder_point_does_not_need_restock
practice/m01/test-names/example/test_vague.py::test_needs_restock
practice/m01/test-names/example/test_vague.py::test_needs_restock_2

4 tests collected in 0.01s
```

Los nombres de `test_clear.py` se pueden leer como una lista de reglas, sin abrir el archivo. Los de `test_vague.py` dicen a qué función se llama, y el número 2 no dice qué cambia entre las dos pruebas.

## Errores comunes

Numerar pruebas: `test_remove_2` esconde el motivo por el que existe la segunda prueba. Copiar una prueba y olvidar cambiarle el nombre: la primera desaparece sin aviso. Nombrar una prueba por cómo funciona el código por dentro, como `test_uses_less_or_equal`: el nombre queda mal cuando el código cambia, aunque la regla siga igual. Cambiar lo que una prueba espera y dejar el nombre antiguo.

## Seguridad

Los nombres aparecen en informes que otras personas pueden leer. No pongas en ellos nombres de clientes ni otros datos privados.

## Actividad guiada

Este archivo tiene dos comprobaciones para `remove`, ambas correctas:

```python
# practice/m01/test-names/start/test_remove.py
from stockroom.rules import Product, remove


def test_remove():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0


def test_remove():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
```

Mira cuántas pruebas encuentra pytest y ejecuta el verificador:

```bash
python -m pytest -q --collect-only practice/m01/test-names/start
python practice/check.py m01/test-names
```

¿Qué defecto no se encontró, y por qué, si el archivo tiene una comprobación para él? Cambia solo los nombres en `practice/m01/test-names/start/test_remove.py`, para que cada uno diga la situación y el resultado esperado. Compara con la [respuesta](../answers/README.es.md#nombres-que-explican-el-comportamiento).

## Resumen

Dale a la prueba el nombre de la regla y del resultado esperado, no el de la función. Un nombre repetido hace desaparecer una prueba, así que mira el número de pruebas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Preparar, actuar, verificar](../arrange-act-assert/README.es.md) · [Siguiente: Elegir qué pruebas ejecutar](../selecting-tests/README.es.md)
