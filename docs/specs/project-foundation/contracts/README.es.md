# Contratos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Ninguna integración está activa.

## Manifiesto del currículo

El [manifiesto](../../../../curriculum/manifest.json) es el inventario planificado, verificado con su [esquema](../../../../schemas/curriculum-manifest.schema.json).

- Los ID de las entradas siguen `mNN.semantic-slug` y no cambian con los títulos ni las traducciones.
- El orden es el de navegación. Los prerrequisitos solo apuntan a módulos y entradas anteriores, así que los ciclos son imposibles.
- Los títulos y objetivos existen en `en`, `pt-BR` y `es`, con el mismo número de objetivos.
- Una ruta planificada todavía no puede existir. Una entrada publicada necesita sus tres archivos, y una lección publicada también necesita la estructura fija de secciones.

## Referencia

Doce categorías con 100 entradas en total. El [validador](../../../../scripts/reference.py) comprueba cada página publicada:

- Las entradas tienen los mismos cuatro campos, en este orden: finalidad, firma, ejemplo y lección.
- El título de una entrada es el nombre que se consulta. El código de un título es el mismo en los tres idiomas.
- Todo ejemplo es un fragmento de un archivo de la carpeta `stockroom`, o un comando con su salida real. Las últimas secciones ejecutan los ejemplos y llevan a la guía.
- La lección es una lección publicada de esta guía, en el mismo idioma.

## Stockroom

[Stockroom](../../../../stockroom/stockroom/rules.py) 0.4.0 tiene estos módulos:

- `rules`: `Product`, `receive`, `remove` y `needs_restock`. Devuelven un producto nuevo y nunca cambian el original.
- `stock`: `Stock` guarda varios productos y cambia en el propio objeto. `remove_all` retira unidades de todos los productos pedidos o de ninguno.
- `orders`: `decide_order` devuelve `"ship"`, `"hold"`, `"backorder"` o `"reject"`.
- `forecast`: `days_left` devuelve cuántos días duran las existencias.
- `storage`: `save` y `load` guardan un inventario en un archivo JSON.
- `importer`: `read_products` devuelve las filas buenas de un archivo CSV y un problema por cada fila mala.
- `database`: `SqliteStock` tiene las operaciones y los errores de `Stock`, y `SqliteHistory` recuerda las alertas. Quien llama abre y cierra la conexión.
- `alerts`: `notify` recibe todo lo que necesita. `daily_alert` encuentra por su cuenta el comprador, la función de correo y la fecha.
- `mail`: `send_mail` necesita `STOCKROOM_MAIL_HOST`. Ninguna lección ni prueba llama a un servidor real.
- `references`: `new_reference` depende de la fecha y del azar, y los dos se pueden pasar como parámetro.
- `cli`: `main` devuelve 0, o 1 cuando el inventario rechaza el comando. `argparse` termina con 2 cuando el uso es incorrecto.
- `api`: `create_app` responde 404 para un SKU desconocido, 409 si no hay existencias suficientes y 422 para datos inválidos. Es el único módulo que necesita FastAPI.
- `purchasing`: `boxes_to_order` devuelve las cajas enteras que llevan un producto hasta la cantidad deseada.
- `labels`: `label` conserva los casos raros de un sistema antiguo. Sus pruebas los registran.

Los tipos inválidos generan `TypeError`, los valores inválidos generan `ValueError`, retirar más que las existencias genera `InsufficientStock`, y un SKU que no está en el inventario genera `UnknownProduct`. Los próximos sprints amplían este contrato por versión.

## Lecciones y práctica

M00 define el formato de las lecciones de los demás módulos. El [validador](../../../../scripts/lesson_code.py) y la [prueba de las lecciones](../../../../runtime_tests/test_lessons.py) lo comprueban.

- Los bloques de código son iguales en los tres idiomas.
- Un bloque que empieza con `# practice/...`, `# tests/...` o `# pyproject.toml` es copia exacta de ese archivo en la carpeta `stockroom`.
- Un bloque que empieza con `# from` y una ruta muestra un fragmento de ese archivo.
- Un bloque de texto que empieza con `$ python` muestra un comando y su salida real, y un bloque `pycon` es una sesión real de Python. CI ejecuta los dos. La comparación ignora los tiempos, el ancho de las líneas de separación y las líneas que solo subrayan código con `^`, porque cambian con el sistema y con la versión de corrección de Python 3.12.
- Los comandos se ejecutan en la carpeta `stockroom`.
- Las respuestas de un módulo están en `modules/mNN/answers`, con un título por lección.

Un ejercicio está en `stockroom/practice/mNN/slug`, con `start` y `solution`. Sus defectos plantados vienen del [catálogo común](../../../../stockroom/practice/defects.json) o del `defects.json` del módulo: cada uno reemplaza un fragmento que aparece exactamente una vez en un archivo de Stockroom. El ejercicio con `anyOrder` también debe pasar de la última prueba a la primera. El [verificador](../../../../stockroom/practice/check.py) exige una suite que pase con el código correcto, sin pruebas omitidas, y que falle con cada defecto.

## Proyectos

Cada proyecto tiene una página en `projects/slug` y una página de solución separada en `projects/slug/solution`. El [validador](../../../../scripts/projects.py) comprueba las diez secciones de la página, la rúbrica, los enlaces entre enunciado y solución y el código, como en las lecciones. Los archivos de práctica están en `stockroom/practice/m09/slug`.

Dos opciones del verificador sirven a los proyectos:

- `code`: la persona también cambia un módulo de Stockroom, en `start/code`. Las pruebas fijas de `acceptance` y su propia suite deben pasar con ese código. Los defectos plantados siempre usan el código original.
- `hashSeeds`: la suite también debe pasar una vez con cada uno de estos valores de `PYTHONHASHSEED`, que cambian el orden de los conjuntos.

## Evaluaciones

Los archivos JSON de [assessments](../../../../assessments/quizzes.json) son la fuente de los 36 quizzes, 12 desafíos, 24 preguntas y 3 simulacros de entrevista. El [script](../../../../scripts/assessments.py) comprueba cantidades, niveles, IDs, idiomas y enlaces a lecciones, y escribe las páginas en `quizzes`, `challenges` e `interviews`. La CI falla cuando una página difiere de los datos.

- Los ID como `quiz-junior-01` nunca cambian. La seniority, la dificultad y las lecciones son campos separados.
- Un quiz tiene una opción por letra, un valor verdadero o falso, o una línea de texto exacto. Un quiz con código también tiene una comprobación: la CI la ejecuta y compara la salida.
- Las respuestas están siempre en una página separada, enlazada desde el enunciado: la respuesta con su motivo, la solución con su explicación o la respuesta modelo con su rúbrica.

## Learning Hub

Un sitio usa un único commit aprobado, con un lock que guarda él mismo. El [contrato](../../../../integration/contract.json) lista los archivos de datos y las rutas congeladas, la [página de entrega](../../../learning-hub/handoff.es.md) tiene las reglas, y el [consumidor de referencia](../../../../scripts/consumer.py) las aplica. La CI comprueba que rechaza cada caso inválido.
