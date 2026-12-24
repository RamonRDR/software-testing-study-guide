# Revisar pruebas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar pruebas según su claridad, su relevancia y su capacidad de fallar

## Prerrequisitos

[Una estrategia de pruebas por riesgo](../risk-based-strategy/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Una prueba nueva se revisa como cualquier otro código, pero la pregunta principal es otra. Un error en el programa hace fallar una prueba. Un error en una prueba, por lo general, no produce ningún efecto visible: la prueba sigue en verde.

Haz tres preguntas, en este orden:

1. **¿Puede fallar?** Busca el `assert` y pregunta si siempre se ejecuta, y con qué valores. Después rompe el código o la expectativa y mira cómo falla la prueba.
2. **¿Es relevante?** Di qué regla protege y qué defecto encontraría. Si no puedes, pregunta a quien la escribió.
3. **¿Es clara?** Lee solo el nombre y el mensaje del fallo. ¿Te dicen qué dejó de funcionar?

El orden importa. Un nombre mejor no ayuda a una prueba que nunca comprueba nada.

Un comentario útil da un hecho, su consecuencia y una sugerencia. "No me gusta este bucle" no da ninguno de los tres.

## Ejemplos

Alguien propone esta prueba para la lista de productos que hay que reponer. Pasa:

```python
# practice/m08/reviewing-tests/example/test_proposed.py
from stockroom.rules import Product, needs_restock
from stockroom.stock import Stock


def test_restock():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    for sku in stock.to_restock():
        assert needs_restock(stock.get(sku))
```

Hay un `assert`, pero está dentro de un bucle. Para responder a la primera pregunta, quien revisa cambia la expectativa por algo absurdo:

```python
# from practice/m08/reviewing-tests/example/test_nonsense.py
    for sku in stock.to_restock():
        # Nonsense on purpose: this must fail, if it runs.
        assert sku == "banana"
```

## Resultados esperados

```text
$ python -m pytest -q practice/m08/reviewing-tests/example/test_proposed.py
.                                                                        [100%]
1 passed in 0.01s
```

```text
$ python -m pytest -q practice/m08/reviewing-tests/example/test_nonsense.py
.                                                                        [100%]
1 passed in 0.01s
```

La versión absurda también pasa. El único producto tiene 10 unidades y un punto de reposición de 4, así que la lista está vacía y el cuerpo del bucle nunca se ejecuta. La prueba no puede fallar mientras `to_restock` devuelva una lista vacía, y un defecto que pierde todos los productos hace exactamente eso.

El comentario de la revisión: "Con este producto, `to_restock()` devuelve una lista vacía, así que el `assert` nunca se ejecuta. Cambié la comparación por `"banana"` y la prueba siguió pasando. ¿Puedes añadir un producto con pocas unidades y comparar la lista completa?"

Quien la escribió está de acuerdo y le da a la prueba el nombre de la regla:

```python
# from practice/m08/reviewing-tests/example/test_after_review.py
def test_only_the_low_product_is_in_the_restock_list():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
    assert stock.to_restock() == ["MOU-001"]
```

```text
$ python -m pytest -q practice/m08/reviewing-tests/example/test_after_review.py
.                                                                        [100%]
1 passed in 0.01s
```

## Errores comunes

Aprobar porque las pruebas están en verde: para quien las escribió también lo estaban. Discutir nombres y espacios antes de preguntar si la prueba puede fallar. Pedir más pruebas sin decir qué defecto falta. Romper el código para comprobar una prueba y olvidarse de deshacerlo.

## Seguridad

Ejecutar las pruebas de otra persona es ejecutar su código en tu computadora. Lee antes el cambio, sobre todo cuando toca archivos, la red o `conftest.py`.

## Actividad guiada

Revisa este archivo como si fuera la propuesta de un colega. Todas las pruebas pasan:

```python
# practice/m08/reviewing-tests/start/test_pull_request.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import InsufficientStock, Product, needs_restock
from stockroom.stock import Stock


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("KEY-001", "Keyboard", quantity=2, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_received_units_are_added():
    stock = make_stock()
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_all():
    stock = make_stock()
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
        assert stock.get("CAB-001").quantity == 10


def test_to_restock():
    stock = make_stock()
    expected = [p.sku for p in stock.products() if needs_restock(p)]
    assert stock.to_restock() == expected


def test_days_left():
    assert days_left(make_stock().get("CAB-001"), daily_use=4)
```

1. Para cada prueba, responde a las tres preguntas. Una de las cuatro no necesita cambios. ¿Cuál?
2. Para cada una de las otras, escribe un comentario con un hecho, su consecuencia y una sugerencia.
3. Ahora ponte en el lugar del autor. Corrige las pruebas hasta que el verificador muestre que se encontraron todos los defectos:

```bash
python practice/check.py m08/reviewing-tests
```

Compara con la [respuesta](../answers/README.es.md#revisar-pruebas).

## Resumen

Pregunta primero si la prueba puede fallar, después si importa y después si es clara. Demuestra la primera respuesta: rompe algo y mira.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Una estrategia de pruebas por riesgo](../risk-based-strategy/README.es.md) · [Siguiente: La suite en la CI](../suite-in-ci/README.es.md)
