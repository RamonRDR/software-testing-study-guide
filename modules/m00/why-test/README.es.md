# Por qué probar software

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar qué demuestra una prueba automatizada, qué no puede demostrar y cuándo conviene escribirla

## Prerrequisitos

Ninguno para leer esta lección. Los ejemplos suponen que puedes leer una función en Python.

## Conceptos

Una prueba automatizada es un código que ejecuta otro código con entradas que tú elegiste y compara el resultado con el que esperas. Si son distintos, la prueba falla y dice dónde.

Una prueba que pasa demuestra algo pequeño y útil: con estas entradas, en este entorno, el código dio el resultado esperado ahora. No demuestra que otras entradas funcionen, que el resultado esperado sea lo que el negocio necesita, ni que no haya defectos.

Conviene escribir una prueba cuando un error costaría más que ella:

- el código toma una decisión, como un límite o una condición;
- el código cambia a menudo, o varias personas lo modifican;
- ya apareció un defecto ahí y no puede volver.

Rara vez conviene para un script que ejecutas una sola vez, o para comprobar lo que el propio Python ya garantiza.

## Ejemplos

Stockroom es el inventario ficticio de esta guía. Una de sus reglas dice que un producto necesita reposición cuando la cantidad está en el punto de reposición o por debajo. En el código, eso es `product.quantity <= product.reorder_point`. Dos pruebas para esa regla:

```python
# practice/m00/why-test/example/test_restock.py
from stockroom.rules import Product, needs_restock


def test_below_the_reorder_point():
    cable = Product("CAB-001", "USB cable", quantity=3, reorder_point=4)
    assert needs_restock(cable) is True


def test_at_the_reorder_point():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True
```

Ahora supón que alguien escribe `<` en lugar de `<=`. Con 3 unidades, las dos versiones responden que el producto necesita reposición, así que la primera prueba sigue pasando. Con 4 unidades, solo la versión correcta lo responde, así que la segunda prueba falla. Una regla, dos pruebas, y solo una de ellas encuentra ese defecto.

## Resultados esperados

Con la regla correcta, las dos pruebas pasan. Ejecutarás este comando después de preparar el entorno en la próxima lección:

```text
$ python -m pytest -q practice/m00/why-test/example
..                                                                       [100%]
2 passed in 0.02s
```

Dos pruebas que pasan dicen que la regla se cumple para 3 y para 4 unidades. No dicen nada sobre 5 unidades: una regla que siempre pidiera reposición también pasaría aquí.

## Errores comunes

Contar pruebas en lugar de preguntar qué defecto encontraría cada una. Leer una suite que pasa como demostración de que no hay defectos. Copiar en la prueba el resultado del código: si el código está mal, la prueba solo confirma el error. Toma el resultado esperado de la regla.

## Seguridad

Una prueba ejecuta código de verdad. Una prueba que borra archivos o llama a un servicio lo hace realmente. Aquí las reglas solo calculan, y los datos son ficticios.

## Actividad guiada

Para cada caso, decide si escribirías una prueba automatizada y qué defecto encontraría:

1. Una función que aplica un descuento solo a pedidos por encima de cierto valor.
2. Un script que renombra doce fotos y se borrará hoy.
3. Un informe que mostró el total equivocado el mes pasado y fue corregido.
4. Comprobar que `len([1, 2])` devuelve 2.

Después compara con la [respuesta](../answers/README.es.md#por-qué-probar-software).

## Resumen

Una prueba muestra que las entradas elegidas dan el resultado esperado. Escríbela donde un error es probable o caro, y ten siempre claro qué defecto encontraría.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Entorno virtual y dependencias fijadas](../python-environment/README.es.md)
