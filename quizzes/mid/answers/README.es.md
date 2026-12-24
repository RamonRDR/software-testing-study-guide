# Quiz Mid-level: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Pregunta 1

**Respuesta:** `0 0`

Nadie configuró `history.was_sent`, así que devuelve otro `Mock`, que cuenta como verdadero. Para la función, la alerta ya se envió, y no sale nada. La respuesta `1 1` exige `history.was_sent.return_value = False`.

**Lección:** [Objetos mock y verificación de llamadas](../../../modules/m04/mock-objects/README.es.md)

## Pregunta 2

**Respuesta:** a) Un spy, porque anota las llamadas y la prueba lee las notas

`send` anota cómo la llamaron, y la prueba mira las notas después: eso es un spy. Un mock respondería él mismo a la pregunta, con una comprobación como `assert_called_once_with`. Un stub solo le daría al código una respuesta fija, y nadie miraría sus llamadas.

**Lección:** [Tipos de dobles](../../../modules/m04/kinds-of-doubles/README.es.md)

## Pregunta 3

**Respuesta:** d) `"stockroom.cli.read_products"`

La línea `from ... import` creó un segundo nombre en `cli.py`, y es ahí donde `_import` busca la función. Un patch en `stockroom.importer`, donde se escribió la función, cambia solo el primer nombre, y el comando seguiría leyendo el archivo.

**Lección:** [Dónde aplicar el patch y autospec](../../../modules/m04/where-to-patch/README.es.md)

## Pregunta 4

**Respuesta:** Verdadero

La prueba elige las dos cosas que cambian: la fecha y la semilla. Dos objetos `random.Random(7)` parten del mismo punto y dan el mismo primer número. Con un solo objeto para las dos llamadas sería distinto, porque la segunda llamada tomaría el número siguiente.

**Lección:** [Controlar el tiempo y la aleatoriedad](../../../modules/m04/controlling-time/README.es.md)

## Pregunta 5

**Respuesta:** b) Recibir unidades y después leerlas con una segunda conexión al archivo

Sin el bloque `with`, nadie guarda el cambio. La conexión que lo hizo todavía lo ve, así que una prueba que lee con la misma conexión pasa. Solo otra conexión al mismo archivo ve lo que de verdad se guardó. La regla en sí es correcta, así que más casos de `rules.receive` no ayudan.

**Lección:** [Elegir el nivel de la prueba](../../../modules/m05/choosing-the-level/README.es.md), [Una base SQLite aislada](../../../modules/m05/sqlite-isolation/README.es.md)

## Pregunta 6

**Respuesta:** `10`

El cable pasa de 10 a 6, y entonces se rechaza la retirada del ratón, porque solo quedan 3 unidades. El error sale del bloque `with`, y el rollback deshace el cambio del cable. La respuesta 6 sería correcta sin la transacción.

**Lección:** [Transacciones y restricciones](../../../modules/m05/transactions-and-constraints/README.es.md)

## Pregunta 7

**Respuesta:** a) El valor de retorno 1, el mensaje en `err` y nada en `out`

`main` captura `InsufficientStock`, imprime el mensaje en `sys.stderr` y devuelve 1. La salida queda vacía, así que un script que la guarda no mezcla un error con datos. El código 2 es de `argparse`, para un comando mal usado, y este comando está bien escrito.

**Lección:** [Probar una línea de comandos](../../../modules/m05/command-line-tests/README.es.md)

## Pregunta 8

**Respuesta:** c) Dos productos y dos problemas

La cantidad `three` no es un número entero, y el segundo `CAB-001` es un SKU repetido: dos problemas. El primer cable y el teclado son buenos, porque 0 unidades es una cantidad válida. La función solo genera `ValueError` cuando las columnas del archivo están mal.

**Lección:** [Archivos e importación de CSV](../../../modules/m05/files-and-csv/README.es.md)

## Pregunta 9

**Respuesta:** `422`

La petición tiene dos problemas: el SKU no existe, y la cantidad no es válida. FastAPI comprueba los datos antes de ejecutar nuestra función, así que nadie busca el SKU, y la respuesta no es 404. Para probar el 404, envía una cantidad válida: una sola cosa inválida cada vez.

**Lección:** [Probar una API pequeña](../../../modules/m05/api-tests/README.es.md)

## Pregunta 10

**Respuesta:** d) En la primera excepción: un `TypeError`, porque faltan campos

El texto es un JSON válido y es una lista, así que las primeras líneas funcionan. `Product(**item)` falla con `TypeError`, porque faltan el nombre y los dos números. El código captura ese error y lo explica con `from error`. La última excepción dice lo que informó el programa, y el origen está encima.

**Lección:** [Leer un traceback](../../../modules/m06/reading-tracebacks/README.es.md)

## Pregunta 11

**Respuesta:** a) Porque Git cambia los archivos en cada paso, y un commit antiguo no tendría la prueba

Git cambia los archivos de la carpeta por los del commit que está comprobando. Si la prueba estuviera en un commit reciente, no existiría en los más antiguos, y allí el comando fallaría por el motivo equivocado. Git deja en su sitio un archivo que no está en ningún commit.

**Lección:** [Encontrar el commit con git bisect](../../../modules/m06/bisecting-history/README.es.md)

## Pregunta 12

**Respuesta:** Falso

El ratón va primero y su retirada se rechaza enseguida, así que la versión antigua ni toca el cable, y la prueba pasa con el defecto. El cable debe ir primero: sus unidades salen, y después se rechaza la retirada del ratón. Ver fallar la prueba antes de la corrección habría mostrado el error.

**Lección:** [Pruebas de regresión](../../../modules/m06/regression-tests/README.es.md), [Reducir el caso que falla](../../../modules/m06/reducing-the-case/README.es.md)

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
