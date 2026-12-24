# Preguntas de entrevista técnica: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Otras respuestas pueden ser igual de buenas. Usa la rúbrica para valorar lo que tiene la tuya.

## Junior

### Pregunta 1

¿Cuándo no vale la pena escribir una prueba automatizada?

Pregunto qué pasaría si el código se rompiera y con qué frecuencia lo ejecutará alguien. Una prueba cuesta tiempo: hay que escribirla, leerla y cambiarla. Vale la pena cuando el código se queda, cambia o puede fallar sin que nadie lo note. Por ejemplo, la regla de que un producto necesita reponerse al llegar a su punto de reposición merece una prueba: un signo equivocado ocultaría un producto, y nadie lo vería. Un script que ejecuto una vez para renombrar diez archivos no la necesita, porque miro los diez nombres después. Tampoco probaría que Python sabe sumar dos números, porque ese código no es nuestro. Cuando decido no escribir una prueba, digo cómo comprobé el resultado, para que la decisión sea visible.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Cita un coste de las pruebas, además del beneficio
- Decide por la consecuencia de un defecto y por quién lo notaría
- Da un ejemplo que merece una prueba y uno que no
- Dice cómo comprobar el resultado cuando no hay prueba

**Lección:** [Por qué probar software](../../../modules/m00/why-test/README.es.md)

### Pregunta 2

¿Qué hace que una prueba sea fácil de entender cuando falla?

Cuando una prueba falla, leo primero el nombre, después el mensaje y, por último, el código. Por eso el nombre debe decir la situación y el resultado esperado, como `test_product_at_the_reorder_point_needs_restock`. El nombre `test_restock_2` me obligaría a abrir el archivo. Dentro, separo tres partes con líneas en blanco: preparar los datos, hacer una acción, comprobar el resultado. Con una acción por prueba, un fallo señala una regla. En el `assert`, comparo el valor real con el esperado, para que pytest muestre los dos. `assert product.quantity == 7` me cuenta que recibí 6, pero `assert ok` solo me cuenta que algo era falso. También dejo en la prueba los números que explican el resultado, y quito los demás.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Quiere un nombre con la situación y el resultado esperado
- Separa preparación, acción y comprobación, con una sola acción
- Explica por qué la comparación debe estar en el `assert`
- Compara un ejemplo bueno con uno malo

**Lección:** [Preparar, actuar, verificar](../../../modules/m01/arrange-act-assert/README.es.md), [Nombres que explican el comportamiento](../../../modules/m01/test-names/README.es.md)

### Pregunta 3

¿Cómo eliges entre una comparación exacta, una aproximada y una sin orden en una prueba?

Empiezo por lo que promete la regla. Casi siempre la respuesta es exacta, y `==` es correcto: 10 unidades menos 3 son 7, y no casi 7. En un número con fracción, un cálculo correcto puede variar en los últimos dígitos, porque la computadora guarda una aproximación. Ahí uso `pytest.approx`, por ejemplo cuando 10 unidades, a 3 por día, duran `pytest.approx(3.3333333)` días. En una colección, pregunto si el orden forma parte de la regla. La lista de productos viene en orden de SKU, así que comparo listas. Si nadie prometió un orden, ordeno los dos lados antes de comparar. Evito una comparación más floja que la regla. Comprobar solo la longitud de una lista pasaría con los productos equivocados, y nadie volvería a mirar.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Decide por lo que promete la regla, y no por lo que hace pasar la prueba
- Explica por qué los números con fracción necesitan una tolerancia
- Pregunta si el orden de una colección forma parte de la regla
- Advierte de una comparación demasiado floja, con un ejemplo

**Lección:** [Comparar números y colecciones](../../../modules/m01/comparing-values/README.es.md)

### Pregunta 4

La regla es: "Los pedidos de 20 unidades o más tienen envío gratis." ¿Cómo eliges los casos de prueba?

