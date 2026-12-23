# Estado después de un fallo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Verificar que una operación rechazada no altera los datos

## Prerrequisitos

[Entradas inválidas y casos negativos](../negative-cases/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

El estado son los datos que el código guarda entre una llamada y otra. Las funciones de `rules.py` no tienen estado, porque devuelven productos nuevos. Un `Stock` sí: cambia en su propio lugar.

Cuando una operación así rechaza algo, hay dos preguntas. ¿Dio el error correcto? ¿Y los datos siguen como estaban antes? Una prueba que se detiene en el error responde solo a la primera. El defecto que queda es uno de los peores de descubrir después: la persona ve un error, cree que no pasó nada, y el inventario ya está mal.

La prueba tiene cuatro pasos: preparar los datos, guardar una copia del estado, intentar la operación que debe fallar y comparar el estado con la copia.

## Ejemplos

`add` rechaza un SKU repetido. El primer producto debe quedar como estaba:

```python
# practice/m02/state-after-failure/example/test_add.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


def test_a_refused_product_does_not_replace_the_first_one():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    stock = Stock([cable])

    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))

    assert stock.products() == [cable]
```

La última línea está fuera del bloque `with`. Dentro de él, no se ejecutaría nada después de la llamada que genera el error. Aquí el estado tiene un solo producto, así que `[cable]` es la copia.

El segundo comando muestra para qué sirve la última línea. Planta un defecto: `add` reemplaza el producto y solo después genera el error. La suite del propio proyecto tiene una prueba parecida:

```bash
python -m pytest -q practice/m02/state-after-failure/example
python practice/check.py tests/test_stock.py --show m02-add-changes-before-failing
```

## Resultados esperados

```text
$ python -m pytest -q practice/m02/state-after-failure/example
.                                                                        [100%]
1 passed in 0.01s
```

```text
$ python practice/check.py tests/test_stock.py --show m02-add-changes-before-failing
.F.........                                                              [100%]
=================================== FAILURES ===================================
_______________________ test_add_rejects_a_repeated_sku ________________________
suite/test_stock.py:26: in test_add_rejects_a_repeated_sku
    assert stock.get("CAB-001").name == "USB cable"
E   AssertionError: assert 'Another cable' == 'USB cable'
E     
E     - USB cable
E     + Another cable
=========================== short test summary info ============================
FAILED suite/test_stock.py::test_add_rejects_a_repeated_sku - AssertionError:...
1 failed, 10 passed in 0.03s
```

El error fue el correcto, con el mensaje correcto, y esa parte de la prueba pasó. El fallo está en la línea siguiente: el inventario ahora tiene "Another cable". Sin esa línea, la prueba pasaría con el defecto.

## Errores comunes

Comprobar solo el error. Comprobar solo el producto que falló: mira el estado completo, porque el daño suele estar en otro. Guardar `before = stock`: es el mismo objeto con otro nombre, y la comparación siempre es verdadera. Guarda `stock.products()`, que devuelve una lista nueva, con productos que no se pueden cambiar.

## Seguridad

Después de que una operación real falle a la mitad, no la repitas antes de revisar los datos: la parte que funcionó puede hacerse dos veces.

## Actividad guiada

`remove_all` retira unidades de varios productos, y su texto promete todos o ninguno:

```python
# from stockroom/stock.py
    def remove_all(self, amounts):
        """Take units from several products, all of them or none.

        amounts maps each SKU to the units to take.
        """
        changed = {sku: rules.remove(self.get(sku), amount)
                   for sku, amount in amounts.items()}
        self._products.update(changed)
```

La carpeta start prueba una petición que debe rechazarse:

```python
# practice/m02/state-after-failure/start/test_remove_all.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove_all_refuses_more_than_the_stock():
    stock = make_stock()
    with pytest.raises(InsufficientStock, match="MOU-001 has 3 units, cannot remove 4"):
        stock.remove_all({"MOU-001": 4, "CAB-001": 1})
```

El defecto plantado retira las unidades de un producto a la vez y se detiene en el primer problema. Los productos se procesan en el orden en que se escribió el diccionario. Con las cantidades de esta prueba, ¿cambiaría el estado antes del error?

En `practice/m02/state-after-failure/start/test_remove_all.py`, haz que la suite encuentre el defecto. Incluye una petición con un producto que no está en el inventario, que genera `UnknownProduct`, también de `stockroom.stock`. Después ejecuta:

```bash
python practice/check.py m02/state-after-failure
```

Compara con la [respuesta](../answers/README.es.md#estado-después-de-un-fallo).

## Resumen

Un rechazo tiene dos resultados: el error y los datos intactos. Guarda una copia del estado, haz que la operación falle después de una parte que funcionaría, y compara todo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Entradas inválidas y casos negativos](../negative-cases/README.es.md) · [Siguiente: Invariantes y razonamiento por propiedades](../invariants-and-properties/README.es.md)
