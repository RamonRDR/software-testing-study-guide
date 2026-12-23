# De la regla a los casos de prueba

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Convertir una regla escrita en una lista de casos con entradas y resultados esperados

## Prerrequisitos

[Leer informes y códigos de salida](../../../modules/m01/reading-reports/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Un caso de prueba es una situación: entradas concretas y un resultado esperado. Una regla escrita suele contener más de un caso, y los más fáciles de olvidar no aparecen en el nombre de la función.

Para ir de la regla a los casos:

1. Copia la regla con palabras, de la documentación o de quien decide.
2. Divídela en partes. Cada parte es algo que podría romperse por separado.
3. Para cada parte, escribe las entradas y el resultado esperado, con valores reales.
4. Pregunta qué defecto encontraría cada caso. Un caso sin respuesta puede salir.

Si no puedes completar el resultado esperado, la regla está incompleta. No ejecutes el código para averiguarlo: quizá el equivocado sea él. Pregunta a quien decide la regla.

## Ejemplos

`Stock`, en `stockroom/stock.py`, reúne los productos. `Stock([...])` empieza con una lista de productos, y `get` devuelve el producto con un SKU dado. La regla para un producto nuevo tiene dos frases, en inglés en el código: "añade un producto nuevo" y "cada SKU aparece una sola vez":

```python
# from stockroom/stock.py
    def add(self, product):
        """Add a new product. Each SKU appears only once."""
        if product.sku in self._products:
            raise ValueError(f"{product.sku} is already in the stock")
        self._products[product.sku] = product
```

El nombre `add` sugiere solo la primera frase. La lista tiene un caso para cada una:

| Parte de la regla | Entradas | Resultado esperado |
|---|---|---|
| Añadir un producto nuevo | Un inventario vacío y el producto `CAB-001` | `get("CAB-001")` devuelve ese producto |
| Cada SKU aparece una sola vez | Un inventario con `CAB-001` y otro producto `CAB-001` | `ValueError`, "CAB-001 is already in the stock" |

Solo entonces escribe las pruebas, una para cada fila:

```python
# practice/m02/from-rule-to-cases/example/test_add.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


def make_cable(name="USB cable"):
    return Product("CAB-001", name, quantity=10, reorder_point=4)


def test_an_added_product_is_in_the_stock():
    stock = Stock()
    stock.add(make_cable())
    assert stock.get("CAB-001") == make_cable()


def test_a_repeated_sku_is_refused():
    stock = Stock([make_cable()])
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(make_cable(name="Another cable"))
```

## Resultados esperados

```text
$ python -m pytest -q practice/m02/from-rule-to-cases/example
..                                                                       [100%]
2 passed in 0.02s
```

Si alguien borra la comprobación de SKU repetido, la primera prueba sigue pasando, porque ahí el inventario empieza vacío. Solo falla la segunda. Una suite hecha a partir del nombre de la función no lo habría notado.

## Errores comunes

Partir del código y escribir una prueba para cada función: las partes de la regla quedan escondidas. Escribir "un producto válido" como entrada: sin valores, dos personas probarán cosas distintas. Poner todas las partes en una sola prueba: la primera que falla esconde las demás.

## Seguridad

Una lista de casos puede venir de un informe real. Copia la situación, no los datos: usa nombres, SKU y cantidades inventados.

## Actividad guiada

`to_restock` dice qué productos hay que comprar. La regla está en una frase: devolver los SKU que necesitan reposición, en orden.

```python
# from stockroom/stock.py
    def to_restock(self):
        """Return the SKUs that need restock, in order."""
        return [p.sku for p in self.products() if rules.needs_restock(p)]
```

Un producto necesita reposición cuando está en su punto de reposición o por debajo. La prueba actual pasa y no encuentra ninguno de los defectos plantados:

```python
# practice/m02/from-rule-to-cases/start/test_to_restock.py
from stockroom.rules import Product
from stockroom.stock import Stock


def test_to_restock():
    stock = Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])
    assert stock.to_restock() == ["MOU-001"]
```

Primero, divide la frase y escribe una tabla como la de arriba. Después, en `practice/m02/from-rule-to-cases/start/test_to_restock.py`, cambia la prueba por una prueba para cada caso y ejecuta:

```bash
python -m pytest -q practice/m02/from-rule-to-cases/start
python practice/check.py m02/from-rule-to-cases
```

¿Qué parte de la frase no puede comprobar nunca un inventario con un solo producto? Compara con la [respuesta](../answers/README.es.md#de-la-regla-a-los-casos-de-prueba).

## Resumen

Divide la regla en partes, da a cada parte entradas concretas y un resultado esperado, y solo entonces escribe código. Una celda vacía en la tabla es una pregunta sobre la regla.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Particiones de equivalencia](../equivalence-partitions/README.es.md)