Primero divido las entradas en grupos que deben comportarse igual: pedidos que pagan, pedidos con envío gratis y cantidades sin sentido, como 0. Un caso de cada grupo es un comienzo. Después miro los límites, porque es ahí donde la gente escribe `>` en lugar de `>=`. Entonces pruebo 19, que paga, y 20, que no paga. Con números enteros, esos dos vecinos muestran un error en cualquier dirección. En el otro límite, pruebo 1, el pedido más pequeño, y 0, que debe rechazarse. La regla no dice qué pasa con 0, así que pregunto a quien decide, en lugar de ejecutar el código y copiar su respuesta. No añadiría 25, 30 y 40, porque repiten el mismo grupo y detectarían los mismos defectos que 20.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Nombra los grupos, incluido el de las cantidades no válidas
- Prueba 19 y 20 y dice qué error detectan
- Nota que la regla no cubre 0 y pregunta a quien decide
- Deja fuera casos repetidos y dice por qué

**Lección:** [De la regla a los casos de prueba](../../../modules/m02/from-rule-to-cases/README.es.md), [Particiones de equivalencia](../../../modules/m02/equivalence-partitions/README.es.md), [Valores límite](../../../modules/m02/boundary-values/README.es.md)

### Pregunta 5

¿Cuándo usas una prueba parametrizada y cuándo escribes pruebas separadas?

Parametrizo cuando los pasos son los mismos y solo cambian los valores. Por ejemplo, las cantidades 0 y -1 deben rechazarse con el mismo error, así que basta una función con dos casos. Cada caso se ejecuta solo y tiene su propio ID, así que un fallo me dice qué valor se rompió. Un bucle dentro de una prueba se detendría en el primer fallo y ocultaría los demás. Escribo pruebas separadas cuando los pasos o el motivo son distintos. Retirar unidades y rechazar un pedido son dos reglas, y cada una merece un nombre. Una señal de alerta es un `if` dentro de la prueba parametrizada, como "si debe fallar, usa `pytest.raises`". Entonces hay dos pruebas en una función, y quien lee debe averiguar qué camino sigue cada caso. Yo la dividiría.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Parametriza cuando solo cambian los valores
- Explica la ventaja sobre un bucle: cada caso se ejecuta e informa solo
- Separa las pruebas de reglas distintas
- Reconoce la lógica dentro de la prueba como una alerta

**Lección:** [Pruebas parametrizadas](../../../modules/m02/parametrization/README.es.md)

### Pregunta 6

¿Qué es una propiedad en las pruebas, y qué añade a las pruebas con ejemplos fijos?

Una propiedad es algo que es verdad para toda entrada válida, y no solo para un ejemplo. En un inventario, recibir unas unidades y después retirar las mismas devuelve el mismo producto. No necesito escribir la cantidad esperada de cada caso, así que un bucle puede probar cientos de cantidades iniciales y de retiradas, incluso algunas que yo no habría elegido. Eso es lo que añade: muchas entradas a un coste bajo. Tiene límites. Si `receive` y `remove` no hicieran nada, esa propiedad seguiría siendo cierta, así que también conservo algunos ejemplos con resultado exacto, como 10 más 5 da 15. Cuando una propiedad falla, el mensaje debe mostrar la entrada, o no puedo repetir el fallo. Y no copio la fórmula del código en la prueba, porque los dos tendrían el mismo error.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Define una propiedad como algo cierto para toda entrada válida
- Da una propiedad concreta de una regla real
- Cita un defecto que la propiedad no detectaría, o conserva ejemplos exactos
- Dice que la entrada que falló debe quedar visible

**Lección:** [Invariantes y razonamiento por propiedades](../../../modules/m02/invariants-and-properties/README.es.md)

### Pregunta 7

¿Cuándo preparas los datos de prueba con una fixture y cuándo con una función común?

