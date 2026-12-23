# Entradas inválidas y casos negativos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comprobar que una entrada inválida se rechaza con el error documentado

## Prerrequisitos

[Tablas de decisión](../decision-tables/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Un caso negativo da al código algo que debe rechazar. El resultado esperado no es "se rompe": es el error documentado, con su tipo y su mensaje.

Tres hábitos hacen útiles los casos negativos:

- **Una cosa inválida a la vez.** El código se detiene en el primer problema que encuentra. Si la entrada tiene dos, nunca se llega a la segunda comprobación, y puede desaparecer sin que falle ninguna prueba.
- **El error viene de la regla.** En Stockroom, un valor del tipo equivocado genera `TypeError`, y un valor que rompe la regla genera `ValueError`. Si la documentación no lo dice, decídelo y escríbelo antes de la prueba.
- **Un vecino válido.** Una función que rechaza todo pasa todas las pruebas negativas. Conserva al menos un caso que deba aceptarse.

## Ejemplos

Cantidades que `receive` debe rechazar, todas con el mismo producto. El error y el mensaje también son parámetros del caso:

```python
# practice/m02/negative-cases/example/test_receive_refuses.py
import pytest

from stockroom.rules import Product, receive

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "error", "message"), [
    pytest.param(0, ValueError, "amount must be at least 1", id="zero"),
    pytest.param(-5, ValueError, "amount must be at least 1", id="negative"),
    pytest.param("5", TypeError, "amount must be a whole number", id="text"),
    pytest.param(None, TypeError, "amount must be a whole number", id="missing"),
    pytest.param(True, TypeError, "amount must be a whole number", id="yes or no"),
])
def test_invalid_amount_is_refused(amount, error, message):
    with pytest.raises(error, match=message):
        receive(CABLE, amount)


def test_the_same_product_accepts_a_valid_amount():
    assert receive(CABLE, 5).quantity == 15
```

Cada caso tiene un solo problema, y cada grupo de entradas inválidas está ahí. `True` tiene su propio caso porque Python lo trata como el número 1. Sin la comprobación, el inventario recibiría una unidad.

## Resultados esperados

```text
$ python -m pytest -q practice/m02/negative-cases/example
......                                                                   [100%]
6 passed in 0.02s
```

Cinco rechazos y una aceptación. Sin el mensaje, la prueba aceptaría cualquier `ValueError`, incluso el de otra comprobación.

## Errores comunes

Varios valores inválidos en una llamada: la prueba demuestra solo la primera comprobación. Esperar `Exception`: un error de escritura en la prueba también genera una excepción, y la prueba pasaría. Ejecutar el código para descubrir qué error esperar: eso confirma lo que el código hace, no lo que debería hacer. Probar solo entradas del tipo equivocado y olvidar las que tienen el tipo correcto y un valor imposible.

## Seguridad

Los mensajes de error pueden acabar en logs y pantallas. Un mensaje debe ayudar a corregir la entrada sin repetir contraseñas ni datos personales, y tus ejemplos inválidos también deben ser inventados.

## Actividad guiada

Esta prueba da a `Product` cuatro valores inválidos a la vez, y pasa:

```python
# practice/m02/negative-cases/start/test_product.py
import pytest

from stockroom.rules import Product


def test_invalid_product_is_refused():
    with pytest.raises(ValueError):
        Product("cab-001", "   ", quantity=-1, reorder_point=-1)
```

No encuentra los cuatro defectos plantados. ¿Por qué? En `practice/m02/negative-cases/start/test_product.py`, escribe un caso para cada problema: un SKU en minúsculas, un nombre solo con espacios, una cantidad de -1 y un punto de reposición de -1. En cada caso, los otros tres campos deben ser válidos. Los mensajes están en `stockroom/rules.py`; comprueba que cada uno dice lo mismo que la regla. Añade una prueba para un producto válido y ejecuta:

```bash
python practice/check.py m02/negative-cases
```

Compara con la [respuesta](../answers/README.es.md#entradas-inválidas-y-casos-negativos).

## Resumen

Un caso negativo tiene un problema, un error documentado y un vecino válido. Así, cada comprobación del código tiene una prueba que nota cuándo desaparece.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tablas de decisión](../decision-tables/README.es.md) · [Siguiente: Estado después de un fallo](../state-after-failure/README.es.md)
