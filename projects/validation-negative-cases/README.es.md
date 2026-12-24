# Validation & Negative Cases

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Cubrir la validación de productos con particiones, límites y casos negativos

## Nivel

Junior. Reserva de 1 a 3 horas.

## Prerrequisitos

Las lecciones de M02 hasta [Entradas inválidas y casos negativos](../../modules/m02/negative-cases/README.es.md). Este proyecto usa juntas [Particiones de equivalencia](../../modules/m02/equivalence-partitions/README.es.md), [Valores límite](../../modules/m02/boundary-values/README.es.md) y [Pruebas parametrizadas](../../modules/m02/parametrization/README.es.md). El entorno está activo y la terminal está en la carpeta `stockroom`.

## Escenario

Stockroom tendrá pronto un formulario en el que los proveedores registran sus propios productos. Hasta ahora solo lo hacían dos personas del equipo, que se sabían las reglas de memoria. Los proveedores no. Dejarán campos vacíos, copiarán un SKU con un espacio al final y escribirán "diez" en la cantidad.

`Product` es la única puerta: lo que acepta va al inventario. Quien escribe el formulario también depende de sus errores, porque el formulario muestra el mensaje de un `ValueError` junto al campo. Un `TypeError` tiene otro significado: el propio formulario envió un valor del tipo equivocado, y quien lo programa debe corregirlo.

Estas son las reglas de los cuatro campos:

| Campo | Se acepta | Se rechaza con |
|---|---|---|
| `sku` | Tres letras mayúsculas de la A a la Z, un guion y tres dígitos del 0 al 9, sin nada antes ni después | `ValueError`: `sku must look like ABC-123` |
| `name` | Cualquier texto que tenga algo además de espacios | `ValueError`: `name must not be empty` |
| `quantity` | Números enteros desde 0 | `ValueError`: `quantity must be at least 0` |
| `reorder_point` | Números enteros desde 0 | `ValueError`: `reorder_point must be at least 0` |

Un valor del tipo equivocado se rechaza con `TypeError`. El mensaje es el nombre del campo y `must be text` (debe ser texto) o `must be a whole number` (debe ser un número entero). `True` y `False` no son números para Stockroom, aunque Python los trata como 1 y 0.

## Requisitos

1. Antes del código, divide los valores posibles de cada campo en grupos: los aceptados y cada tipo de rechazado. Anota un ejemplo de cada grupo.
2. Cada caso rechazado tiene un solo campo inválido. Los otros tres son válidos.
3. Cada caso rechazado comprueba el tipo del error y la parte del mensaje que dice el campo y la regla.
4. Cada límite de la tabla tiene un caso a cada lado. Esto incluye el número de letras y de dígitos del SKU.
5. Cada campo tiene al menos un caso aceptado junto a su límite, como el menor número válido.
6. Los casos con el mismo tipo de comprobación están parametrizados, y cada uno tiene un ID en palabras.
7. La suite pasa con el código original y detecta los nueve defectos plantados.
8. Cambias solo los archivos de `practice/m09/validation-negative-cases/start`.

## Cómo empezar

La carpeta tiene un archivo que parece completo. Cubre cuatro productos rechazados y uno válido:

```python
# practice/m09/validation-negative-cases/start/test_product_form.py
import pytest

from stockroom.rules import Product


@pytest.mark.parametrize(("sku", "name", "quantity", "reorder_point"), [
    ("CAB001", "USB cable", 10, 4),
    ("", "", 10, 4),
    ("cab-001", "USB cable", -5, -4),
    ("CAB-001", None, "10", 4),
])
def test_bad_products_are_refused(sku, name, quantity, reorder_point):
    with pytest.raises(Exception):
        Product(sku, name, quantity, reorder_point)


def test_good_product():
    assert Product("CAB-001", "USB cable", 10, 4)
```

1. Ejecuta el verificador, como en la sección siguiente. El archivo deja pasar casi todos los defectos.
2. Para cada fila de la tabla, anota cuántos valores inválidos tiene y qué comprobación de `Product` es la primera que la detiene. Las comprobaciones están en `stockroom/rules.py`, en el método `__post_init__`, que Python llama al crear un producto.
3. La última fila tiene dos problemas, un nombre ausente y una cantidad en texto. Planta el defecto que quita la comprobación del nombre. La suite sigue pasando. ¿Qué error detiene ahora este producto?

```bash
python practice/check.py m09/validation-negative-cases --show m09-name-of-any-type
```

4. Escribe una función pequeña que cree un producto válido y reciba solo el campo que cambia. Con ella, cada caso muestra un valor.
5. Reescribe el archivo campo por campo. Empieza por el SKU, que tiene más grupos.

## Comprueba tu trabajo

```bash
python practice/check.py m09/validation-negative-cases
```

Para cada `MISSED`, lee la descripción y busca el grupo de valores que cambia. Después pregúntate por qué tus casos no lo notaron: ¿falta el grupo, hay un segundo problema en el mismo caso, o la prueba acepta cualquier error?

El verificador no puede ver si:

- falta un grupo de valores rechazados que no tiene defecto plantado, como un SKU con dos letras;
- los ID dicen por qué se rechaza el valor;
- hay diez casos para un grupo y ninguno para otro.

Lee los nombres de tus casos sin mirar los valores y compáralos con la tabla de reglas. Después compara con la [solución](solution/README.es.md).

## Rúbrica

| Criterio | Por mejorar | Bien | Excelente |
|---|---|---|---|
| Grupos | Valores inválidos elegidos al azar | Cada regla de la tabla tiene un grupo rechazado | Los grupos están anotados, y cada caso dice a cuál representa |
| Un problema a la vez | Algún caso tiene dos campos inválidos | Todos los demás campos son válidos | La forma de la prueba impide un segundo problema, porque recibe un solo campo |
| Errores | `Exception`, o un tipo sin mensaje | Tipo y mensaje en todos los casos | Un fallo muestra enseguida qué campo y qué regla |
| Vecinos aceptados | Solo un producto común | Están el menor número válido y el formato del SKU | Cada grupo rechazado tiene un vecino aceptado que solo difiere en lo que dice la regla |
| Economía | El mismo caso escrito varias veces | Casos parametrizados con ID | Cada tabla tiene un tipo de comprobación, y no hay `if` en la prueba |

## Extensiones

1. El formulario envía un producto con el SKU en minúsculas y cantidad -1. ¿Qué error debe esperar la prueba? Escribe una prueba que no prometa más de lo que prometen las reglas.
2. La regla habla de dígitos del 0 al 9. Otros sistemas de escritura tienen sus propios dígitos, y Python los conoce. Escribe un caso para un SKU con dígitos de otro sistema. ¿Qué cambio pequeño en el código notaría solo este caso?
3. Después de la lección [Archivos temporales con tmp_path](../../modules/m03/tmp-path/README.es.md): `load`, en `stockroom/storage.py`, lee productos de un archivo que alguien puede haber editado. Prueba que un producto guardado con cantidad negativa también se rechaza. ¿Cuántos de tus casos debes repetir allí?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