Uso una fixture cuando varias pruebas necesitan el mismo punto de partida, o cuando algo necesita limpieza al final, como una conexión con la base. La prueba la pide por su nombre, y pytest da una nueva a cada prueba. Uso una función común, una fábrica de datos, cuando cada prueba necesita una pequeña variación. Por ejemplo, `make_product(quantity=4, reorder_point=4)` tiene valores por defecto para el SKU y el nombre, y muestra solo los dos números que explican el resultado. Con una fixture fija, esos números estarían en otro lugar, y quien lee tendría que buscarlos. Si el resultado depende de un valor, lo escribo en la prueba, aunque sea igual al valor por defecto. Las dos trabajan juntas: una fixture puede abrir la conexión, y la fábrica puede crear los productos de cada prueba.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Usa una fixture para un punto de partida común o para la limpieza
- Usa una función cuando cada prueba necesita una variación
- Mantiene en la prueba los valores que explican el resultado
- Da un ejemplo de cada una

**Lección:** [Tu primera fixture](../../../modules/m03/first-fixture/README.es.md), [Fábricas de datos](../../../modules/m03/data-factories/README.es.md)

### Pregunta 8

¿Cómo pruebas una función que escribe un archivo?

Nunca dejo que la prueba escriba en un lugar fijo, porque podría reemplazar un archivo real y dejar datos para la siguiente ejecución. Con la fixture `tmp_path`, pytest da a cada prueba una carpeta nueva y vacía. Para eso, la función debe aceptar la ruta como argumento. Si no la acepta, cambiaría eso primero. Después compruebo lo que necesita el usuario. En una función `save(stock, path)`, guardo un inventario, cargo el archivo otra vez y comparo los productos. Uso un nombre con acento, porque la codificación es un error común. Esa prueba puede ocultar un problema si `save` y `load` tienen el mismo error, así que otra prueba lee el texto del archivo y busca ese nombre. También guardo dos veces en la misma ruta, para comprobar que el segundo archivo reemplaza al primero.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Usa una carpeta nueva por prueba y dice qué causaría un lugar fijo
- Pide una ruta que se pueda pasar
- Comprueba el contenido, y no solo que el archivo existe
- Cita un caso fácil de olvidar, como los acentos o guardar dos veces

**Lección:** [Archivos temporales con tmp_path](../../../modules/m03/tmp-path/README.es.md)

## Mid-level

### Pregunta 9

¿Qué es la inyección de dependencias, y cómo ayuda a las pruebas? ¿Tiene un coste?

Es cuando una función recibe lo que necesita en lugar de buscarlo. En Python, puede ser un simple parámetro. Por ejemplo, `notify(stock, send, history, today)` recibe la función que envía el mensaje y la fecha. Una prueba pasa una función que guarda en una lista y una fecha fija, y no necesita servidor de correo ni patch. En el programa, una función corta lee la configuración y pasa las reales. Eso separa la decisión, que tiene muchos casos, de la comunicación, que tiene pocos. El coste es una lista de parámetros más larga y una función más que leer. Por eso inyecto lo que es lento, cambia solo o tiene un efecto externo, como el correo, el reloj y la red. No inyectaría la regla que compara dos números: la prueba puede usar la real.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- La explica como recibir en lugar de buscar, sin necesitar una biblioteca
- Muestra con un ejemplo qué pasa la prueba
- Cita un coste
- Elige qué inyectar con un criterio

**Lección:** [Dependencias como parámetros](../../../modules/m04/dependencies-as-parameters/README.es.md)

### Pregunta 10

¿Cuándo prefieres un fake escrito a mano a un mock?

