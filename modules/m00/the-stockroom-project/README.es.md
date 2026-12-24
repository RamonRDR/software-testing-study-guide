# El proyecto Stockroom

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Describir las reglas del proyecto Stockroom y localizar cada una en su código

## Prerrequisitos

[Entorno virtual y dependencias fijadas](../python-environment/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

No se puede probar una regla que no conoces. Antes de escribir pruebas, lee lo que el código promete.

Stockroom guarda productos. Sus reglas están en un archivo, `stockroom/rules.py`, con una clase y tres funciones. Los demás archivos del proyecto parten de él, y los próximos módulos los presentan:

| Regla | Dónde | Cuando la regla se rompe |
|---|---|---|
| El SKU tiene el formato `ABC-123`, y el nombre no está vacío | `Product` | `TypeError` o `ValueError` |
| Cantidad y punto de reposición son números enteros, cero o más | `Product` | `TypeError` o `ValueError` |
| Recibir suma unidades, al menos una | `receive` | `TypeError` o `ValueError` |
| Retirar quita unidades, al menos una y nunca más que las existencias | `remove` | `InsufficientStock`, o los mismos errores de `receive` |
| En el punto de reposición o por debajo, el producto necesita reposición | `needs_restock` | No se aplica: la función responde sí o no |

Estas funciones son puras: el resultado depende solo de los argumentos, y nada cambia fuera de ellas. `receive` y `remove` devuelven un producto nuevo y dejan el original como estaba. Un código así es el más fácil de probar, por eso la guía empieza aquí.

## Ejemplos

Abre el prompt de Python en la carpeta `stockroom`:

```bash
python
```

Escribe las líneas que empiezan con `>>>`, una por una:

```pycon
>>> from stockroom.rules import Product, needs_restock, receive, remove
>>> cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
>>> receive(cable, 5)
Product(sku='CAB-001', name='USB cable', quantity=15, reorder_point=4)
>>> remove(cable, 7)
Product(sku='CAB-001', name='USB cable', quantity=3, reorder_point=4)
>>> needs_restock(remove(cable, 7))
True
>>> cable.quantity
10
>>> remove(cable, 11)
Traceback (most recent call last):
  ...
stockroom.rules.InsufficientStock: CAB-001 has 10 units, cannot remove 11
```

Para salir, escribe `exit()`.

## Resultados esperados

Cada resultado corresponde a una fila de la tabla. Fíjate en dos de ellos. Después de las llamadas, `cable.quantity` sigue siendo 10, porque las funciones devuelven productos nuevos. Y retirar 11 de 10 unidades genera un error con el SKU y los dos números, en lugar de dejar existencias negativas. En tu terminal, el traceback muestra más líneas donde el ejemplo tiene tres puntos.

## Errores comunes

"No module named stockroom.rules": el prompt se abrió en otra carpeta. Esperar que `receive(cable, 5)` cambie `cable`: guarda el valor devuelto en una variable. Adivinar la regla por el nombre de la función: lee el código y su texto, y pregunta cuando no coincidan.

## Seguridad

El prompt ejecuta lo que escribes. Aquí todo queda en memoria, y los productos son ficticios.

## Actividad guiada

Sin ejecutar nada, responde leyendo `stockroom/rules.py` y anota la línea que decide cada respuesta:

1. ¿Se pueden retirar las 10 unidades de un producto con 10?
2. ¿Es `cab-001` un SKU válido?
3. Un producto tiene 4 unidades y su punto de reposición es 4. ¿Necesita reposición?
4. ¿Qué pasa al recibir 0 unidades?
5. ¿Qué pasa si la cantidad recibida es `True`?

Después comprueba cada respuesta en el prompt y compara con la [respuesta](../answers/README.es.md#el-proyecto-stockroom).

## Resumen

Las reglas de Stockroom caben en una clase y tres funciones. Cada regla tiene una línea en el código, y cada una necesitará una prueba capaz de fallar.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Entorno virtual y dependencias fijadas](../python-environment/README.es.md) · [Siguiente: Tu primera prueba](../first-test/README.es.md)
