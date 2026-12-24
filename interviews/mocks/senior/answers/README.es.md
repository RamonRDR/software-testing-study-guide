# Simulacro de entrevista Senior: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Otras respuestas pueden ser igual de buenas. Usa la rúbrica para valorar lo que tiene la tuya.

## Etapa 1: Apertura (5 minutos)

En un equipo anterior, pedí una prueba en cada corrección y también que cada clase tuviera su archivo de pruebas, con mocks para todo lo que la rodea. La primera regla era buena. La segunda nos costó un año. La suite era rápida y siempre estaba en verde, pero las partes no encajaban: dos defectos de la importación llegaron a los clientes, porque un mock devolvía una lista donde el código real devolvía un objeto. Cada reorganización rompía decenas de pruebas. Hoy pediría pruebas de comportamiento, con objetos reales donde son rápidos, y algunas pruebas de la conexión con la base. También miraría los defectos que se escaparon cada trimestre, para que una mala regla mía se viera en tres meses, y no en doce.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Admite una decisión propia, y no de otros
- Muestra la consecuencia con hechos
- Dice qué haría distinto hoy, y cómo se vería antes el error

## Etapa 2: Conceptos (10 minutos)

Uno: no. Pregunto qué regla rompe el defecto. Si la regla existe, escribo la prueba. Si nadie prometió ese comportamiento, o si el resultado es igual para toda entrada, no hay nada que proteger. Por ejemplo, `<` en lugar de `<=` en un bucle que busca el valor más grande solo cambia cuál de dos valores iguales se queda.

Dos: la prueba necesita algo que otra preparó, como una fila en una base compartida o una variable. La ejecuto después de la mitad de las pruebas que van antes y divido hasta encontrar la que ayuda. Entonces la prueba debe preparar sus propios datos.

Tres: el origen del resultado esperado. En una prueba de regresión, viene de la regla, así que un fallo significa que el defecto volvió. En una prueba de caracterización, viene del código de hoy, bien o mal, así que un fallo solo significa que algo cambió. Alguien debe decidir si el cambio es bueno.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Da un caso en que un superviviente no necesita prueba
- Lee el fallo en solitario como una preparación que falta y dice cómo buscar
- Separa los dos tipos de prueba por el origen del resultado esperado
- Dice qué significa el fallo de cada una

## Etapa 3: Revisión de un pull request (15 minutos)

Lo más grave está en el código: `receive` se ejecuta antes que `remove`. Cuando el origen rechaza, el destino ya tiene 11 unidades de más, y la promesa "todas o ninguna" se rompe. La segunda prueba no lo ve, porque solo mira el origen. Mi comentario: "Con 11 unidades, el destino termina con 13. La prueba solo comprueba el origen. ¿Puedes comprobar los dos inventarios?" Los nombres también podrían decir la regla. Estas pruebas muestran los dos fallos que pueden impedir una transferencia:

```python
def test_a_refused_transfer_changes_neither_stock():
    source, target = cables(10), cables(2)
    with pytest.raises(InsufficientStock):
        transfer(source, target, "CAB-001", 11)
    assert source.get("CAB-001").quantity == 10
    assert target.get("CAB-001").quantity == 2


def test_an_unknown_product_in_the_target_changes_nothing():
    source, target = cables(10), Stock()
    with pytest.raises(UnknownProduct):
        transfer(source, target, "CAB-001", 3)
    assert source.get("CAB-001").quantity == 10
```

La primera falla hoy, con 13 donde espera 2. La segunda pasa hoy, pero fallaría si alguien solo cambiara el orden de las dos líneas: las unidades saldrían del origen y no llegarían a ninguna parte. Entonces sugeriría:

```python
def transfer(source, target, sku, amount):
    """Move units of one product to another stock, all of them or none."""
    target.get(sku)  # Refuse an unknown product before anything changes.
    source.remove(sku, amount)
    target.receive(sku, amount)
```

También diría lo que está bien: se recordó el caso del rechazo, y sus datos son fáciles de leer. Y ofrecería mirarlo juntos, porque es una de las primeras revisiones de esa persona.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Encuentra que una transferencia rechazada cambia el destino
- Explica por qué la cobertura total y las pruebas en verde no lo mostraron
- Escribe una prueba que falla con este código y piensa en el producto desconocido
- Deja comentarios con un hecho, su consecuencia y una sugerencia, en un tono respetuoso

## Etapa 4: Pruebas en papel (15 minutos)

Registro lo que hace hoy, y cada decisión en el código me da una pregunta: ¿qué ocurre con 0 unidades, con tres y cuatro líneas, con 10 y 11 unidades, con y sin `urgent`? El caso menos visible junta dos de ellos: una línea con 0 unidades no cuenta para el límite de tres.