Prefiero un fake cuando la prueba necesita memoria: lo que una llamada guarda, otra debe encontrarlo. La regla "una alerta al día para cada producto" es un buen ejemplo. La prueba llama a `notify` dos veces el mismo día y espera un mensaje, y después una vez al día siguiente y espera otro. Un historial fake, con un conjunto de pares de producto y día, hace esto en pocas líneas, y la prueba comprueba resultados. Con un mock, tendría que programar cada respuesta, y la prueba repetiría lo que yo creo sobre el código. Prefiero un mock cuando la propia llamada es el contrato, por ejemplo que el mensaje salió exactamente una vez con este asunto, o para causar un error con `side_effect`. El riesgo de un fake es volverse distinto del real, así que ejecuto las mismas pruebas de contrato en los dos.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Elige un fake cuando las llamadas dependen unas de otras
- Da un caso en que un mock es la mejor elección
- Explica cómo un mock puede repetir la implementación
- Cita el riesgo del fake y una protección contra él

**Lección:** [Fakes escritos a mano](../../../modules/m04/hand-written-fakes/README.es.md), [Objetos mock y verificación de llamadas](../../../modules/m04/mock-objects/README.es.md)

### Pregunta 11

Alguien reorganizó un módulo sin cambiar lo que hace, y fallaron 40 pruebas. ¿Qué te dice esto, y qué haces?

Sugiere que las pruebas conocen cómo funciona el código, y no solo lo que promete. Primero compruebo la afirmación, porque el cambio puede haber roto algo: comparo algunos resultados visibles de antes y después. Si son iguales, leo algunos fallos. En general dicen cosas como "se esperaba una llamada a `_load`", que es un paso interno. No arreglaría 40 mocks uno por uno, porque el próximo cambio los rompería otra vez. Escribiría pocas pruebas en torno al comportamiento, como "después de este pedido, quedan 7 unidades", con las reglas reales y dobles solo en la frontera: correo, red, reloj. Después planto algunos defectos, veo que las pruebas nuevas los detectan y elimino las antiguas. Lo haría en un cambio separado de la reorganización, para que cada uno sea fácil de revisar.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Comprueba primero que el comportamiento de verdad no cambió
- Identifica pruebas atadas a la implementación
- Propone pruebas del comportamiento visible, con dobles solo en la frontera
- Tiene una forma de mostrar que no se pierde protección

**Lección:** [Cuando hay demasiados mocks](../../../modules/m04/too-many-mocks/README.es.md)

### Pregunta 12

Tus pruebas rápidas usan una base de datos fake. ¿Cómo sabes que el fake se comporta como la real?

No me fío: lo compruebo con pruebas de contrato. Un contrato es lo que el resto del código espera del almacenamiento: qué métodos existen, qué devuelven y qué errores generan. Escribo esas pruebas una vez y las ejecuto en los dos, con una fixture parametrizada que crea el fake o el almacenamiento real en SQLite. Por ejemplo, añadir el mismo SKU dos veces debe generar `ValueError`, y un SKU desconocido debe generar `UnknownProduct`. Si el fake aceptara el SKU repetido, un defecto quedaría sin encontrar en todas las pruebas rápidas y solo le aparecería al usuario. El contrato solo cubre lo que escribí en él. Por eso, cuando un defecto se escapa por una diferencia, añado ese caso al contrato. Lo que solo tiene la base, como guardar en un archivo y las restricciones, necesita sus propias pruebas de integración.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Describe un conjunto de pruebas que se ejecuta en las dos implementaciones
- Incluye los errores en el contrato, y no solo los buenos resultados
- Da una diferencia concreta y su consecuencia
- Dice qué no cubre el contrato

**Lección:** [Contratos entre capas](../../../modules/m05/contract-between-layers/README.es.md)

### Pregunta 13

¿Cómo repartes las pruebas de una funcionalidad nueva entre unitarias y de integración?

