# Simulacro de entrevista Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nivel:** Senior

**Cómo usar.** Reserva 60 minutos, con un reloj y sin otro material. Haz las etapas en orden y detén cada una cuando se acabe su tiempo. Si puedes, pide a una persona que lea las preguntas. Evalúate solo al final.

`mock-senior` · Dificultad: difícil

## Etapa 1: Apertura (5 minutos)

Háblame de una decisión sobre pruebas que hoy tomarías de otra forma. ¿Qué aprendiste de ella?

## Etapa 2: Conceptos (10 minutos)

Responde a cada pregunta en unos tres minutos. Uno: un defecto plantado sobrevive a la suite. ¿Siempre escribes una prueba nueva? Dos: una prueba pasa con toda la suite y falla cuando se ejecuta sola. ¿Qué te dice esto, y qué buscas? Tres: una prueba de caracterización y una prueba de regresión parecen iguales en el código. ¿Cuál es la diferencia?

## Etapa 3: Revisión de un pull request (15 minutos)

Una persona que llegó hace dos semanas abre este pull request. Las pruebas pasan, y la cobertura de `transfer` es del 100%. `Stock.receive` genera `UnknownProduct` cuando el SKU no está en el inventario, y `Stock.remove` genera `InsufficientStock` cuando no hay unidades suficientes. Escribe los comentarios que dejarías. Incluye una prueba que muestre el problema más grave.

```python
def transfer(source, target, sku, amount):
    """Move units of one product to another stock, all of them or none."""
    target.receive(sku, amount)
    source.remove(sku, amount)


def cables(quantity):
    return Stock([Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)])


def test_transfer():
    source, target = cables(10), cables(2)
    transfer(source, target, "CAB-001", 3)
    assert source.get("CAB-001").quantity == 7
    assert target.get("CAB-001").quantity == 5


def test_transfer_too_many():
    source, target = cables(10), cables(2)
    with pytest.raises(InsufficientStock):
        transfer(source, target, "CAB-001", 11)
    assert source.get("CAB-001").quantity == 10
```

## Etapa 4: Pruebas en papel (15 minutos)

Esta función escribe la lista para la persona que recoge los productos. Cada elemento es un par de SKU y cantidad. No tiene pruebas ni una regla escrita, y la semana que viene debes cambiar el formato de la primera parte. Escribe en papel las pruebas que quieres tener antes de tocarla y di qué preguntarías a quienes usan la lista.

```python
def pick_text(items, urgent=0):
    t = ""
    n = 0
    for sku, q in items:
        if q <= 0:
            continue
        n = n + 1
        t = t + sku[4:] + ":" + str(q)
        if urgent and q > 10:
            t = t + "!"
        t = t + ";"
    if n > 3:
        return str(n) + " lines|" + t
    return t
```

## Etapa 5: Una situación en el trabajo (10 minutos)

El lunes, una tienda descubre que 40 productos de la importación del viernes no están en el inventario, y no apareció ningún mensaje. La suite estaba en verde, con un 95% de cobertura. La dirección te pregunta dos cosas: ¿por qué las pruebas no lo vieron, y qué va a cambiar? ¿Qué haces primero, y qué respondes?

## Etapa 6: Tus preguntas (5 minutos)

¿Qué necesitas saber de nosotros para decidir si quieres este trabajo?

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Respuestas](answers/README.es.md)