```python
import pytest

ONE, TWO, THREE, FOUR = ("CAB-001", 1), ("CAB-002", 2), ("CAB-003", 3), ("CAB-004", 4)
EMPTY = ("CAB-009", 0)


@pytest.mark.parametrize(("items", "expected"), [
    pytest.param([], "", id="nothing"),
    pytest.param([ONE], "001:1;", id="one line"),
    pytest.param([EMPTY, TWO], "002:2;", id="zero is left out"),
    pytest.param([ONE, TWO, THREE], "001:1;002:2;003:3;", id="three lines"),
    pytest.param([ONE, TWO, THREE, FOUR], "4 lines|001:1;002:2;003:3;004:4;", id="four lines"),
    pytest.param([ONE, TWO, THREE, EMPTY], "001:1;002:2;003:3;", id="zero is not counted"),
])
def test_text_of_the_list(items, expected):
    assert pick_text(items) == expected


@pytest.mark.parametrize(("quantity", "urgent", "expected"), [
    (10, 1, "001:10;"),
    (11, 1, "001:11!;"),
    (11, 0, "001:11;"),
])
def test_mark_of_large_urgent_lines(quantity, urgent, expected):
    assert pick_text([("CAB-001", quantity)], urgent) == expected


def test_products_with_the_same_number_look_the_same():
    assert pick_text([("CAB-001", 1), ("MOU-001", 1)]) == "001:1;001:1;"
```

La última prueba registra algo extraño: la lista no distingue un cable de un ratón con el mismo número. No lo corregiría ahora, porque alguien puede saber leerla. Preguntaría: ¿esto causa errores? ¿Otro programa lee este texto? ¿Por qué el total solo aparece a partir de cuatro líneas? La semana que viene, solo debe cambiar el caso de cuatro líneas. Si falla otro, cambié demasiado.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Toma los resultados esperados del código de hoy, sin corregirlos
- Cubre los dos lados de los límites: 0 unidades, tres líneas, 10 unidades
- Combina condiciones, como una línea con 0 unidades y el recuento
- Nota algo extraño y pregunta antes de cambiarlo

## Etapa 5: Una situación en el trabajo (10 minutos)

Primero la tienda, después la suite. Guardamos el archivo del viernes, damos a la tienda la lista de los 40 productos y buscamos otras tiendas con el mismo problema. Con el archivo, repito el fallo, lo reduzco a pocas filas y veo fallar una prueba antes de corregir el código.

A la dirección le diría: "La cobertura nos dice que el código se ejecutó. No nos dice que se vería un resultado equivocado. Nuestras pruebas comprobaban las filas importadas, y ninguna comparaba cuántas filas entraron con cuántas salieron." No nombro a una persona, porque la revisión y la suite también lo dejaron pasar.

Después prometo poco, con fechas. Esta semana: la prueba de regresión y una comprobación de que las filas buenas más las informadas son iguales a las filas del archivo. Este mes: en las cinco operaciones que cambian el inventario, plantamos defectos que pierden datos en silencio y vemos cuáles sobreviven. No prometería que no vuelva a ocurrir nunca, ni pediría un 100% de cobertura. En un mes, vuelvo con la lista de los supervivientes.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Atiende a los usuarios y guarda la evidencia antes de cambiar el código
- Explica el límite de la cobertura con palabras que la dirección entiende
- Busca el tipo de defecto, y no solo este
- Hace pocas promesas, con fechas y una forma de comprobarlas, y no culpa a nadie

## Etapa 6: Tus preguntas (5 minutos)

Preguntaría cuatro cosas. ¿Quién decide que una versión puede salir cuando una prueba está en rojo? ¿Qué esperan que sea distinto en la suite un año después de mi llegada, y cómo lo notarán? ¿Cuánto tiempo del equipo se va en arreglar pruebas? ¿Y qué parte del sistema no quiere tocar nadie? La última respuesta me dice dónde está el riesgo y si la gente puede hablar de él abiertamente. Si la primera respuesta es "depende del cliente", pediría el último ejemplo.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Pregunta quién decide y cómo se medirá el éxito
- Busca los riesgos y los costes de la suite actual
- Usa las respuestas para decidir y pide un ejemplo concreto

**Lección:** [Evaluar la suite con defectos plantados](../../../../modules/m07/planted-defects/README.es.md), [Pruebas que dependen del orden](../../../../modules/m07/order-dependence/README.es.md), [Lo que la cobertura no demuestra](../../../../modules/m07/what-coverage-misses/README.es.md), [Probar código heredado](../../../../modules/m08/legacy-code/README.es.md), [Revisar pruebas](../../../../modules/m08/reviewing-tests/README.es.md), [Una estrategia de pruebas por riesgo](../../../../modules/m08/risk-based-strategy/README.es.md)

## Navegación

[Guía](../../../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
