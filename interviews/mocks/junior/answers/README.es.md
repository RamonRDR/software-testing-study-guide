# Simulacro de entrevista Junior: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Otras respuestas pueden ser igual de buenas. Usa la rúbrica para valorar lo que tiene la tuya.

## Etapa 1: Apertura (3 minutos)

Mientras estudiaba, trabajé con un pequeño inventario. Una regla dice que nadie puede retirar más unidades de las que hay. Mi primera prueba retiraba 25 unidades de 10 y esperaba un rechazo. Pasaba, pero también pasaría si el código rechazara retirar exactamente 10. Entonces añadí dos casos: 10 unidades, que debe funcionar, y 11, que debe rechazarse. Para ver si eran útiles, cambié `>` por `>=` en el código, y el caso de 10 falló. Desde entonces, busco primero el límite y miro fallar una vez cada prueba nueva.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Cuenta un caso concreto, con una regla y valores
- Dice qué error detecta la prueba
- Muestra algo que aprendió, y lo cuenta en menos de tres minutos

## Etapa 2: Conceptos (6 minutos)

Uno: `F` significa que falló la propia prueba, por ejemplo en un `assert`. `E` significa que se rompió algo fuera de ella, como una fixture que no pudo abrir un archivo, así que leo la fixture, y no la prueba.

Dos: `skip` no ejecuta la prueba, y lo uso cuando la prueba no puede ejecutarse aquí, por ejemplo en otro sistema operativo. `xfail` la ejecuta y espera un fallo, para un defecto conocido que nadie ha corregido todavía. Los dos necesitan un motivo, y ninguno sirve para ocultar una prueba en rojo.

Tres: la función puede haber cambiado los datos antes de rechazar. El usuario ve un error y cree que no pasó nada, pero faltan unidades. Por eso comparo el estado de antes y de después del rechazo.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Separa el fallo de la prueba de un error en su preparación
- Da un uso adecuado para `skip` y uno para `xfail`
- Menciona que los datos deben seguir iguales después del rechazo

## Etapa 3: Lectura de una prueba (7 minutos)

El nombre no dice qué regla se rompió. Hay tres situaciones en una prueba, así que el primer fallo oculta los demás. `"MOU-001" in result` también pasaría si la lista tuviera el cable, que no necesita reposición. Y el último paso retira 5 cables, lo que deja 5 con un punto de reposición de 4: nunca prueba el momento en que el producto pasa a necesitar reposición. Yo escribiría tres pruebas con una fixture y compararía la lista completa:

```python
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=5, reorder_point=5),
    ])


def test_only_the_product_at_its_reorder_point_is_listed(stock):
    assert stock.to_restock() == ["MOU-001"]


def test_a_product_above_its_reorder_point_leaves_the_list(stock):
    stock.receive("MOU-001", 1)
    assert stock.to_restock() == []


def test_a_product_that_falls_to_its_reorder_point_is_listed(stock):
    stock.remove("CAB-001", 6)
    assert stock.to_restock() == ["CAB-001", "MOU-001"]
```

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Nota que una prueba cubre varias situaciones y tiene un nombre vacío
- Explica por qué `in` acepta una lista equivocada
- Ve que el último paso no llega al límite
- Propone pruebas con una acción y resultados completos

## Etapa 4: Pruebas en papel (9 minutos)

La regla tiene cuatro grupos, así que hay tres límites: entre 0 y 1, entre 5 y 6 y entre 20 y 21. Pruebo los dos vecinos de cada uno. Una caja de 12 kg no añadiría nada, porque 6 y 20 ya representan el grupo del medio. Los pesos rechazados van en una prueba propia, porque el resultado esperado es un error.

```python
import pytest


@pytest.mark.parametrize(("weight", "expected"), [
    pytest.param(1, "top", id="lightest box"),
    pytest.param(5, "top", id="last on the top shelf"),
    pytest.param(6, "middle", id="first in the middle"),
    pytest.param(20, "middle", id="last in the middle"),
    pytest.param(21, "floor", id="first on the floor"),
])
def test_the_weight_decides_the_shelf(weight, expected):
    assert shelf(weight) == expected


@pytest.mark.parametrize("weight", [0, -1])
def test_a_weight_below_one_is_refused(weight):
    with pytest.raises(ValueError):
        shelf(weight)
```

También preguntaría qué debe ocurrir con 5.5 kg o con texto, porque la regla solo habla de kilogramos enteros.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Prueba los dos lados de los límites en 5 y en 20
- Incluye el menor peso válido y los rechazados
- Escribe pruebas que pytest podría ejecutar, con nombres o ID claros
- Explica las elecciones y pregunta lo que la regla no dice

## Etapa 5: Tus preguntas (5 minutos)

Preguntaría tres cosas. ¿Cuándo impidió por última vez una prueba que un defecto llegara a un usuario? La respuesta muestra si la suite es útil, mejor que el número de pruebas. ¿Qué ocurre aquí cuando una prueba está en rojo y el cambio es urgente? ¿Y quién revisa las pruebas de quien acaba de llegar? Quiero aprender, así que me gustaría saber cómo recibiré comentarios sobre mis primeras semanas de trabajo.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Pregunta por el trabajo diario, y no solo por las herramientas
- Pregunta algo cuya respuesta cambiaría una decisión
- Muestra interés por aprender y por recibir comentarios

**Lección:** [Leer informes y códigos de salida](../../../../modules/m01/reading-reports/README.es.md), [Marcadores, skip y xfail](../../../../modules/m01/markers-skip-xfail/README.es.md), [Preparar, actuar, verificar](../../../../modules/m01/arrange-act-assert/README.es.md), [Valores límite](../../../../modules/m02/boundary-values/README.es.md), [Estado después de un fallo](../../../../modules/m02/state-after-failure/README.es.md), [Tu primera fixture](../../../../modules/m03/first-fixture/README.es.md)

## Navegación

[Guía](../../../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
