# Quiz Junior: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Pregunta 1

**Respuesta:** b) La función da el resultado esperado en los seis casos que se ejecutaron

Una prueba solo demuestra algo sobre el caso que ejecuta. Otros valores todavía pueden revelar un defecto, así que seis pruebas en verde no demuestran que `remove` esté libre de defectos. Tampoco dicen cuánto código se ejecutó, porque el resumen solo muestra qué pruebas pasaron.

**Lección:** [Por qué probar software](../../../modules/m00/why-test/README.es.md)

## Pregunta 2

**Respuesta:** d) Seguiría pasando si `remove` devolviera el producto sin cambios

`remove` devuelve un `Product`, y cualquier `Product` cuenta como verdadero en un `assert`. La prueba nunca mira la cantidad, así que también acepta 6 unidades, 0 unidades o ningún cambio. Falta el valor esperado: `assert remove(cable, 3).quantity == 7`.

**Lección:** [Ver fallar una prueba](../../../modules/m00/watching-a-test-fail/README.es.md), [assert y su informe de fallo](../../../modules/m01/assert-and-introspection/README.es.md)

## Pregunta 3

**Respuesta:** `10`

`remove` y `receive` son funciones puras de las reglas: devuelven un producto nuevo y nunca cambian el que reciben. Nadie guardó los dos resultados, así que `cable` sigue con 10 unidades. La respuesta 12 sería correcta para un `Stock`, donde cambia el propio objeto.

**Lección:** [El proyecto Stockroom](../../../modules/m00/the-stockroom-project/README.es.md)

## Pregunta 4

**Respuesta:** a) Crear el producto genera `ValueError`, y `remove` nunca se ejecuta

El SKU `CAB-1` tiene un solo dígito, así que crear el producto genera `ValueError`, y el bloque termina ahí. La regla de cero unidades nunca se comprueba, aunque el nombre de la prueba diga que sí. Crea el producto antes del `with`, deja solo `remove` dentro y añade `match`.

**Lección:** [Probar excepciones](../../../modules/m01/testing-exceptions/README.es.md)

## Pregunta 5

**Respuesta:** `2`

Tres nombres contienen `restock`, en cualquier posición: el primero, el segundo y el tercero. La parte `not above` quita el segundo. Es fácil olvidar el tercero, porque en él la palabra está al final.

**Lección:** [Elegir qué pruebas ejecutar](../../../modules/m01/selecting-tests/README.es.md)

## Pregunta 6

**Respuesta:** c) 1, porque un éxito que nadie esperaba cuenta como fallo

Con `xfail_strict = true`, una prueba que debía fallar y pasa cuenta como fallo, y un fallo da código de salida 1. Eso es útil: recuerda al equipo que debe quitar el marcador. Sin esa configuración, la ejecución mostraría `X` y terminaría con 0.

**Lección:** [Marcadores, skip y xfail](../../../modules/m01/markers-skip-xfail/README.es.md), [Leer informes y códigos de salida](../../../modules/m01/reading-reports/README.es.md)

## Pregunta 7

**Respuesta:** Falso

Ningún nombre contiene `recieve`, así que no se ejecuta ninguna prueba, y pytest termina con 5. El código 0 significa que las pruebas ejecutadas pasaron. La diferencia importa en un sistema automático: con 0, una selección con una errata parecería un éxito.

**Lección:** [Leer informes y códigos de salida](../../../modules/m01/reading-reports/README.es.md), [Elegir qué pruebas ejecutar](../../../modules/m01/selecting-tests/README.es.md)

## Pregunta 8

**Respuesta:** c) 24

Con el objetivo 24, faltan exactamente 20 unidades. Bastan cuatro cajas, y el defecto pide cinco. Con los otros objetivos, la última caja no se llena, y las dos líneas dan el mismo número. El límite es el punto en que las unidades llenan las cajas exactamente. Un valor cercano, como 22, no basta.

**Lección:** [Valores límite](../../../modules/m02/boundary-values/README.es.md)

## Pregunta 9

**Respuesta:** `reject`

El pedido pide 6 unidades y hay 5. En las filas sin existencias suficientes, el pago no importa: solo decide `backorder_allowed`, y aquí es `False`. Leer primero `paid=True` lleva a `ship`, que exige existencias suficientes.

**Lección:** [Tablas de decisión](../../../modules/m02/decision-tables/README.es.md)

## Pregunta 10

**Respuesta:** d) `Product("CAB-001", "   ", 10, 4)`

Solo el nombre puede ser inválido. En las líneas con el SKU en minúsculas o con la cantidad -1, otra regla también genera `ValueError`, así que la prueba sigue en verde sin la comprobación del nombre. `None` no es texto, por eso genera `TypeError`, y la prueba ya falla hoy.

**Lección:** [Entradas inválidas y casos negativos](../../../modules/m02/negative-cases/README.es.md)

## Pregunta 11

**Respuesta:** b) La primera prueba pasa, y la segunda falla porque encuentra 12 unidades

Con `scope="module"`, las dos pruebas comparten un `Stock`, y cada operación de un `Stock` cambia el propio objeto. La primera prueba deja 15 unidades, así que la segunda encuentra 12 donde espera 7. pytest no nota que un valor compartido cambió. Con el alcance por defecto, cada prueba recibe un inventario nuevo, y las dos pasan.

**Lección:** [Alcance de las fixtures](../../../modules/m03/fixture-scope/README.es.md), [Aislamiento y orden de las pruebas](../../../modules/m03/isolation-and-order/README.es.md)

## Pregunta 12

**Respuesta:** Verdadero

pytest ejecuta las líneas posteriores a `yield` cuando la prueba termina, haya pasado o fallado. Por eso la caja se cierra antes de que empiece la segunda prueba. El fallo solo se saltaría la limpieza si fuera la última línea de la primera prueba. La lista compartida está aquí solo para mostrar el orden. En una suite real, haría que una prueba dependiera de la otra.

**Lección:** [Preparación y limpieza con yield](../../../modules/m03/setup-and-cleanup/README.es.md)

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
