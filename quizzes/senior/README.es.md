# Quiz Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nivel:** Senior

**Cómo usar.** Responde a las 12 preguntas antes de abrir las respuestas. La comparación es exacta: la letra, verdadero o falso, o el mismo texto. Un resultado no certifica un nivel. Muestra qué lecciones conviene releer.

## Pregunta 1

`quiz-senior-01` · Dificultad: fácil

Esta es la única prueba de `sign`. ¿Qué dice sobre la función un informe con cobertura de líneas y de ramas?

```python
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def sign(product, on_sale):
    text = product.name
    if on_sale:
        text = "SALE " + text
    return text


def test_a_product_on_sale_has_a_sign():
    assert sign(CABLE, on_sale=True) == "SALE USB cable"
```

- a) No falta ninguna línea, y no falta ninguna de las dos ramas
- b) No falta ninguna línea, y falta una de las dos ramas
- c) Falta una línea, y falta una de las dos ramas
- d) Falta una línea, y no falta ninguna de las dos ramas

## Pregunta 2

`quiz-senior-02` · Dificultad: difícil

Esta suite tiene cobertura total de líneas y ramas de `decide_order`. ¿Qué defecto plantado sobrevive a ella?

```python
CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "expected"), [
    (10, True, False, "ship"),
    (10, False, False, "hold"),
    (11, True, True, "backorder"),
    (11, False, False, "reject"),
])
def test_decide_order(amount, paid, backorder_allowed, expected):
    assert decide_order(CABLE, amount, paid=paid,
                        backorder_allowed=backorder_allowed) == expected


# The code under test, at the end of decide_order:
#     if amount <= product.quantity:
#         return "ship" if paid else "hold"
#     return "backorder" if backorder_allowed else "reject"
```

- a) `if amount < product.quantity:`
- b) `return "ship" if backorder_allowed else "hold"`
- c) `return "backorder" if paid else "reject"`
- d) `return "reject" if backorder_allowed else "backorder"`

## Pregunta 3

`quiz-senior-03` · Dificultad: media

Las tres pruebas pasan en el orden del archivo. Alguien ejecuta el mismo archivo de la última prueba a la primera. ¿Cuántas pruebas fallan?

```python
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

STOCK = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_received_units_are_added():
    STOCK.receive("CAB-001", 5)
    assert STOCK.get("CAB-001").quantity == 15


def test_removed_units_leave():
    STOCK.remove("CAB-001", 5)
    assert STOCK.get("CAB-001").quantity == 10


def test_eleven_units_are_refused():
    with pytest.raises(InsufficientStock):
        STOCK.remove("CAB-001", 11)
```

Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.

## Pregunta 4

`quiz-senior-04` · Dificultad: media

Esta prueba pasa en algunas ejecuciones y falla en otras, incluso cuando se ejecuta sola. ¿Cuál es la mejor corrección?

```python
def names_to_count(stock):
    """Return each product name once. The order is not promised."""
    return list({product.name for product in stock.products()})


def test_each_name_appears_once():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
    assert names_to_count(stock) == ["Mouse", "USB cable"]
```

- a) Definir `PYTHONHASHSEED` con un valor fijo en la computadora que ejecuta la CI
- b) Ejecutar la prueba hasta tres veces y aceptarla cuando una ejecución pase
- c) Comprobar solo que `len(names_to_count(stock))` es igual a 2
- d) Comparar `sorted(names_to_count(stock))` con la lista ordenada de nombres

## Pregunta 5

`quiz-senior-05` · Dificultad: media

Treinta pruebas comprueban las cantidades que acepta `remove`. Cada una inicia `python -m stockroom` en un proceso nuevo, y juntas tardan 15 segundos. ¿Cuál es el mejor plan?

- a) Probar las cantidades en la regla, conservar una prueba con proceso y comparar defectos plantados
- b) Marcar las treinta pruebas con `slow` y ejecutarlas solo antes de entregar una versión nueva
- c) Conservar las treinta pruebas y hacer que compartan una base, con una fixture de alcance `session`
- d) Conservar una prueba con una cantidad válida y eliminar las demás, que inician el mismo proceso

