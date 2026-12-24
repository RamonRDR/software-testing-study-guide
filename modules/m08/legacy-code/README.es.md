# Probar código heredado

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Registrar el comportamiento actual con pruebas de caracterización antes de cambiar código sin pruebas

## Prerrequisitos

[Refactorizar con pruebas](../refactoring-with-tests/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

El código heredado es código que la gente usa y que no tiene pruebas que lo protejan. Muchas veces nadie recuerda por qué hace lo que hace. Para cambiarlo con seguridad necesitas pruebas, pero no hay una regla escrita de la que tomar el resultado esperado.

En esta situación, pregúntale al código. Una prueba de caracterización registra lo que el código hace hoy, bien o mal:

1. Llama al código con una entrada que te interese y compara el resultado con algo claramente equivocado, como `"?"`.
2. Ejecuta la prueba. El fallo muestra el resultado real.
3. Copia ese resultado en la prueba y dale un nombre que describa lo que viste.

Es lo contrario del consejo de siempre, que es tomar el resultado esperado de la regla. El objetivo también es otro. La prueba no dice que el resultado sea correcto. Te avisa cuando un cambio lo altera.

Elige las entradas leyendo el código. Cada `if` y cada parámetro es una pregunta.

## Ejemplos

En la lección anterior, protegimos solo las marcas de las etiquetas de estante antes de cambiar `label`. ¿Qué hace con un nombre de más de 20 caracteres? Pregunta:

```python
# practice/m08/legacy-code/example/test_1_question.py
from stockroom.labels import label
from stockroom.rules import Product


def test_what_happens_to_a_long_name():
    keyboard = Product("KEY-001", "Mechanical keyboard full size", quantity=10, reorder_point=2)
    assert label(keyboard) == "?"
```

Después de leer la respuesta, la prueba se convierte en un registro:

```python
# from practice/m08/legacy-code/example/test_2_record.py
def test_a_long_name_is_cut_and_ends_with_a_period():
    keyboard = Product("KEY-001", "Mechanical keyboard full size", quantity=10, reorder_point=2)
    assert label(keyboard) == "001 MECHANICAL KEYBOARD."
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m08/legacy-code/example/test_1_question.py
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________ test_what_happens_to_a_long_name _______________________
practice/m08/legacy-code/example/test_1_question.py:8: in test_what_happens_to_a_long_name
    assert label(keyboard) == "?"
E   AssertionError: assert '001 MECHANICAL KEYBOARD.' == '?'
E     
E     - ?
E     + 001 MECHANICAL KEYBOARD.
=========================== short test summary info ============================
FAILED practice/m08/legacy-code/example/test_1_question.py::test_what_happens_to_a_long_name
1 failed in 0.02s
```

El producto es un "Mechanical keyboard full size", y la etiqueta dice `MECHANICAL KEYBOARD.`, con un punto al final. El nombre se cortó, pero parece completo. ¿Es un defecto? Todavía no lo sabes. Alguien puede tener una impresora que solo acepta 20 caracteres. Regístralo, pregunta a quienes usan las etiquetas y cámbialo después, si están de acuerdo.

```text
$ python -m pytest -q practice/m08/legacy-code/example/test_2_record.py
.                                                                        [100%]
1 passed in 0.01s
```

Si alguien cambia el corte sin darse cuenta, esta prueba falla y muestra el texto antiguo y el nuevo.

## Errores comunes

Corregir un resultado extraño al mismo tiempo que lo registras: entonces ninguna prueba muestra qué cambió para quienes lo usan. Escribir el resultado que crees correcto, en lugar del real. Registrar cientos de salidas sin mirarlas: nadie sabrá cuáles importan. Llamar a la prueba `test_label_3`: el nombre debe decir qué hace el código.

## Seguridad

Antes de llamar a un código desconocido, léelo y busca qué toca: archivos, una base de datos, mensajes. Reemplaza esas partes o usa una carpeta temporal. Una pregunta al código no debe enviar un correo de verdad.

## Actividad guiada

Registra el comportamiento de `label` antes de que alguien la cambie. Esta suite tiene una sola prueba:

```python
# practice/m08/legacy-code/start/test_label_today.py
from stockroom.labels import label
from stockroom.rules import Product


def product(name="USB cable", quantity=10):
    return Product("CAB-001", name, quantity=quantity, reorder_point=4)


def test_shelf_label():
    assert label(product()) == "001 USB CABLE"
```

```bash
python practice/check.py m08/legacy-code
```

Pregúntale al código sobre estos puntos, uno por uno, y convierte cada respuesta en una prueba:

1. Un nombre con exactamente tantos caracteres como el ancho `w`. Puedes elegir un `w` pequeño en lugar de un nombre largo.
2. Una etiqueta de caja, con `f=1`. ¿Muestra que quedan pocas unidades?
3. Espacios antes y después del nombre.

El proyecto tiene sus propias pruebas en `tests/test_labels.py`. No las abras todavía. Cuando tus pruebas encuentren todos los defectos del verificador, compáralas con las del proyecto: ¿qué registran ellas que las tuyas no? Después mira la [respuesta](../answers/README.es.md#probar-código-heredado).

## Resumen

Cuando no hay una regla escrita, pregúntale al código y registra la respuesta. Primero protege lo que hace hoy, después decide qué debe cambiar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Refactorizar con pruebas](../refactoring-with-tests/README.es.md) · [Siguiente: Una estrategia de pruebas por riesgo](../risk-based-strategy/README.es.md)
