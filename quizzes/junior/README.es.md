# Quiz Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nivel:** Junior

**Cómo usar.** Responde a las 12 preguntas antes de abrir las respuestas. La comparación es exacta: la letra, verdadero o falso, o el mismo texto. Un resultado no certifica un nivel. Muestra qué lecciones conviene releer.

## Pregunta 1

`quiz-junior-01` · Dificultad: fácil

Seis pruebas comprueban `remove`, y todas pasan. ¿Qué demuestra ese resultado?

- a) La función no tiene defectos en las reglas que describe su documentación
- b) La función da el resultado esperado en los seis casos que se ejecutaron
- c) Las pruebas ejecutaron cada línea de la función al menos una vez
- d) El próximo cambio en la función no romperá esos seis casos

## Pregunta 2

`quiz-junior-02` · Dificultad: fácil

Esta prueba pasa. ¿Qué frase sobre ella es verdadera?

```python
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3)
```

- a) Fallaría si `remove` retirara 4 unidades en lugar de 3
- b) Fallaría si `remove` devolviera un producto con 0 unidades
- c) Mostraría 6 y 7 en el informe si saliera una unidad de más
- d) Seguiría pasando si `remove` devolviera el producto sin cambios

## Pregunta 3

`quiz-junior-03` · Dificultad: media

¿Qué imprime este código?

```python
from stockroom.rules import Product, receive, remove

cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
remove(cable, 3)
receive(cable, 5)
print(cable.quantity)
```

Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.

## Pregunta 4

`quiz-junior-04` · Dificultad: media

En Stockroom, un SKU tiene la forma `ABC-123`. Esta prueba pasa. ¿Por qué?

```python
import pytest

from stockroom.rules import Product, remove


def test_zero_units_are_refused():
    with pytest.raises(ValueError):
        cable = Product("CAB-1", "USB cable", quantity=10, reorder_point=4)
        remove(cable, 0)
```

- a) Crear el producto genera `ValueError`, y `remove` nunca se ejecuta
- b) `remove` rechaza 0 unidades con `ValueError`, como dice el nombre
- c) Las dos líneas generan `ValueError`, y `pytest.raises` acepta ambas
- d) `pytest.raises` sin `match` pasa con o sin un error

## Pregunta 5

`quiz-junior-05` · Dificultad: fácil

Estas cuatro pruebas están en `test_stock.py`, el único archivo de pruebas. ¿Cuántas ejecuta `python -m pytest -k "restock and not above"`?

```python
def test_restock_at_the_reorder_point():
    pass


def test_no_restock_above_the_reorder_point():
    pass


def test_list_shows_the_products_to_restock():
    pass


def test_receive_adds_the_units():
    pass
```

Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.

## Pregunta 6

`quiz-junior-06` · Dificultad: media

Alguien corrigió el defecto que cita `reason`, pero dejó el marcador. Stockroom define `xfail_strict = true`. Esta es la única prueba de la ejecución. ¿Cuál es el código de salida?

```python
import pytest

from stockroom.rules import Product, remove


@pytest.mark.xfail(reason="remove takes one unit too many")
def test_remove_takes_the_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
```

- a) 0, porque la única prueba de la ejecución pasa
- b) 0, porque el marcador solo cambia la letra en el informe
- c) 1, porque un éxito que nadie esperaba cuenta como fallo
- d) 5, porque una prueba marcada no se ejecuta y no queda ninguna

## Pregunta 7

`quiz-junior-07` · Dificultad: fácil

Una carpeta tiene solo esta prueba. Alguien escribe `python -m pytest -k recieve`, con una errata. Ninguna prueba falla, así que el código de salida es 0.

```python
from stockroom.rules import Product, remove


def test_remove_takes_the_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
```

¿Verdadero o falso?

## Pregunta 8

`quiz-junior-08` · Dificultad: difícil

`boxes_to_order` devuelve las cajas enteras que llevan un producto a al menos `target` unidades. `missing` es el objetivo menos la cantidad, y el teclado tiene 4 unidades. ¿Qué objetivo revela el defecto del comentario?

```python
from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product

KEYBOARD = Product("KEY-001", "Keyboard", quantity=4, reorder_point=4)

# In boxes_to_order, the correct last line:
#     return (missing + box - 1) // box
# The same line with a defect:
#     return missing // box + 1
boxes_to_order(KEYBOARD, target=..., box=5)
```

- a) 20
- b) 22
- c) 24
- d) 27

## Pregunta 9

`quiz-junior-09` · Dificultad: fácil

Con existencias suficientes, un pedido pagado da `ship` y uno sin pagar da `hold`. Sin existencias suficientes, la respuesta es `backorder` cuando se permite esperar y `reject` cuando no. ¿Qué imprime este código?

```python
from stockroom.orders import decide_order
from stockroom.rules import Product

mouse = Product("MOU-001", "Mouse", quantity=5, reorder_point=2)
print(decide_order(mouse, 6, paid=True, backorder_allowed=False))
```

Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.

## Pregunta 10

`quiz-junior-10` · Dificultad: difícil

El orden de los campos es SKU, nombre, cantidad y punto de reposición. ¿Qué línea, en el lugar de `...`, hace que esta prueba pase hoy y falle si alguien borra la comprobación de nombres en blanco?

```python
import pytest

from stockroom.rules import Product


def test_a_blank_name_is_refused():
    with pytest.raises(ValueError):
        ...  # One line that creates a product.
```

- a) `Product("cab-001", "   ", 10, 4)`
- b) `Product("CAB-001", None, 10, 4)`
- c) `Product("CAB-001", "   ", -1, 4)`
- d) `Product("CAB-001", "   ", 10, 4)`

## Pregunta 11

`quiz-junior-11` · Dificultad: media

¿Qué ocurre cuando pytest ejecuta este archivo de arriba abajo?

```python
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture(scope="module")
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_adds_units(stock):
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7
```

- a) Las dos pruebas pasan, porque cada una pide la fixture por su nombre
- b) La primera prueba pasa, y la segunda falla porque encuentra 12 unidades
- c) Las dos pruebas pasan, porque pytest da una copia del valor a cada una
- d) La segunda prueba tiene un error, porque se cambió el valor compartido

## Pregunta 12

`quiz-junior-12` · Dificultad: media

La primera prueba falla. La segunda prueba, que se ejecuta después, pasa.

```python
import pytest

events = []


@pytest.fixture
def box():
    events.append("open")
    yield "box"
    events.append("close")


def test_the_box_is_a_shelf(box):
    assert box == "shelf"


def test_the_box_was_closed():
    assert events == ["open", "close"]
```

¿Verdadero o falso?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Respuestas](answers/README.es.md)
