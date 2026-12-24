# Desafíos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Cómo usar.** En cada desafío escribes pruebas. El verificador exige que pasen con el código correcto y que fallen con cada defecto plantado. Detectarlos todos no demuestra que la suite esté completa.

## Junior

### 1. La lista de reposición

`challenge-junior-01` · Dificultad: fácil

Unos 20 minutos. `Stock.to_restock` responde a la primera pregunta de cada mañana: ¿qué hay que comprar? La prueba inicial solo cuenta los elementos de la respuesta.

Prueba estas reglas:

- La lista tiene el SKU de cada producto que está en su punto de reposición o por debajo.
- Un producto por encima de su punto de reposición no está en la lista.
- Los SKU vienen en orden, sea cual sea el orden en que se añadieron los productos.

Elige un producto para cada situación que puede cambiar la respuesta. Escribe una pequeña factory, para que cada prueba muestre solo los valores que le importan.

Tu trabajo va en [`practice/m11/restock-list/start`](../stockroom/practice/m11/restock-list/start). Compruébalo desde la carpeta `stockroom`:

```bash
python practice/check.py m11/restock-list
```

### 2. El texto de una etiqueta

`challenge-junior-02` · Dificultad: media

Unos 25 minutos. La función `label` no tiene documentación, así que estas son sus reglas, dadas por quienes usan las etiquetas:

- Toda etiqueta tiene el número del SKU y el nombre en mayúsculas.
- Una etiqueta de caja también tiene las unidades, siempre en la forma `x4`. Nunca tiene una marca.
- Una etiqueta de estante tiene la marca `OUT` cuando el producto no tiene unidades.
- Una etiqueta de estante tiene un asterisco cuando el producto tiene unidades y está en su punto de reposición o por debajo.
- En los demás casos, una etiqueta de estante no tiene marca.

Dos condiciones deciden el texto: el tipo de etiqueta y el estado de las existencias. Escribe primero la tabla de combinaciones, y después una prueba que las ejecute todas. `make_label` ya elige el tipo por ti.

Tu trabajo va en [`practice/m11/label-table/start`](../stockroom/practice/m11/label-table/start). Compruébalo desde la carpeta `stockroom`:

```bash
python practice/check.py m11/label-table
```

### 3. Pedidos que no tienen sentido

`challenge-junior-03` · Dificultad: media

Unos 25 minutos. `boxes_to_order` dice cuántas cajas pedir al proveedor. Antes del cálculo, rechaza peticiones que no tienen sentido:

- El objetivo debe estar por encima del punto de reposición. Si no, el error es `ValueError`, con el mensaje `target must be above the reorder point`.
- Una caja tiene al menos 1 unidad. Si no, el error es `ValueError`, con el mensaje `box must be at least 1`.
- El objetivo y la caja son números enteros. Si no, el error es `TypeError`, y el mensaje dice cuál es el campo, como en `target must be a whole number`.

La prueba inicial usa un objetivo lejos del límite y acepta cualquier `ValueError`. Prueba cada rechazo donde empieza. Para cada límite, prueba también el valor aceptado más cercano.

Tu trabajo va en [`practice/m11/impossible-orders/start`](../stockroom/practice/m11/impossible-orders/start). Compruébalo desde la carpeta `stockroom`:

```bash
python practice/check.py m11/impossible-orders
```

### 4. Archivos que no se pueden cargar

`challenge-junior-04` · Dificultad: difícil

Unos 30 minutos. Cada noche la tienda guarda sus existencias en un archivo JSON con el nombre del día, y cada mañana `storage.load` lee uno. A veces una persona edita el archivo a mano y lo estropea.

Prueba estas reglas:

- Todo archivo cuyo contenido no es una lista de productos completos da un `ValueError`.
- El mensaje tiene el nombre del archivo, porque la carpeta tiene muchos: `monday.json is not a valid stock file`.
- Una lista vacía es un archivo válido. Es un inventario sin productos.

Un archivo puede estar estropeado de más de una manera. Lee `load` y pregunta qué pasos pueden fallar: leer el texto como JSON, comprobar que es una lista y crear cada producto. Escribe los archivos en `tmp_path`.

Tu trabajo va en [`practice/m11/broken-stock-files/start`](../stockroom/practice/m11/broken-stock-files/start). Compruébalo desde la carpeta `stockroom`:

```bash
python practice/check.py m11/broken-stock-files
```

## Mid-level

### 5. Lo que responde la API

`challenge-mid-01` · Dificultad: fácil

