# Comparar números y colecciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir una comparación exacta, aproximada o sin orden que se ajuste a la regla

## Prerrequisitos

[Probar excepciones](../testing-exceptions/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

`==` es la comparación correcta para la mayoría de las pruebas. Dos casos piden una decisión antes.

**Números con fracción.** La computadora guarda la mayoría de ellos como una aproximación, así que un cálculo correcto puede diferir en los últimos dígitos:

```pycon
>>> 0.1 + 0.2 == 0.3
False
>>> 0.1 + 0.2
0.30000000000000004
```

`pytest.approx` compara con una tolerancia, la mayor diferencia que aceptas. Sin otros valores, es una millonésima del número esperado. Los números enteros, como una cantidad, no la necesitan.

**Colecciones.** Pregunta si el orden forma parte de la regla. Si es así, compara listas. Si no, compara en una forma sin orden, como un diccionario, para que la prueba no falle por algo que nadie prometió.

Una comparación demasiado floja es peor que una demasiado estricta. La estricta falla, y la miras. La floja pasa y esconde el defecto.

## Ejemplos

`days_left` divide la cantidad entre el uso diario. `products()` promete el orden de los SKU. En la última prueba, solo importa la cantidad de cada producto:

```python
# practice/m01/comparing-values/example/test_compare.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product
from stockroom.stock import Stock

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def test_days_left_keeps_the_fraction():
    assert days_left(CABLE, 3) == pytest.approx(3.33, abs=0.01)


def test_products_come_in_sku_order():
    stock = Stock([MOUSE, CABLE])
    assert stock.products() == [CABLE, MOUSE]


def test_receive_changes_only_one_product():
    stock = Stock([MOUSE, CABLE])
    stock.receive("CAB-001", 5)
    quantities = {product.sku: product.quantity for product in stock.products()}
    assert quantities == {"MOU-001": 3, "CAB-001": 15}
```

```bash
python -m pytest -q practice/m01/comparing-values/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m01/comparing-values/example
...                                                                      [100%]
3 passed in 0.02s
```

La tolerancia debe ajustarse a la regla. Con 10 unidades y 3 por día, las existencias duran 3.33 días, con dos decimales:

```pycon
>>> import pytest
>>> from stockroom.forecast import days_left
>>> from stockroom.rules import Product
>>> cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
>>> days_left(cable, 3)
3.3333333333333335
>>> days_left(cable, 3) == pytest.approx(3.33)
False
>>> days_left(cable, 3) == pytest.approx(3.33, abs=0.01)
True
>>> 3 == pytest.approx(3.33, abs=0.01)
False
>>> 3 == pytest.approx(3.33, abs=1)
True
```

El primer `False` aparece porque 3.33 no está lo bastante cerca para la tolerancia predeterminada. El número 3 es lo que devolvería una función que descarta la fracción. Con `abs=0.01` se rechaza. Con `abs=1` se acepta, y el defecto pasa inadvertido.

En la última prueba, el diccionario se escribió con el ratón primero, y no importa: dos diccionarios son iguales cuando tienen las mismas claves y los mismos valores.

## Errores comunes

Aumentar la tolerancia hasta que la prueba pase. Usar `set(...)` para no pensar en el orden: un conjunto también descarta los elementos repetidos, así que una lista con el mismo SKU dos veces pasaría. Usa `sorted(...)` cuando solo el orden no importa. Comparar una lista con el orden que viste por casualidad, cuando la regla no promete ninguno.

## Seguridad

Para dinero, no uses números con fracción y `approx`. Usa centavos enteros o `Decimal` y compara de forma exacta: una tolerancia aceptaría un total equivocado.

## Actividad guiada

Estas pruebas pasan, pero las dos comparaciones son demasiado flojas:

```python
# practice/m01/comparing-values/start/test_reports.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product
from stockroom.stock import Stock


def test_days_left_keeps_the_fraction():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert days_left(cable, 4) == pytest.approx(2.5, abs=1)


def test_restock_list_is_in_sku_order():
    stock = Stock([
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    ])
    assert set(stock.to_restock()) == {"KEY-001", "MOU-001"}
```

`days_left` debe conservar la fracción, y `to_restock` promete los SKU en orden. Para cada prueba, escribe un resultado equivocado que aceptaría. Después corrige las dos en `practice/m01/comparing-values/start` y ejecuta el verificador:

```bash
python practice/check.py m01/comparing-values
```

¿La primera prueba necesita `pytest.approx`? Compara con la [respuesta](../answers/README.es.md#comparar-números-y-colecciones).

## Resumen

Exacta por defecto, aproximada para fracciones con la menor tolerancia que tenga sentido, sin orden solo cuando la regla no promete ninguno.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Probar excepciones](../testing-exceptions/README.es.md) · [Siguiente: Marcadores, skip y xfail](../markers-skip-xfail/README.es.md)
