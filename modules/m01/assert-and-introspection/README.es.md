# assert y su informe de fallo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir aserciones simples y leer los valores que pytest muestra cuando fallan

## Prerrequisitos

[El ciclo diario de pruebas](../../../modules/m00/daily-test-loop/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Una aserción es una afirmación que debe ser verdadera. En pytest la escribes con el `assert` común, seguido de cualquier expresión de Python.

pytest prepara las líneas con `assert` de tus archivos de prueba para que, cuando una falla, el informe muestre los valores que están dentro de la expresión. Eso se llama introspección. Solo puede mostrar lo que está en esa línea. Si comparas antes y guardas `True` o `False` en una variable, los valores ya se perdieron cuando se ejecuta el `assert`.

Por eso, escribe la comparación en el propio `assert`: el resultado a la izquierda, el valor esperado a la derecha.

Cuidado con un `assert` que no compara nada. `assert product` solo pregunta si el objeto cuenta como verdadero, y cualquier `Product` cuenta, sea cual sea su cantidad.

## Ejemplos

Tres pruebas para la misma regla. El número correcto es 7, y las tres esperan 8 a propósito:

```python
# practice/m01/assert-and-introspection/example/test_three_reports.py
from stockroom.rules import Product, remove

# The three expectations are wrong on purpose: the lesson compares the reports.


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_result_kept_in_a_variable():
    is_right = remove(make_cable(), 3).quantity == 8
    assert is_right


def test_comparison_in_the_assert():
    left = remove(make_cable(), 3)
    assert left.quantity == 8


def test_whole_product():
    left = remove(make_cable(), 3)
    assert left == Product("CAB-001", "USB cable", quantity=8, reorder_point=4)
```

```bash
python -m pytest -q practice/m01/assert-and-introspection/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m01/assert-and-introspection/example
FFF                                                                      [100%]
=================================== FAILURES ===================================
________________________ test_result_kept_in_a_variable ________________________

    def test_result_kept_in_a_variable():
        is_right = remove(make_cable(), 3).quantity == 8
>       assert is_right
E       assert False

practice/m01/assert-and-introspection/example/test_three_reports.py:13: AssertionError
________________________ test_comparison_in_the_assert _________________________

    def test_comparison_in_the_assert():
        left = remove(make_cable(), 3)
>       assert left.quantity == 8
E       AssertionError: assert 7 == 8
E        +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity

practice/m01/assert-and-introspection/example/test_three_reports.py:18: AssertionError
______________________________ test_whole_product ______________________________

    def test_whole_product():
        left = remove(make_cable(), 3)
>       assert left == Product("CAB-001", "USB cable", quantity=8, reorder_point=4)
E       AssertionError: assert Product(sku='...order_point=4) == Product(sku='...order_point=4)
E         
E         Omitting 3 identical items, use -vv to show
E         Differing attributes:
E         ['quantity']
E         
E         Drill down into differing attribute quantity:
E           quantity: 7 != 8

practice/m01/assert-and-introspection/example/test_three_reports.py:23: AssertionError
=========================== short test summary info ============================
FAILED practice/m01/assert-and-introspection/example/test_three_reports.py::test_result_kept_in_a_variable
FAILED practice/m01/assert-and-introspection/example/test_three_reports.py::test_comparison_in_the_assert
FAILED practice/m01/assert-and-introspection/example/test_three_reports.py::test_whole_product
3 failed in 0.03s
```

Compara las líneas que empiezan con `E`:

- La primera prueba solo dice `assert False`. Algo está mal, pero no sabes cuál era la cantidad.
- La segunda muestra los dos lados, `7 == 8`, y el producto del que salió el 7.
- La tercera compara el producto entero. pytest omite los 3 campos iguales y dice cuál es distinto: `quantity: 7 != 8`.

Compara un campo cuando la regla trata de ese campo. Compara el objeto entero cuando la regla trata de todo él.

## Errores comunes

Guardar la comparación en una variable, o en una función auxiliar que devuelve `True` o `False`: el informe pierde los valores. Olvidar la comparación, como en `assert left`. Escribir `assert (left.quantity == 7, "message")` con paréntesis: eso es un par de valores, que siempre cuenta como verdadero, y pytest avisa "assertion is always true". Un mensaje va sin paréntesis, `assert left.quantity == 7, "message"`, y rara vez hace falta, porque pytest ya muestra los valores.

## Seguridad

El informe imprime los valores que compara, y en un proyecto compartido otras personas pueden leerlo. Usa datos ficticios en las pruebas, nunca contraseñas ni datos de personas reales.

## Actividad guiada

Esta prueba tiene un `assert` y hasta un mensaje, y pasa:

```python
# practice/m01/assert-and-introspection/start/test_remove.py
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    left = remove(cable, 3)
    assert left, "removing 3 units must leave 7"
```

Ejecuta el verificador:

```bash
python practice/check.py m01/assert-and-introspection
```

```text
$ python practice/check.py m01/assert-and-introspection
Tests that pass on the correct code: 1
MISSED  remove-adds-units: remove adds units instead of taking them
MISSED  remove-ignores-amount: remove always takes one unit
Planted defects caught: 0 of 2
```

El mensaje no comprueba nada. Di por qué esta prueba pasa con los dos defectos y cambia el `assert` en `practice/m01/assert-and-introspection/start/test_remove.py` hasta que se encuentren los dos. Después piensa: ¿qué más encontrarías al comparar el producto entero, y cuánto costaría? Compara con la [respuesta](../answers/README.es.md#assert-y-su-informe-de-fallo).

## Resumen

Pon la comparación en la línea del `assert`, y pytest muestra los dos lados cuando falla. Un `assert` sin comparación puede ser verdadero por el motivo equivocado.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Preparar, actuar, verificar](../arrange-act-assert/README.es.md)