Unos 25 minutos. Otro programa usa la API de Stockroom y confía en sus respuestas sin mirar las existencias. La prueba inicial solo comprueba el estado de una retirada aceptada.

Prueba este contrato:

- Una retirada aceptada responde 200, y el cuerpo tiene el producto como queda después de la retirada.
- Leer un SKU que no existe responde 404, y el detalle dice `KEY-001 is not in the stock`.
- La cantidad es un número entero en el JSON. Una cantidad enviada como texto, como `"3"`, responde 422, y las existencias no cambian.

La fixture `client` llama a la aplicación en el mismo proceso, sin un servidor.

Tu trabajo va en [`practice/m11/api-answers/start`](../stockroom/practice/m11/api-answers/start). Compruébalo desde la carpeta `stockroom`:

```bash
python practice/check.py m11/api-answers
```

### 6. La segunda importación

`challenge-mid-02` · Dificultad: media

Unos 30 minutos. El proveedor envía la lista completa de productos cada semana, y alguien ejecuta el comando `import` con ella. A partir de la segunda semana, la mayoría de los productos ya está en la base de datos.

Prueba qué hace entonces el comando:

- Un producto que ya existe se queda como está. Las unidades que la tienda tiene ahora valen más que las del archivo.
- Los productos nuevos se añaden, también cuando vienen después de uno que existe.
- El total en la pantalla cuenta solo los productos que se añadieron.
- Cada SKU que ya existe se informa en la salida de errores, y el código de salida es 1.

La prueba inicial cubre solo la primera importación, en una base de datos vacía. Piensa en qué debe ocurrir entre las dos importaciones para que la prueba distinga un valor antiguo de uno nuevo.

Tu trabajo va en [`practice/m11/second-import/start`](../stockroom/practice/m11/second-import/start). Compruébalo desde la carpeta `stockroom`:

```bash
python practice/check.py m11/second-import
```

### 7. Correo sin servidor

`challenge-mid-03` · Dificultad: difícil

Unos 40 minutos. `send_mail` es la única función de Stockroom que habla con la red. La prueba inicial sustituye la propia función, así que ninguna de sus líneas se ejecuta.

Prueba estas reglas sin abrir ninguna conexión:

- El mensaje pasa por el servidor indicado en la variable `STOCKROOM_MAIL_HOST`.
- La conexión tiene un tiempo límite, para que el programa nunca espere para siempre. El número exacto es un detalle.
- El mensaje tiene el destinatario, el asunto y el texto, cada uno en su lugar.

Lee `mail.py` y encuentra el último nombre del proyecto antes de la red. Sustituye ese nombre por un pequeño fake que guarde lo que recibe. Observa cómo usa el objeto el código: lo abre con `with`.

Tu trabajo va en [`practice/m11/mail-without-server/start`](../stockroom/practice/m11/mail-without-server/start). Compruébalo desde la carpeta `stockroom`:

```bash
python practice/check.py m11/mail-without-server
```

### 8. Un fake que dice la verdad

`challenge-mid-04` · Dificultad: media

Unos 35 minutos. Las pruebas de las alertas usan `FakeHistory`, porque es rápido. Nadie comprobó nunca que se comporte como `SqliteHistory`, el historial que la tienda usa de verdad. Si los dos difieren, las pruebas de las alertas están en verde sobre una situación que no existe.

El contrato de un historial es:

- Una alerta vale solo para su propio SKU.
- Una alerta vale solo para su propio día, y no para los días anteriores o posteriores.
- Una alerta nueva no borra una anterior.
- Registrar la misma alerta dos veces no cambia nada.

Escribe un solo conjunto de pruebas para el contrato y ejecútalo con los dos historiales. Si una prueba falla solo con uno de ellos, averigua cuál rompe el contrato. El fake está en el archivo de pruebas, y puedes cambiarlo. `SqliteHistory` es correcto.

Tu trabajo va en [`practice/m11/trusted-fake/start`](../stockroom/practice/m11/trusted-fake/start). Compruébalo desde la carpeta `stockroom`:

```bash
python practice/check.py m11/trusted-fake
```

## Senior

### 9. Verde aquí, rojo en una máquina limpia

`challenge-senior-01` · Dificultad: fácil

Unos 20 minutos. Un colega te envía este mensaje: "La prueba pasa en mi computadora y falla en CI. Ejecuté CI otra vez y sigue en rojo. ¿Podemos omitirla?"

Ejecútala de las dos maneras y compara los mensajes:

```bash
python -m pytest -q practice/m11/clean-machine/start
```