Escribo qué temo, y cada temor muestra su nivel. Imagina una ruta nueva de la API que retira unidades. La regla tiene muchos casos: 0 unidades, 1, todas las existencias, una unidad de más. Se ejecutan en memoria como pruebas unitarias, rápidas y con un fallo que señala una línea. La ruta tiene otro riesgo: la traducción. ¿Un rechazo se convierte en 409 y un producto desconocido en 404? Basta una prueba de integración para cada respuesta, sin repetir todas las cantidades. Un tercer riesgo es que el cambio no se guarde, y ahí uso un archivo de base real. Termino con muchas pruebas unitarias y pocas de integración, pero el número es un resultado, y no una meta. Si la regla fuera trivial y las consultas difíciles, tendría más pruebas de integración que unitarias.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Parte de los riesgos, y no de una proporción fija
- Pone los muchos casos de la regla en el nivel unitario
- Cita un riesgo que solo una prueba de integración puede ver
- Evita repetir los mismos casos en dos niveles

**Lección:** [Elegir el nivel de la prueba](../../../modules/m05/choosing-the-level/README.es.md), [Probar una API pequeña](../../../modules/m05/api-tests/README.es.md)

### Pregunta 14

¿Qué hace fiable una prueba de integración?

Es fiable cuando solo un cambio en el código puede cambiar su resultado. Entonces busco todo lo demás que podría hacerlo. Los datos compartidos van primero: cada prueba recibe su propia base en una carpeta temporal, con pocas filas conocidas, y el orden deja de importar. Después el reloj: paso una fecha fija, porque una prueba que pregunta la fecha de hoy dos veces puede fallar a medianoche. Después la red: cambio la llamada a otra computadora por una función que controlo. Las conexiones deben cerrarse al final, también cuando la prueba falla, o Windows no deja borrar el archivo. Si una prueba sigue siendo lenta, la marco, para dejarla fuera mientras programo, pero se ejecuta antes de cada entrega. Para comprobar todo esto, ejecuto las pruebas en orden inverso y una de ellas sola.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Cita al menos dos fuentes de variación: datos, reloj, red
- Dice cómo controlar cada una
- Cierra los recursos, también después de un fallo
- Comprueba la independencia cambiando el orden o ejecutando una sola

**Lección:** [Pruebas de integración rápidas y fiables](../../../modules/m05/reliable-integration/README.es.md), [Una base SQLite aislada](../../../modules/m05/sqlite-isolation/README.es.md)

### Pregunta 15

Un usuario informa: "A veces el inventario queda mal después de una importación." ¿Qué haces antes de cambiar código?

Convierto el informe en pasos que fallan siempre. Pregunto tres cosas: qué entró, con el archivo exacto; qué salió, con el número equivocado; y qué debería haber salido. "A veces" significa que falta alguna entrada en el informe, así que comparo un archivo que funcionó con uno que no. Quizá solo uno de ellos tiene un SKU repetido o vino de otro programa. También leo el log de ese día. Después importo el archivo real en una base nueva. Cuando falla, lo reduzco: quito la mitad de las filas y ejecuto otra vez, hasta que quedan dos o tres filas, todas necesarias. Ese caso pequeño se convierte en la prueba de regresión. Si no puedo reproducirlo, lo digo y añado un registro de log que ayudaría la próxima vez. No adivino una corrección.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Pide la entrada exacta, el resultado y el resultado esperado
- Trata el "a veces" como una entrada que falta y busca la diferencia
- Reduce el caso hasta que cada parte sea necesaria
- Dice qué hacer cuando el defecto no se puede reproducir

**Lección:** [Reproducir un defecto](../../../modules/m06/reproducing-a-defect/README.es.md), [Reducir el caso que falla](../../../modules/m06/reducing-the-case/README.es.md)

### Pregunta 16

¿Deben las pruebas comprobar los mensajes de log?

