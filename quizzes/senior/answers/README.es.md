# Quiz Senior: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Pregunta 1

**Respuesta:** b) No falta ninguna línea, y falta una de las dos ramas

La condición es verdadera, así que se ejecutan todas las líneas, y la cobertura de líneas queda satisfecha. El `if` tiene una segunda salida, en la que el código se salta el bloque, y nadie la probó. Sin `--cov-branch`, el informe mostraría 100% y ocultaría esto.

**Lección:** [Cobertura de líneas y ramas](../../../modules/m07/line-and-branch-coverage/README.es.md)

## Pregunta 2

**Respuesta:** c) `return "backorder" if paid else "reject"`

En los dos casos con 11 unidades, `paid` y `backorder_allowed` tienen el mismo valor, así que el código puede mirar el equivocado y aun así acertar. Un caso con 11 unidades, `paid=True` y `backorder_allowed=False` los separa. El cambio a `<` no sobrevive, porque la suite tiene el límite de 10 unidades.

**Lección:** [Evaluar la suite con defectos plantados](../../../modules/m07/planted-defects/README.es.md), [Lo que la cobertura no demuestra](../../../modules/m07/what-coverage-misses/README.es.md), [Tablas de decisión](../../../modules/m02/decision-tables/README.es.md)

## Pregunta 3

**Respuesta:** `2`

El rechazo pasa, porque hay 10 unidades, y no cambia nada. Después salen 5 unidades, y la prueba encuentra 5 donde espera 10. Al final llegan 5 unidades, y la prueba encuentra 10 donde espera 15. El rechazo pasa en los dos órdenes, pero también comparte el inventario. Una fixture que crea un `Stock` nuevo para cada prueba corrige el archivo.

**Lección:** [Pruebas que dependen del orden](../../../modules/m07/order-dependence/README.es.md), [Aislamiento y orden de las pruebas](../../../modules/m03/isolation-and-order/README.es.md)

## Pregunta 4

**Respuesta:** d) Comparar `sorted(names_to_count(stock))` con la lista ordenada de nombres

Los nombres vienen de un conjunto, y el orden de un conjunto de textos puede cambiar entre ejecuciones. La regla no promete un orden, así que la prueba no debe exigirlo. Un `PYTHONHASHSEED` fijo hace que el resultado se repita, pero la prueba sigue exigiendo un orden que nadie prometió, y falla en cualquier computadora sin esa configuración.

**Lección:** [Pruebas inestables](../../../modules/m07/flaky-tests/README.es.md), [Comparar números y colecciones](../../../modules/m01/comparing-values/README.es.md)

## Pregunta 5

**Respuesta:** a) Probar las cantidades en la regla, conservar una prueba con proceso y comparar defectos plantados

La regla no necesita un proceso, así que sus casos pueden ejecutarse en memoria en un instante. Lo que solo existe en el proceso, el inicio del programa, necesita una prueba. Defectos plantados antes y después dan evidencia de que no se perdió ninguna protección. Con `slow`, las pruebas cuestan lo mismo, y un defecto en la regla se detecta más tarde.

**Lección:** [Suites lentas](../../../modules/m07/slow-suites/README.es.md), [Elegir el nivel de la prueba](../../../modules/m05/choosing-the-level/README.es.md)

## Pregunta 6

**Respuesta:** Verdadero

La condición se invirtió y las dos respuestas cambiaron de lugar, así que el resultado es el mismo, también en el límite: `amount > product.quantity` es falso exactamente cuando `amount <= product.quantity` es verdadero. Con `>=`, el límite se movería, y ya no sería una refactorización. Las pruebas deben seguir sin cambios y en verde.

**Lección:** [Refactorizar con pruebas](../../../modules/m08/refactoring-with-tests/README.es.md)

## Pregunta 7

**Respuesta:** `001 USB CAB. x0`

El nombre tiene 9 letras y espacios y el límite es 8, así que quedan 7, con un punto. Con `f=1`, la función escribe las unidades y nunca llega a la marca `OUT`, incluso con 0 unidades. Puede sorprender, pero la prueba lo registra como es. Corregirlo es una decisión aparte.

**Lección:** [Probar código heredado](../../../modules/m08/legacy-code/README.es.md)

## Pregunta 8

**Respuesta:** c) Averiguar el motivo: ¿la regla ya existe, o la prueba no puede fallar?

Una prueba que nunca falló no ha mostrado que pueda detectar algo. O la regla ya existe, y la prueba puede quedarse, o la prueba no comprueba lo que crees. Romper el código a propósito dice cuál de las dos. Seguir con el caso siguiente dejaría esa duda en la suite.

**Lección:** [El ciclo de TDD](../../../modules/m08/tdd-cycle/README.es.md)

## Pregunta 9

**Respuesta:** b) La importación semanal de archivos de tres proveedores puede perder una fila buena sin mensaje

Un producto que desaparece en silencio tiene un impacto alto, porque el inventario queda mal y nadie lo nota. También es probable: los archivos llegan cada semana, de varias personas. La base bloqueada también es frecuente, pero el programa se detiene y avisa, no se pierde nada, y la persona lo intenta de nuevo.

**Lección:** [Una estrategia de pruebas por riesgo](../../../modules/m08/risk-based-strategy/README.es.md)

## Pregunta 10

**Respuesta:** a) `before` es el mismo objeto que `stock`. Guarda `stock.products()` en su lugar

`before = stock` da un segundo nombre al mismo objeto. Si la retirada cambiara el inventario, los dos nombres mostrarían el cambio, y la última línea seguiría pasando. La primera pregunta de una revisión es si la prueba puede fallar. Un `match` comprobaría mejor el mensaje, pero no arreglaría la promesa del nombre.

**Lección:** [Revisar pruebas](../../../modules/m08/reviewing-tests/README.es.md), [Estado después de un fallo](../../../modules/m02/state-after-failure/README.es.md)

## Pregunta 11

**Respuesta:** `'CAB-001\r'`

Con `newline="\r\n"`, cada línea termina con dos caracteres. `read_bytes` los devuelve como están, y la división en `\n` deja el `\r` al final del SKU, así que una comparación con `CAB-001` falla. `read_text` ocultaría la diferencia, porque convierte los dos finales en `\n`.

**Lección:** [La suite en la CI](../../../modules/m08/suite-in-ci/README.es.md)

## Pregunta 12

**Respuesta:** Falso

Es una buena evidencia, pero solo para esos ocho defectos. La prueba eliminada puede haber protegido una regla que ninguno de ellos rompe. Por eso, lee también la regla que comprobaba la prueba, di qué otra prueba la comprueba y escribe ese motivo en el mensaje del commit.

**Lección:** [Mantener y eliminar pruebas](../../../modules/m08/test-maintenance/README.es.md), [Evaluar la suite con defectos plantados](../../../modules/m07/planted-defects/README.es.md)

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
