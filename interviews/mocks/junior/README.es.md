# Simulacro de entrevista Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nivel:** Junior

**Cómo usar.** Reserva 30 minutos, con un reloj y sin otro material. Haz las etapas en orden y detén cada una cuando se acabe su tiempo. Si puedes, pide a una persona que lea las preguntas. Evalúate solo al final.

`mock-junior` · Dificultad: media

## Etapa 1: Apertura (3 minutos)

Háblame de una prueba que escribiste, en el trabajo o estudiando. ¿Qué regla comprobaba, y qué error detectaría?

## Etapa 2: Conceptos (6 minutos)

Responde a cada pregunta en unos dos minutos. Uno: en un informe de pytest, ¿qué diferencia hay entre `F` y `E`? Dos: ¿qué diferencia hay entre `skip` y `xfail`? Tres: una función rechaza un pedido no válido con el error correcto. ¿Qué más puede estar mal?

## Etapa 3: Lectura de una prueba (7 minutos)

`to_restock` devuelve, en orden, los SKU de los productos que están en su punto de reposición o por debajo. Esta prueba pasa. Encuentra al menos tres problemas y di o escribe cómo la mejorarías.

```python
def test_stock():
    stock = Stock()
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    stock.add(Product("MOU-001", "Mouse", quantity=5, reorder_point=5))
    result = stock.to_restock()
    assert "MOU-001" in result
    stock.receive("MOU-001", 1)
    assert stock.to_restock() == []
    stock.remove("CAB-001", 5)
    assert len(stock.to_restock()) == 0
```

## Etapa 4: Pruebas en papel (9 minutos)

El cuerpo de esta función está listo, pero no puedes verlo. Escribe sus pruebas en papel. Di en voz alta por qué elegiste cada valor.

```python
def shelf(weight):
    """Return the shelf for a box, by its weight in whole kilograms.

    Up to 5 kg: "top". Up to 20 kg: "middle". Heavier: "floor".
    A weight below 1 raises ValueError.
    """
```

## Etapa 5: Tus preguntas (5 minutos)

¿Qué te gustaría preguntarnos sobre cómo trabajamos con las pruebas?

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Respuestas](answers/README.es.md)