Solo algunos. La mayoría de los registros son notas para quien investiga, y una prueba de su texto fallaría con cada cambio de redacción. Pruebo un registro cuando alguien depende de él, sobre todo cuando es la única señal de un problema. En nuestro servicio de alertas, `notify` devuelve una lista vacía cuando no hay nada que enviar y también cuando el servidor de correo rechaza el mensaje. Solo el log muestra la diferencia, y el equipo lo vigila. Entonces pruebo que una entrega fallida escribe un registro de nivel `ERROR` con el SKU. Uso `caplog` y compruebo el nivel y la parte importante, no la frase completa. También compruebo que un día normal no escribe errores, porque una alarma que siempre suena se ignora. Si muchas pruebas necesitan el log para saber qué pasó, quizá la función debería devolver más información.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Prueba solo los registros de los que alguien depende
- Da un caso en que el log es la única señal
- Comprueba el nivel y la parte importante, no la frase entera
- Cita el coste de probar todos los mensajes

**Lección:** [Logs y salida capturada](../../../modules/m06/logs-and-captured-output/README.es.md)

## Senior

### Pregunta 17

Quien dirige el equipo quiere bloquear todo cambio con menos del 90% de cobertura. ¿Qué respondes?

Primero preguntaría qué problema queremos resolver, probablemente defectos que llegan a los usuarios. La cobertura ayuda en una dirección: una línea que ninguna prueba ejecutó seguro que no está protegida. Lo contrario no es cierto. Puedo mostrarlo con un ejemplo pequeño: una prueba que llama a `days_left(cable, 5)` y no comprueba nada da cobertura total y sigue pasando si el resultado está mal. Con un límite fijo, la gente bajo presión escribe justo pruebas así. Entonces propondría otra cosa. Mostrar la cobertura de las líneas cambiadas en cada revisión y pedir un motivo cuando falta una rama importante. En las reglas que cuestan dinero cuando fallan, plantar algunos defectos al mes y ver cuáles sobreviven. Si quien dirige el equipo aún quiere un número, aceptaría la regla de que la cobertura no baje, y evaluaría después de tres meses si se escaparon menos defectos.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Pregunta por el objetivo detrás del número
- Explica qué demuestran y qué no una cobertura baja y una alta
- Prevé cómo un límite fijo cambia lo que hace la gente
- Ofrece una alternativa que se pueda medir

**Lección:** [Cobertura de líneas y ramas](../../../modules/m07/line-and-branch-coverage/README.es.md), [Lo que la cobertura no demuestra](../../../modules/m07/what-coverage-misses/README.es.md)

### Pregunta 18

En tu equipo nuevo, la gente ejecuta la CI otra vez hasta que queda en verde. ¿Cómo cambias esto?

El hábito existe porque funciona a corto plazo, así que mostraría el coste antes de pedir disciplina. Durante dos semanas, anotamos cada fallo que desapareció con otra ejecución: qué prueba, qué mensaje. En general, unas pocas pruebas causan la mayoría. Tomaría la peor y buscaría la causa junto con el equipo: reloj, azar, orden de un conjunto, estado compartido, tiempo límite corto. Por ejemplo, si el mensaje muestra dos fechas, pasamos una fecha fija y buscamos un fallo que se repita. A veces la causa es un defecto real del programa, y ese ejemplo convence más que cualquier regla. Una prueba que no podemos arreglar esta semana sale de la ejecución obligatoria, con responsable y fecha, para que el rojo vuelva a significar algo. Entonces el acuerdo es simple: ejecutar otra vez se permite, pero solo con el registro de la causa o una tarea para encontrarla.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Reúne evidencia de qué pruebas son inestables
- Busca la causa de cada una, con un ejemplo de cómo confirmarla
- Considera que el defecto puede estar en el propio programa
- Trata el hábito del equipo, y no solo las pruebas

**Lección:** [Pruebas inestables](../../../modules/m07/flaky-tests/README.es.md)

### Pregunta 19

Heredas una suite de 800 pruebas en verde. ¿Cómo averiguas si es buena?

