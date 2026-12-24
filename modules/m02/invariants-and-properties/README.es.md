# Invariantes y razonamiento por propiedades

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enunciar una propiedad válida para toda entrada aceptada y comprobarla en muchos casos

## Prerrequisitos

[Estado después de un fallo](../state-after-failure/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Hasta aquí, cada caso tenía su propio resultado esperado. Hay otro camino: enunciar algo que es verdad para toda entrada válida y comprobarlo en muchas de ellas. Esa afirmación es una propiedad. Cuando dice que algo no cambia, también se llama invariante.

Tres preguntas ayudan a encontrar una:

- **¿Qué se conserva?** Retirar unidades de varios productos reduce el total exactamente en esas unidades.
- **¿Qué lo deshace?** Recibir unidades y después retirar las mismas unidades devuelve el mismo producto.
- **¿Qué no puede ocurrir nunca?** La cantidad nunca queda por debajo de cero.

Una propiedad no necesita una lista de resultados, así que un bucle puede probar cientos de entradas, incluso las que no habrías elegido.

## Ejemplos

El total del inventario después de `remove_all`, para cada par válido de cantidades a partir de 10 cables y 3 ratones:

```python
# practice/m02/invariants-and-properties/example/test_total.py
from stockroom.rules import Product
from stockroom.stock import Stock


def total(stock):
    return sum(product.quantity for product in stock.products())


def test_remove_all_lowers_the_total_by_the_units_taken():
    for cables in range(1, 11):
        for mice in range(1, 4):
            stock = Stock([
                Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
                Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
            ])
            stock.remove_all({"CAB-001": cables, "MOU-001": mice})
            assert total(stock) == 13 - (cables + mice), f"{cables} cables, {mice} mice"
```

Los bucles prueban 10 × 3 = 30 pares, siempre los mismos, así que un fallo se puede repetir. La lección "Pruebas parametrizadas" desaconsejó un bucle porque se detiene en el primer fallo. Aquí todas las entradas comprueban la misma afirmación, y basta con el primer par que la rompe. El texto después de la coma en el `assert` aparece cuando este falla y dice qué par fue.

Hay herramientas que eligen las entradas por ti. Hypothesis es una de ellas; es opcional y no está instalada en esta guía.

## Resultados esperados

```text
$ python -m pytest -q practice/m02/invariants-and-properties/example
.                                                                        [100%]
1 passed in 0.01s
```

Una prueba, 30 casos. Pero una propiedad es más débil que un ejemplo en un punto: algunas respuestas equivocadas también la cumplen. Si el código confundiera los dos productos al guardar, con los cables restantes guardados como ratones y los ratones restantes como cables, el total seguiría siendo correcto. Por eso, las propiedades se suman a los ejemplos y no los sustituyen.

## Errores comunes

Repetir en la prueba el cálculo del código: entonces el mismo error está en los dos lados. Un bucle sin valores, como `range(1, 1)`: no se comprueba nada, y la prueba pasa. Entradas aleatorias sin una semilla fija, el número del que parte el generador: el fallo desaparece en la próxima ejecución. Incluir entradas que la regla rechaza: una propiedad habla de las válidas.

## Seguridad

Muchos casos llevan tiempo. Mantén los intervalos lo bastante pequeños para que la suite siga siendo rápida, y nunca ejecutes un bucle así contra un servicio real.

## Actividad guiada

La ida y vuelta: recibir unidades y después retirar las mismas unidades devuelve el mismo producto. La carpeta start lo comprueba con una sola entrada:

```python
# practice/m02/invariants-and-properties/start/test_round_trip.py
from stockroom.rules import Product, receive, remove


def test_receive_then_remove_gives_the_same_product():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(receive(cable, 1), 1) == cable
```

No encuentra los tres defectos plantados. En `practice/m02/invariants-and-properties/start/test_round_trip.py`, comprueba la propiedad para muchas cantidades iniciales (`quantity`) y muchas cantidades recibidas (`amount`). Antes de elegir los intervalos, responde: ¿cuál es la menor cantidad inicial válida? ¿Y la menor cantidad recibida válida? Después ejecuta:

```bash
python practice/check.py m02/invariants-and-properties
```

Uno de los defectos aparece con una única cantidad inicial. ¿Cuál? ¿Y qué defecto no vería nunca la ida y vuelta, por muchos casos que pruebes? Compara con la [respuesta](../answers/README.es.md#invariantes-y-razonamiento-por-propiedades).

## Resumen

Una propiedad dice qué es verdad para toda entrada válida. Compruébala en muchos casos fijos, desde los más pequeños, y conserva al lado algunos ejemplos con resultados exactos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Estado después de un fallo](../state-after-failure/README.es.md)
