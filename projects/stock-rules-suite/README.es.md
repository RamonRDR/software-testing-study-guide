# Stock Rules Suite

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir la suite de pruebas de las reglas de inventario y detectar todos los defectos plantados

## Nivel

Junior. Reserva de 1 a 2 horas.

## Prerrequisitos

[Valores límite](../../modules/m02/boundary-values/README.es.md) y las lecciones de M01, sobre todo [Preparar, actuar, verificar](../../modules/m01/arrange-act-assert/README.es.md), [Nombres que explican el comportamiento](../../modules/m01/test-names/README.es.md) y [Probar excepciones](../../modules/m01/testing-exceptions/README.es.md). El entorno está activo y la terminal está en la carpeta `stockroom`.

## Escenario

La semana que viene, una persona del equipo cambiará `stockroom/rules.py` para admitir un nuevo tipo de producto. Todas las pantallas y comandos de Stockroom usan las funciones `receive`, `remove` y `needs_restock` de ese archivo. Si una de ellas empieza a dar una respuesta equivocada, el comprador hace el pedido demasiado tarde, o se le prometen a un cliente unidades que no existen.

El equipo quiere una red de protección antes del cambio: una suite de pruebas que falle cuando se rompa una de estas reglas, y cuyo informe diga cuál fue. Alguien la empezó con tres pruebas y después pasó a otra tarea. Tú la vas a terminar.

El equipo acordó estas reglas:

- `receive` suma unidades a un producto. La cantidad es de al menos 1.
- `remove` retira unidades de un producto. La cantidad es de al menos 1 y nunca mayor que las existencias.
- `needs_restock` dice que sí cuando el producto está en su punto de reposición o por debajo.
- Una cantidad menor que 1 genera `ValueError`. Una cantidad mayor que las existencias genera `InsufficientStock`.
- Tanto `receive` como `remove` devuelven un producto en el que solo cambia la cantidad.

## Requisitos

1. Antes del código, escribe una lista de casos. Cada línea tiene la regla, la entrada y el resultado esperado.
2. Cada regla tiene al menos un caso común, lejos de los límites.
3. Cada límite tiene sus dos vecinos: el último valor de un lado y el primero del otro.
4. Cada rechazo comprueba el tipo del error y el mensaje.
5. Cada prueba llama a una regla y tiene un nombre que dice la regla y el resultado esperado.
6. Los valores esperados están escritos completos, sin repetir el cálculo del código.
7. La suite pasa con el código original y detecta los diez defectos plantados.
8. Cambias solo los archivos de `practice/m09/stock-rules-suite/start`.

## Cómo empezar

Este es el archivo que recibiste:

```python
# practice/m09/stock-rules-suite/start/test_stock_rules.py
from stockroom.rules import Product, needs_restock, receive, remove


def test_receive():
    product = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(product, 5).quantity > 10


def test_remove():
    product = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(product, 5).quantity == 5


def test_restock():
    assert needs_restock(Product("MOU-001", "Mouse", quantity=0, reorder_point=5))
```

1. Ejecútalo y mira cómo pasan las tres pruebas:

```bash
python practice/check.py m09/stock-rules-suite --run
```

2. Lee las tres pruebas y pregúntate qué respuesta equivocada aceptaría cada una. Por ejemplo, ¿qué resultados distintos de 15 pasan en la primera?
3. Lee las funciones en `stockroom/rules.py`, pero toma los resultados esperados de las reglas de arriba. El código te muestra dónde están las comparaciones. No puede decirte si son correctas.
4. Escribe la lista de casos en papel o en un archivo de texto. Para `remove`, empieza por los dos límites y elige después un caso común.
5. Escribe un grupo de pruebas, para una función. Ejecútalo y pasa a la función siguiente.

Puedes repartir las pruebas en varios archivos. Sus nombres empiezan por `test_`.

## Comprueba tu trabajo

```bash
python practice/check.py m09/stock-rules-suite
```

El verificador ejecuta tu suite con el código correcto y después con diez copias, cada una con un defecto plantado. Cuando una línea diga `MISSED`, lee la descripción, encuentra la regla que rompe y busca ese caso en tu lista. Si el caso no está, la lista estaba incompleta. Si está, la prueba no comprueba lo que pensabas.

El verificador no puede ver si:

- los nombres ayudan a quien lee solo el informe de un fallo;
- una prueba comprueba dos reglas y oculta la segunda cuando falla la primera;
- los demás campos del producto quedan iguales. Ninguno de los diez defectos los toca, pero la última regla habla de ellos.

Para juzgar esto, abre la rúbrica. Después compara con la [solución](solution/README.es.md).

## Rúbrica

| Criterio | Por mejorar | Bien | Excelente |
|---|---|---|---|
| Elección de los casos | Valores elegidos sin motivo, o varios lejos de cualquier límite | Dos vecinos para cada límite y un caso común para cada función | La lista de casos explica por qué está cada valor, y ningún caso repite otro |
| Nombres | El nombre dice solo la función, como `test_remove` | El nombre dice la regla y el resultado | Los nombres, leídos en orden, sirven como descripción de las reglas |
| Forma de las pruebas | Preparación, acción y comprobación están mezcladas, o una prueba cubre varias reglas | Una acción en cada prueba, con la comprobación al final | La entrada que importa se ve en la prueba, sin buscarla en otro lugar |
| Rechazos | Se acepta cualquier excepción | Se comprueban el tipo y el mensaje | En el archivo queda claro qué rechazo pertenece a qué límite |
| Resultados completos | Solo se comprueba una parte del resultado, como en `> 10` | Se comprueba la cantidad exacta | Una prueba para cada operación compara el producto entero |

## Extensiones

1. Después de la lección [Pruebas parametrizadas](../../modules/m02/parametrization/README.es.md), escribe los casos del punto de reposición como una sola prueba parametrizada. ¿Qué otras pruebas vale la pena juntar, y cuáles quedan mejor separadas?
2. Planta un defecto que el verificador no tiene. Copia el proyecto, cambia en la copia la última línea de `receive` para que también ponga el punto de reposición en 0, y ejecuta allí tu suite. ¿Lo nota?
3. Después de la lección [Invariantes y razonamiento por propiedades](../../modules/m02/invariants-and-properties/README.es.md), escribe la propiedad "retirar lo que se acaba de recibir devuelve el mismo producto" y compruébala con muchos casos. ¿Cuáles de los diez defectos no puede encontrar nunca esta propiedad?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