El número 800 dice poco, así que hago tres preguntas y respondo a cada una con algo que ejecuté. Primero, ¿qué detecta? Elijo las cinco reglas más importantes, planto uno o dos defectos pequeños en cada una, como `<` en lugar de `<=`, y cuento los supervivientes. También leo los últimos diez defectos que llegaron a los usuarios y pregunto por qué ninguna prueba los vio. Segundo, ¿cuánto cuesta? Mido las pruebas más lentas y miro los últimos cambios: si cambió una regla y tuvieron que cambiar 30 pruebas, eso es un coste. Tercero, ¿la gente se fía? La ejecuto en orden inverso y miro cuántas veces falló la CI sin un defecto. El resultado no es una nota. Es una lista corta de decisiones, por ejemplo: reforzar las reglas de descuento, juntar las pruebas repetidas del importador y arreglar primero dos pruebas inestables.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Mide qué defectos detecta la suite, plantados o reales
- Mira el coste en tiempo y en mantenimiento
- Mira la confianza: orden, pruebas inestables, fallos sin defecto
- Termina con decisiones, y no con un solo número

**Lección:** [Evaluar la salud de una suite](../../../modules/m07/suite-health/README.es.md), [Evaluar la suite con defectos plantados](../../../modules/m07/planted-defects/README.es.md)

### Pregunta 20

Debes cambiar una función de 300 líneas que no tiene pruebas, y nadie recuerda por qué funciona así. ¿Cómo procedes?

No empiezo por limpiarla. Primero pregunto qué debe cambiar exactamente, para proteger esa parte y no las 300 líneas. Después registro lo que hace hoy, con pruebas de caracterización: la llamo con una entrada, comparo con algo absurdo, como `"?"`, y copio la respuesta real en la prueba. Elijo las entradas leyendo cada `if`, y la cobertura de ramas me muestra los caminos que faltan. Si la función escribe en una base o envía correo, busco antes el menor cambio que me permita pasar eso como parámetro. Algunas respuestas parecerán equivocadas. Las anoto y pregunto, pero no las corrijo en el mismo paso, porque alguien puede depender de ellas. Con las pruebas en verde, hago cambios pequeños en la estructura, las ejecuto después de cada uno y solo entonces añado el comportamiento nuevo, en su propio commit, con su propia prueba.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Limita la protección a la parte que cambiará
- Registra el comportamiento actual antes de cualquier cambio
- No corrige en silencio un comportamiento extraño
- Separa el cambio de estructura del comportamiento nuevo

**Lección:** [Probar código heredado](../../../modules/m08/legacy-code/README.es.md), [Refactorizar con pruebas](../../../modules/m08/refactoring-with-tests/README.es.md)

### Pregunta 21

Un producto no tiene pruebas automatizadas y entra en uso en dos semanas. ¿Por dónde empiezas?

Empiezo con una hora con las personas que conocen el producto, y no con el código. Juntos hacemos una lista de lo que puede salir mal y damos a cada línea dos valores, alto, medio o bajo: el impacto y la probabilidad, con un hecho detrás. En una tienda, "un pedido se cobra dos veces" tiene un impacto alto, y el código del pago cambió la semana pasada. "La página de ayuda tiene un logotipo antiguo" puede esperar. Para las cinco primeras líneas, elijo la prueba más barata que vería el problema: una unitaria para un cálculo, una de integración para datos que deben guardarse. También quiero una prueba que recorra el camino más importante de principio a fin, y la suite en la CI desde el primer día. Lo que queda fuera se escribe con un motivo, para que la decisión sea del equipo. No prometería un número de cobertura en dos semanas.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Ordena el trabajo por impacto y probabilidad, con base en hechos
- Incluye a las personas que conocen el negocio
- Elige el nivel de cada prueba por su riesgo
- Escribe lo que queda fuera, y por qué

**Lección:** [Una estrategia de pruebas por riesgo](../../../modules/m08/risk-based-strategy/README.es.md)

### Pregunta 22

¿Usas el desarrollo guiado por pruebas? ¿Cuándo ayuda y cuándo no?

