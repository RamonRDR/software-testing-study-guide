# Isolated SQLite Persistence

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Probar la persistencia en SQLite con una base aislada, restricciones y rollback

## Nivel

Mid-level. Reserva de 2 a 3 horas.

## Prerrequisitos

[Una base SQLite aislada](../../modules/m05/sqlite-isolation/README.es.md) y [Transacciones y restricciones](../../modules/m05/transactions-and-constraints/README.es.md). La suite también usa [Compartir fixtures con conftest.py](../../modules/m03/conftest/README.es.md) y [Aislamiento y orden de las pruebas](../../modules/m03/isolation-and-order/README.es.md). El entorno está activo y la terminal está en la carpeta `stockroom`.

## Escenario

Hasta ahora, un almacén pequeño guardaba su inventario en un archivo JSON. Desde el mes que viene, dos programas usarán el mismo archivo SQLite: la línea de comandos de la oficina y una tableta cerca de los estantes. La clase `SqliteStock`, en `stockroom/database.py`, está lista y promete las mismas operaciones y los mismos errores que `Stock`.

La oficina tiene tres temores, todos basados en algo que ya ocurrió:

- Alguien recibió 200 unidades, el programa dijo que todo estaba bien, y a la mañana siguiente las unidades no estaban.
- Un pedido con varios productos falló a la mitad, y los primeros productos ya habían salido del inventario.
- Otro programa escribió directamente en el archivo y dejó un producto con cantidad negativa.

Vas a escribir la suite que responde a estos temores antes del cambio. Ya hay un archivo con cuatro pruebas. Pasan, y ninguna responde a ninguno de los tres.

## Requisitos

1. Cada prueba tiene su propia base de datos, en un archivo dentro de `tmp_path`, creada por el esquema de `SqliteStock`. Ninguna conexión queda abierta, ni siquiera cuando falla una prueba.
2. Las pruebas pasan en cualquier orden, y cada una también pasa sola.
3. Para añadir, recibir, retirar y para un pedido con varios productos, una prueba demuestra que el resultado se guardó, leyéndolo por otra conexión.
4. El cambio de un producto deja los demás productos como estaban.
5. Un pedido que falla después de cambiar un producto deja todas las cantidades como estaban, tanto para la conexión que lo intentó como para las demás.
6. Un SKU repetido y un producto desconocido se rechazan con los mismos errores que en `Stock`, y el producto ya guardado no cambia.
7. Cada restricción de la tabla `products` tiene una prueba en la que el valor incorrecto llega a la tabla: `PRIMARY KEY`, el `NOT NULL` del nombre y los dos `CHECK`.
8. La suite pasa con el código original, en los dos órdenes, y detecta los siete defectos plantados.
9. Cambias solo los archivos de `practice/m09/isolated-sqlite-persistence/start`.

## Cómo empezar

El archivo que recibiste:

```python
# practice/m09/isolated-sqlite-persistence/start/test_sqlite_stock.py
import sqlite3

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product

connection = sqlite3.connect(":memory:")
stock = SqliteStock(connection)


def test_add_and_read():
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    assert stock.get("CAB-001").quantity == 10


def test_receive():
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_refused_order():
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 99})
    assert stock.get("CAB-001").quantity == 15


def test_negative_quantity():
    with pytest.raises(ValueError):
        stock.add(Product("KEY-001", "Keyboard", quantity=-1, reorder_point=2))
```

1. Ejecuta el verificador, como en la sección siguiente. Antes de buscar ningún defecto, rechaza la suite. Lee por qué.
2. Para cada una de las cuatro pruebas, anota qué necesita de las anteriores. Después anota a cuál de los tres temores parece responder su nombre, y por qué no lo hace.
3. Lee `SCHEMA` y los métodos de `SqliteStock`. Marca cada `with self._connection:`. Cada uno es una promesa de guardar todo o nada.
4. Crea las fixtures de la ruta, de la conexión y del inventario. Cuando las cuatro pruebas pasen en los dos órdenes, ejecuta otra vez el verificador: ahora muestra los defectos.
5. Ocúpate de un temor a la vez. Para el primero, decide cómo puede ver una prueba lo que vería la tableta.

Dos archivos de pruebas son más fáciles de leer que uno: lo que se guarda y lo que se rechaza. Un `conftest.py` en la misma carpeta comparte las fixtures.

## Comprueba tu trabajo

```bash
python practice/check.py m09/isolated-sqlite-persistence
```

El verificador ejecuta la suite de la primera prueba a la última, después de la última a la primera, y solo entonces planta los defectos. Un defecto que sigue `MISSED` aquí suele significar una de dos cosas: la prueba lee por la conexión que hizo el cambio, o la operación falla antes de cambiar nada.

El verificador no puede ver si:

- se prueban la restricción del punto de reposición y la del nombre. Ningún defecto plantado las quita;
- queda una conexión abierta. En Windows esto aparece antes, porque un archivo abierto no se puede borrar;
- el pedido rechazado se comprueba desde los dos lados, como pide el requisito 5.

Al final, compara con la [solución](solution/README.es.md).

## Rúbrica

| Criterio | Por mejorar | Bien | Excelente |
|---|---|---|---|
| Aislamiento | Las pruebas comparten una conexión o necesitan un orden | Un archivo y una conexión para cada prueba, cerrada por la fixture | Cada fixture tiene una tarea, y las pruebas piden solo lo que usan |
| Demostración de que los datos se guardaron | El resultado se lee por la misma conexión | Otra conexión lee el archivo | Una prueba cierra la primera conexión antes de abrir la segunda, como en el uso real |
| Rollback | La operación falla en su primer paso | Un producto cambia antes del error, y se comprueba su cantidad | La prueba mira la conexión que falló y otra más, y puede decir qué ve cada una |
| Restricciones | El valor incorrecto se detiene en `Product` | El valor llega a la tabla por SQL, y se comprueba el mensaje | Cada caso rompe una sola restricción |
| Nivel de las pruebas | La suite repite con una base de datos todos los casos de `tests/test_rules.py` | Aquí solo se prueba lo que la base de datos puede romper | Quien la escribió puede decir, para cada prueba, qué riesgo necesita un archivo real |

## Extensiones

1. Un pedido también puede fallar porque un SKU no existe, o porque una cantidad es inválida. ¿El rollback es el mismo? Pruébalo sin escribir tres veces la misma prueba.
2. `SqliteHistory` registra las alertas en el mismo archivo. Ninguna de las pruebas del proyecto comprueba que una alerta siga ahí después de cerrar la conexión. Escribe esa prueba. ¿Cómo sabes que puede fallar?
3. ¿Qué ve la oficina si recibe unidades justo mientras la tableta está guardando? Escribe una prueba que no espere y que no dependa de la suerte.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
