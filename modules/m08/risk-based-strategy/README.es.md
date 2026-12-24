# Una estrategia de pruebas por riesgo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decidir qué probar primero por el impacto y la probabilidad de fallo

## Prerrequisitos

[Probar código heredado](../legacy-code/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Nunca hay tiempo para probar todo, así que alguien siempre elige. Una estrategia hace visible esa elección: qué probar primero, en qué nivel y qué se deja fuera por ahora.

Elige por el riesgo. Para cada cosa que puede salir mal, haz dos preguntas:

- **Impacto.** Si ocurre, ¿qué se pierde, y alguien lo nota? Un resultado equivocado que nadie ve es peor que un programa que se detiene.
- **Probabilidad.** ¿Hay algo que lo haga probable? Busca hechos: el código cambia mucho, depende de algo externo, tiene muchas condiciones o ya falló.

Alto, medio y bajo son suficientes. Un número como 7.5 parecería exacto, pero seguiría siendo una opinión.

Empieza por lo que es alto en los dos. Cuando los dos no coinciden, mira primero el impacto: una pérdida rara de datos merece una prueba antes que un error frecuente e inofensivo. Lo que queda fuera también necesita un motivo, escrito al lado.

## Ejemplos

Una pequeña tienda ficticia empezará a usar Stockroom la semana que viene, y hay dos días para probarlo. Esto es lo que sabe el equipo, en una tabla de riesgos:

| Qué puede salir mal | Impacto | Probabilidad | Decisión |
|---|---|---|---|
| Un pedido rechazado de varios productos retira las unidades de algunos de ellos | Alto: el inventario queda mal y nadie lo nota | Media: la operación cambia varios productos y puede fallar a la mitad | Primero, prueba unitaria |
| Una alerta que falló cuenta como enviada | Alto: el comprador nunca se entera | Alta: el servidor de correo se detuvo dos veces el mes pasado | Primero, prueba unitaria con una función fake de correo |
| Un nombre largo en la etiqueta se corta una letra antes | Bajo: la gente todavía lo entiende | Media: los nombres vienen de varias personas | Después |
| El texto de ayuda de un comando tiene un error de escritura | Bajo | Baja | Sin prueba. Alguien lo lee una vez antes del primer día |

Antes de escribir una prueba para la primera línea, pregunta si la suite ya la protege. Un defecto plantado responde:

## Resultados esperados

```text
$ python practice/check.py tests/test_stock.py --show remove-all-changes-before-failing
.......FFF.                                                              [100%]
=================================== FAILURES ===================================
______ test_failed_remove_all_changes_nothing[amounts0-InsufficientStock] ______
suite/test_stock.py:60: in test_failed_remove_all_changes_nothing
    assert quantities(stock) == {"CAB-001": 10, "MOU-001": 3}
E   AssertionError: assert {'CAB-001': 9, 'MOU-001': 3} == {'CAB-001': 10, 'MOU-001': 3}
E     
E     Omitting 1 identical items, use -vv to show
E     Differing items:
E     {'CAB-001': 9} != {'CAB-001': 10}
E     Use -v to get more diff
_______ test_failed_remove_all_changes_nothing[amounts1-UnknownProduct] ________
suite/test_stock.py:60: in test_failed_remove_all_changes_nothing
    assert quantities(stock) == {"CAB-001": 10, "MOU-001": 3}
E   AssertionError: assert {'CAB-001': 9, 'MOU-001': 3} == {'CAB-001': 10, 'MOU-001': 3}
E     
E     Omitting 1 identical items, use -vv to show
E     Differing items:
E     {'CAB-001': 9} != {'CAB-001': 10}
E     Use -v to get more diff
_________ test_failed_remove_all_changes_nothing[amounts2-ValueError] __________
suite/test_stock.py:60: in test_failed_remove_all_changes_nothing
    assert quantities(stock) == {"CAB-001": 10, "MOU-001": 3}
E   AssertionError: assert {'CAB-001': 9, 'MOU-001': 3} == {'CAB-001': 10, 'MOU-001': 3}
E     
E     Omitting 1 identical items, use -vv to show
E     Differing items:
E     {'CAB-001': 9} != {'CAB-001': 10}
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED suite/test_stock.py::test_failed_remove_all_changes_nothing[amounts0-InsufficientStock]
FAILED suite/test_stock.py::test_failed_remove_all_changes_nothing[amounts1-UnknownProduct]
FAILED suite/test_stock.py::test_failed_remove_all_changes_nothing[amounts2-ValueError]
3 failed, 8 passed in 0.03s
```

`Stock` está protegido: tres casos notan el defecto. Los dos días se aprovechan mejor en otra línea. Pero la respuesta vale solo para `Stock`. `SqliteStock` hace la misma operación con otro código, así que necesita la misma pregunta.

La tabla no es una demostración. Es una decisión que otras personas pueden leer y corregir. Si alguien sabe que una etiqueta equivocada hizo salir un producto equivocado el mes pasado, la tercera línea sube.

## Errores comunes

Probar primero lo que es fácil de probar. Dar "alto" a todas las líneas: entonces la tabla no elige nada. Decidir la probabilidad por una impresión cuando el historial del proyecto tiene los hechos. Hacer la tabla una vez y no volver a abrirla: un proveedor nuevo o un defecto nuevo la cambian.

## Seguridad

Una lista de riesgos muestra dónde es débil un sistema. Guárdala donde el equipo pueda leerla, y no la publiques si el sistema es real. En un ejemplo público, usa datos ficticios.

## Actividad guiada

La tienda también te dio estos hechos:

1. **Importación de CSV.** El proveedor cambió el archivo tres veces este año. Una fila leída de forma equivocada cambia la cantidad de un producto, y nadie lo comprueba después.
2. **Etiquetas.** El código no cambia desde hace años. Cuando una etiqueta está mal, la persona que está en el estante lo ve.
3. **Retiradas por la API.** Otro programa la llama. Si aceptara más unidades de las que hay, se confirmarían pedidos que no se pueden enviar. El código es corto y rara vez cambia.
4. **Alerta diaria.** Cuando falla, solo el log lo dice. El servidor de correo se detuvo dos veces el mes pasado.
5. **Orden de la lista.** Los productos salen en orden de SKU. Si el orden cambiara, la gente tardaría más en encontrar uno.

Haz una tabla con impacto, probabilidad y decisión para los cinco. Tienes tiempo para probar dos de ellos. Di cuáles dos, en qué nivel, y por qué cada uno de los otros puede esperar.

Después pregunta si el proyecto ya protege una parte de la alerta:

```bash
python practice/check.py tests/test_alerts.py --show alert-recorded-before-sending
```

¿El resultado cambia tu plan? Compara con la [respuesta](../answers/README.es.md#una-estrategia-de-pruebas-por-riesgo).

## Resumen

Pregunta qué se pierde y qué lo hace probable. Prueba primero donde los dos son altos, comprueba qué está ya protegido y escribe por qué el resto puede esperar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Probar código heredado](../legacy-code/README.es.md) · [Siguiente: Revisar pruebas](../reviewing-tests/README.es.md)