Lo uso cuando puedo decir el próximo resultado antes de escribir el código. Una regla de descuento es ideal: 9 unidades dan 0 por ciento, 10 dan 5. Escribo un caso, lo veo fallar por el motivo que espero, escribo el código más simple y limpio el código mientras las pruebas están en verde. Me ayuda de dos formas. El paso rojo demuestra que la prueba puede fallar, y los pasos pequeños muestran pronto un caso que falta, como lo que ocurre con exactamente 50 unidades. También funciona bien para un defecto, porque la prueba viene del informe. Ayuda menos cuando estoy explorando, por ejemplo con una biblioteca que no conozco. Entonces experimento en un script pequeño, lo tiro y empiezo de nuevo con una prueba. No se lo exijo a todos. Lo que pido es que cada cambio llegue con una prueba que alguien vio fallar.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Describe los tres pasos y la finalidad del rojo
- Da una situación en que ayuda
- Da una situación en que ayuda menos, y qué hacer entonces
- Muestra criterio, en lugar de una regla fija para todos

**Lección:** [El ciclo de TDD](../../../modules/m08/tdd-cycle/README.es.md)

### Pregunta 23

¿Qué ejecutas en cada pull request y qué ejecutas con menos frecuencia?

En cada pull request ejecuto lo que puede decir "no unas esto" con rapidez y fiabilidad: las pruebas unitarias, las de integración con una base local y los sistemas operativos que admitimos. Pongo primero las rápidas y quiero una respuesta en unos diez minutos, porque después la gente deja de esperar. Todo en esa ejecución debe ser repetible. Una prueba que llama a un servicio en internet no cabe aquí, porque su fallo no dice nada sobre el cambio. Con menos frecuencia, por ejemplo cada noche, ejecuto lo que es lento o depende de otros: defectos plantados por una herramienta, la suite en orden inverso, una llamada real al proveedor. Alguien debe leer el resultado de esas ejecuciones, o no sirven para nada. Si una ejecución nocturna detecta dos veces un defecto en la misma área, busco una prueba más rápida que lo detecte en el pull request.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Da un criterio: rápido, fiable y ligado al cambio
- Deja fuera de la ejecución obligatoria lo que depende de otros sistemas
- Da ejemplos para la ejecución menos frecuente y dice quién lee el resultado
- Considera el tiempo que la gente espera

**Lección:** [La suite en la CI](../../../modules/m08/suite-in-ci/README.es.md), [Pruebas de integración rápidas y fiables](../../../modules/m05/reliable-integration/README.es.md)

### Pregunta 24

¿Cuándo eliminas una prueba, y cómo defiendes esa decisión?

Elimino una prueba en dos casos: la regla que comprueba ya no existe, u otra prueba detecta todos los defectos que ella detecta. Una prueba en rojo no es un motivo. Si la regla cambió a propósito, actualizo la prueba, y si no sé por qué falla, investigo primero. Por ejemplo, una suite tenía una prueba que recibía 5 unidades y otra que recibía 6. Es el mismo tipo de entrada, así que conservé la más clara. Una prueba con 1 unidad se quedaría, porque es un límite. Para defender la decisión, digo cuál es la regla y qué prueba todavía la protege. Planto algunos defectos antes y después y muestro que se detectan los mismos. Eso solo es evidencia para esos defectos, así que leo también la regla. El motivo va en el mensaje del commit, donde la próxima persona lo buscará.

**Rúbrica.** Da a cada línea 0 (ausente), 1 (en parte) o 2 (clara, con un motivo o un ejemplo).

- Cita motivos válidos: la regla ya no existe o la protección se repite
- Rechaza eliminar una prueba solo porque está en rojo
- Muestra evidencia de que la protección sigue, y su límite
- Registra el motivo para la próxima persona

**Lección:** [Mantener y eliminar pruebas](../../../modules/m08/test-maintenance/README.es.md)

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Volver a las preguntas](../README.es.md)