Aquí el verificador se comporta como CI: copia la suite a una carpeta nueva y la ejecuta allí. El archivo `supplier.csv` está junto a la prueba y va con ella.

Primero, explica la diferencia en una frase. Después corrige la prueba, para que pase en los dos lugares sin una copia del archivo en otra carpeta. Por último, haz que compruebe lo que el importador promete sobre este archivo:

- El nombre del producto llega con sus acentos.
- La línea con la cantidad errónea se informa con su número de línea y el nombre de la columna.

Tu trabajo va en [`practice/m11/clean-machine/start`](../stockroom/practice/m11/clean-machine/start). Compruébalo desde la carpeta `stockroom`:

```bash
python practice/check.py m11/clean-machine
```

### 10. Pruebas que no pueden fallar

`challenge-senior-02` · Dificultad: media

Unos 30 minutos. Esta suite llegó en un pull request. Tiene tres buenos nombres y tres pruebas en verde, y ninguna de las tres nota el defecto que su nombre promete encontrar.

Las reglas de los nombres son correctas:

- Solo los productos en su punto de reposición o por debajo necesitan reposición.
- Una retirada por encima de las existencias se rechaza, y el mensaje dice cuántas unidades hay.
- Los productos vienen en orden de SKU.

Para cada prueba, averigua por qué sigue en verde antes de cambiarla. Escribe el motivo en una frase, como un comentario para quien la escribió. Después corrige la prueba y conserva su nombre. Tú también puedes plantar cada defecto, en una copia del código o con `--show` y su nombre en el verificador.

Tu trabajo va en [`practice/m11/silent-tests/start`](../stockroom/practice/m11/silent-tests/start). Compruébalo desde la carpeta `stockroom`:

```bash
python practice/check.py m11/silent-tests
```

### 11. Dos comandos, una función

`challenge-senior-03` · Dificultad: media

Unos 45 minutos. En `cli.py`, las funciones `_receive` y `_remove` son casi iguales. El equipo quiere una sola función para las dos, porque el próximo cambio habría que hacerlo dos veces.

Este desafío también comprueba código. Tu versión es `start/code/cli.py`, y la carpeta `stockroom/stockroom` no cambia.

1. Primero escribe las pruebas que hacen segura la refactorización, en `start/test_commands.py`. Describen lo que cada comando hace hoy: el código de salida, la salida normal y la salida de errores, cuando funciona y cuando las existencias lo rechazan.
2. Después une las dos funciones en pasos pequeños. Ejecuta tu suite con tu versión después de cada uno:

```bash
python practice/check.py m11/command-refactor --run
```

El comportamiento sigue igual, y el texto `now has` aparece solo una vez en el archivo. El verificador dice `the acceptance tests fail on your code` hasta que eso sea cierto. Después planta errores comunes en este tipo de cambio.

Tu trabajo va en [`practice/m11/command-refactor/start`](../stockroom/practice/m11/command-refactor/start). Compruébalo desde la carpeta `stockroom`:

```bash
python practice/check.py m11/command-refactor
```

### 12. Muchas operaciones, una respuesta

`challenge-senior-04` · Dificultad: difícil

Unos 45 minutos. `Stock` guarda los productos en memoria, y `SqliteStock` hace lo mismo en una base de datos. Sus docstrings prometen las mismas operaciones y los mismos errores. Los ejemplos pequeños pasan, pero la tienda dice que la base de datos queda mal "después de un día con mucha gente". Nadie sabe qué situación lo causa.

No intentes adivinar la situación. Escribe una prueba que repita muchas operaciones con los dos inventarios y los compare después de cada una:

- Las operaciones son `receive` y `remove_all`, con varios productos y cantidades distintas.
- Después de cada operación, los dos inventarios tienen los mismos productos.
- Cuando uno rechaza un pedido, el otro lo rechaza con el mismo mensaje.
- Las operaciones se eligen al azar, pero cada ejecución usa las mismas.
- Cuando la prueba falla, el mensaje dice qué semilla, qué paso y qué operación.

Después pregunta si tus operaciones son bastante variadas. ¿Los inventarios llegan a quedar vacíos? ¿Llegan a ser grandes? ¿Hay pedidos con muchos productos?

Tu trabajo va en [`practice/m11/random-operations/start`](../stockroom/practice/m11/random-operations/start). Compruébalo desde la carpeta `stockroom`:

```bash
python practice/check.py m11/random-operations
```

## Navegación

[Guía](../docs/localized/README.es.md) · [Respuestas](answers/README.es.md)