## Pregunta 6

`quiz-senior-06` · Dificultad: fácil

Este cambio es una refactorización: para todo pedido válido, la respuesta es la misma que antes.

```python
# Before, at the end of decide_order:
    if amount <= product.quantity:
        return "ship" if paid else "hold"
    return "backorder" if backorder_allowed else "reject"

# After:
    if amount > product.quantity:
        return "backorder" if backorder_allowed else "reject"
    return "ship" if paid else "hold"
```

¿Verdadero o falso?

## Pregunta 7

`quiz-senior-07` · Dificultad: difícil

Esta función no tiene una regla escrita, y vas a registrar lo que hace hoy en una prueba de caracterización. ¿Qué imprime la última línea?

```python
def label(p, w=20, f=0):
    s = p.name.strip().upper()
    if len(s) > w:
        s = s[:w - 1] + "."
    if f == 1:
        s = s + " x" + str(p.quantity)
    else:
        if p.quantity == 0:
            s = "OUT " + s
        elif p.quantity <= p.reorder_point:
            s = "* " + s
    return p.sku[4:] + " " + s


cable = Product("CAB-001", "USB cable", quantity=0, reorder_point=4)
print(label(cable, w=8, f=1))
```

Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.

## Pregunta 8

`quiz-senior-08` · Dificultad: fácil

Trabajas con TDD. Escribes una prueba para una regla nueva, la ejecutas antes de cambiar el código, y pasa. ¿Qué haces ahora?

- a) Seguir con el caso siguiente, porque el objetivo del ciclo es una suite en verde
- b) Escribir el código de la regla de todos modos, para que quede explícito en la función
- c) Averiguar el motivo: ¿la regla ya existe, o la prueba no puede fallar?
- d) Eliminar la prueba, porque una regla que ya funciona no necesita protección

## Pregunta 9

`quiz-senior-09` · Dificultad: media

Una tienda usa Stockroom, y tienes un día para añadir pruebas. Según el riesgo, ¿cuál de estos problemas pruebas primero?

- a) La base queda bloqueada dos veces por semana, y el comando se detiene con un mensaje de error
- b) La importación semanal de archivos de tres proveedores puede perder una fila buena sin mensaje
- c) Las columnas de `list` pierden la alineación con cantidades de más de cinco dígitos
- d) La etiqueta de un producto con un nombre largo se corta en medio de una palabra

## Pregunta 10

`quiz-senior-10` · Dificultad: difícil

Revisas esta prueba, que pasa. ¿Qué comentario es el más importante?

```python
def test_a_refused_removal_changes_nothing():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    before = stock

    with pytest.raises(InsufficientStock):
        stock.remove("CAB-001", 11)

    assert stock == before
```

- a) `before` es el mismo objeto que `stock`. Guarda `stock.products()` en su lugar
- b) `pytest.raises` no tiene `match`. Añade el mensaje, porque el tipo no es suficiente
- c) La prueba comprueba dos cosas. Divídela, con un `assert` en cada prueba nueva
- d) El nombre es demasiado largo. Acórtalo a `test_remove`, el método que se llama

## Pregunta 11

`quiz-senior-11` · Dificultad: media

Una prueba falla solo en el job de Windows. Para reproducirla en cualquier sistema, escribes el archivo con los finales de línea de Windows. `path` es un archivo en una carpeta temporal. ¿Qué imprime este código?

```python
path.write_text("CAB-001\nMOU-001\n", encoding="utf-8", newline="\r\n")
text = path.read_bytes().decode("utf-8")
print(repr(text.split("\n")[0]))
```

Escribe el texto exacto, con las mismas mayúsculas y los mismos espacios.

## Pregunta 12

`quiz-senior-12` · Dificultad: media

Antes de que elimines una prueba, la suite detecta ocho defectos plantados. Después, detecta los mismos ocho. Esto demuestra que no se perdió ninguna protección.

¿Verdadero o falso?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Respuestas](answers/README.es.md)
