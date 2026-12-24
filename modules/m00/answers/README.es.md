# Respuestas de M00

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respuestas de las actividades guiadas de M00. Intenta primero cada actividad. Cuando la pregunta es abierta, el texto dice qué necesita una buena respuesta.

## Por qué probar software

1. **Sí.** El límite es una decisión, y un pedido exactamente en el límite es el caso en que la gente se equivoca. La prueba encuentra un `>` escrito como `>=`, o al revés.
2. **No.** Se ejecuta una vez, y compruebas el resultado mirando doce fotos. Una copia de los archivos protege más que una prueba.
3. **Sí.** Un defecto que ya ocurrió puede volver. La prueba repite el caso que dio el total equivocado.
4. **No.** Python ya prueba `len`. Prueba tus propias reglas.

Una buena respuesta dice cuál es el defecto. "Sí, porque es importante" no basta. Cambiar la respuesta del caso 2 es aceptable si el script se va a reutilizar.

## Entorno virtual y dependencias fijadas

pip lo rechaza, y no se instala nada. El mensaje empieza así y después sugiere una línea con un hash:

```text
ERROR: Hashes are required in --require-hashes mode, but they are missing from some requirements.
```

Ese hash es el del archivo que se acaba de descargar. Si lo copias sin comprobarlo, apruebas lo que sea que haya llegado, y eso es lo que el hash debería impedir. Compáralo con una fuente en la que confíes, como la página del proyecto en PyPI o el lock de este repositorio, donde el mismo hash aparece para pytest 9.2.0.

## El proyecto Stockroom

1. Sí. `remove` solo se niega cuando `amount > product.quantity`, y 10 no es mayor que 10.
2. No. `SKU_PATTERN` pide letras mayúsculas, así que `Product` genera `ValueError`.
3. Sí. `needs_restock` usa `<=`, así que estar en el punto de reposición cuenta.
4. `ValueError`. `receive` exige al menos 1.
5. `TypeError`. En Python, `True` vale como el número 1, y `_require_whole_number` lo rechaza a propósito.

```pycon
>>> from stockroom.rules import Product, needs_restock, receive, remove
>>> cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
>>> remove(cable, 10).quantity
0
>>> Product("cab-001", "USB cable", quantity=10, reorder_point=4)
Traceback (most recent call last):
  ...
ValueError: sku must look like ABC-123
>>> needs_restock(remove(cable, 6))
True
>>> receive(cable, 0)
Traceback (most recent call last):
  ...
ValueError: amount must be at least 1
>>> receive(cable, True)
Traceback (most recent call last):
  ...
TypeError: amount must be a whole number
```

Una buena respuesta señala la línea del código, no solo sí o no.

## Tu primera prueba

```python
# practice/m00/first-test/solution/test_remove.py
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
```

```text
$ python practice/check.py m00/first-test --solution
Tests that pass on the correct code: 1
caught  remove-adds-units: remove adds units instead of taking them
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Retirar 1 unidad escondería el segundo defecto: quitar `amount` y quitar siempre 1 dan el mismo resultado cuando la cantidad es 1. Cualquier cantidad de 2 a 10 sirve, igual que otro nombre de función que empiece con `test_`.

## Ver fallar una prueba

```python
# practice/m00/watching-a-test-fail/solution/test_restock.py
from stockroom.rules import Product, needs_restock


def test_stock_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True


def test_stock_above_the_reorder_point_does_not_need_restock():
    cable = Product("CAB-001", "USB cable", quantity=5, reorder_point=4)
    assert needs_restock(cable) is False
```

```text
$ python practice/check.py m00/watching-a-test-fail --solution
Tests that pass on the correct code: 2
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  restock-always: every product needs restock
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

La prueba original usaba 1 unidad, lejos del límite, donde la regla correcta y los dos defectos dan la misma respuesta. Con exactamente 4 unidades, `<` y `<=` son distintos. Con 5, solo una regla que siempre pide reposición responde sí. Ninguna de las dos pruebas encuentra los dos defectos por sí sola.

## Archivos de prueba y estructura del proyecto

Dos nombres estaban mal: el archivo `stock_checks.py` y la función `receive_adds_units`. Renombra el archivo con un nombre como `test_stock.py`, y la función como `test_receive_adds_units`:

```python
# practice/m00/test-layout/solution/test_stock.py
from stockroom.rules import Product, receive, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def test_remove_takes_units():
    assert remove(make_cable(), 3).quantity == 7
```

```text
$ python practice/check.py m00/test-layout --solution
Tests that pass on the correct code: 2
caught  receive-ignores-amount: receive always adds one unit
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Si el verificador dice que un defecto no se encontró, mira el número de pruebas: con 1 en lugar de 2, un nombre sigue mal.

## El ciclo diario de pruebas

La prueba que falla es `test_remove_can_empty_the_stock`. La regla rota: debe ser posible retirar todas las unidades. En la suite completa, cuatro pruebas de otros archivos también fallan con este cambio, porque usan la misma regla. El verificador muestra el mismo fallo sin cambiar tus archivos:

```text
$ python practice/check.py tests/test_rules.py --show remove-rejects-last-unit
..F.........................                                             [100%]
=================================== FAILURES ===================================
_______________________ test_remove_can_empty_the_stock ________________________
suite/test_rules.py:22: in test_remove_can_empty_the_stock
    assert remove(make_product(quantity=10), 10).quantity == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
stockroom/rules.py:53: in remove
    raise InsufficientStock(
E   stockroom.rules.InsufficientStock: CAB-001 has 10 units, cannot remove 10
=========================== short test summary info ============================
FAILED suite/test_rules.py::test_remove_can_empty_the_stock - stockroom.rules...
1 failed, 27 passed in 0.05s
```

Con `-x`, pytest se detiene ahí y no ejecuta el resto. Después de deshacer el cambio, `--lf` ejecuta solo esa prueba, y pasa. Luego la suite completa pasa, y `git diff stockroom/rules.py` no muestra nada. Las respuestas que escribiste en las carpetas `start` son otros cambios, y puedes conservarlas.

Una buena respuesta dice la regla con palabras. "Falló la línea 22" dice dónde, no qué se rompió.

[Volver a la guía](../../../docs/localized/README.es.md)
