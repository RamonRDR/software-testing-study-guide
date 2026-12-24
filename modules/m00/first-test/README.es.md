# Tu primera prueba

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir, ejecutar y leer una prueba que pasa para una regla de inventario

## Prerrequisitos

[El proyecto Stockroom](../the-stockroom-project/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

En pytest, una prueba es una función. Tres cosas hacen que funcione:

- el nombre del archivo empieza con `test_`, y así pytest encuentra el archivo;
- el nombre de la función empieza con `test_`, y así pytest encuentra la función;
- la línea con `assert` afirma lo que debe ser verdad. Si es falso, la prueba falla.

Una buena primera prueba tiene una regla, entradas que calculas mentalmente y un nombre que dice cuál es la regla.

## Ejemplos

La regla: recibir suma unidades. Un producto con 10 unidades que recibe 5 debe quedar con 15.

```python
# practice/m00/first-test/example/test_receive.py
from stockroom.rules import Product, receive


def test_receive_adds_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(cable, 5).quantity == 15
```

Léela de arriba abajo. El import trae el código que se va a probar. La primera línea de la función prepara un producto. La segunda llama a la regla y compara el resultado con 15, un número que salió de la regla, y no de ejecutar el código.

```bash
python -m pytest -q practice/m00/first-test/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m00/first-test/example
.                                                                        [100%]
1 passed in 0.01s
```

Cada punto es una prueba que pasó. La opción `-q` acorta la salida, y la ruta le dice a pytest dónde buscar. La última línea es la primera que debes leer: cuántas pasaron, cuántas fallaron.

## Errores comunes

"no tests ran": el archivo o la función no empieza con `test_`. Escribir `receive(cable, 5).quantity == 15` sin `assert`: la comparación se calcula y se descarta, así que la prueba siempre pasa. Usar `print` y mirar la pantalla: entonces la comprobación depende de ti, no de la prueba.

## Seguridad

Escribe tus pruebas en la carpeta `start` de cada ejercicio. El verificador trabaja en una copia temporal, así que no cambia tus archivos.

## Actividad guiada

Abre `practice/m00/first-test/start/test_remove.py` y escribe una prueba para la regla de que retirar quita unidades:

```python
# practice/m00/first-test/start/test_remove.py
from stockroom.rules import Product, remove

# Write one test here: removing 3 units from a product with 10 leaves 7.
```

Ejecuta tu prueba y después el verificador:

```bash
python -m pytest -q practice/m00/first-test/start
python practice/check.py m00/first-test
```

Primero el verificador ejecuta tu prueba con el código correcto, donde debe pasar. Después planta defectos conocidos en una copia de `rules.py`, uno por uno, y tu prueba debe fallar con cada uno. Uno de los defectos siempre quita una sola unidad: ¿qué cantidad lo escondería? Compara con la [respuesta](../answers/README.es.md#tu-primera-prueba).

## Resumen

Un archivo y una función que empiezan con `test_`, una regla, un `assert` con un resultado que calculaste tú. Eso ya es una prueba de verdad.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: El proyecto Stockroom](../the-stockroom-project/README.es.md) · [Siguiente: Ver fallar una prueba](../watching-a-test-fail/README.es.md)
