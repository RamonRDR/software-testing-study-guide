# Fábricas de datos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Crear datos de prueba que muestran solo los valores importantes para la prueba

## Prerrequisitos

[Archivos temporales con tmp_path](../tmp-path/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Una fixture es buena cuando varias pruebas necesitan los mismos datos. Cuando cada prueba necesita una pequeña variación, un valor fijo estorba: la prueba tiene que ajustarlo, y el número que explica el resultado desaparece.

Una fábrica de datos es una función común que crea datos de prueba válidos. Tiene un valor por defecto para cada campo, y la prueba pasa solo los campos importantes para su regla. Quien lee la prueba ve esos valores e ignora el resto.

La regla que mantiene esto honesto: si el resultado depende de un valor, escribe ese valor en la prueba, aunque sea igual al valor por defecto.

## Ejemplos

Sin una fábrica, la prueba tiene que rellenar campos que no le importan:

```python
def test_one_unit_above_the_reorder_point_does_not_need_restock():
    cable = Product("CAB-001", "USB cable", quantity=5, reorder_point=4)
    assert needs_restock(cable) is False
```

Con `make_product`, quedan solo los números que deciden el resultado. `**changes` reúne los argumentos con nombre en un diccionario, y estos reemplazan los valores por defecto:

```python
# practice/m03/data-factories/example/test_factory.py
from stockroom.rules import Product, needs_restock, receive


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


def test_receive_adds_units():
    assert receive(make_product(quantity=2), 5).quantity == 7


def test_one_unit_above_the_reorder_point_does_not_need_restock():
    assert needs_restock(make_product(quantity=5, reorder_point=4)) is False
```

```bash
python -m pytest -q practice/m03/data-factories/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m03/data-factories/example
..                                                                       [100%]
2 passed in 0.01s
```

En la segunda prueba, 5 y 4 están a la vista y uno al lado del otro, así que compruebas la respuesta sin abrir la fábrica. En la primera, el punto de reposición no aparece, porque no cambia el resultado.

## Errores comunes

Depender de un valor por defecto sin mostrarlo: alguien cambia 10 por 20 en la fábrica, y pruebas lejanas fallan o dejan de comprobar el límite. Elegir valores por defecto no válidos: cada prueba tendría que corregirlos. Usar valores aleatorios: un fallo puede no repetirse. Poner reglas dentro de la fábrica, como calcular la cantidad esperada: pasaría a necesitar sus propias pruebas. Un nombre de campo equivocado no pasa inadvertido: `Product` genera `TypeError`.

## Seguridad

Con una fábrica es fácil inventar datos, así que no hay motivo para copiar registros reales. Usa nombres y códigos claramente ficticios.

## Actividad guiada

Esta fábrica no acepta cambios, así que las pruebas usan el único producto que existe:

```python
# practice/m03/data-factories/start/test_products.py
from stockroom.forecast import days_left
from stockroom.rules import Product, needs_restock, remove


def make_product():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_product_at_its_reorder_point_needs_restock():
    assert needs_restock(remove(make_product(), 7)) is True


def test_days_left_can_end_in_half_a_day():
    assert days_left(make_product(), 2) == 5
```

Los dos nombres prometen un caso que la prueba no comprueba. Ejecuta el verificador y después calcula a mano qué cantidad usa en realidad cada prueba:

```bash
python practice/check.py m03/data-factories
```

Haz que `make_product` acepte cambios, como en el ejemplo. En cada prueba, pasa los valores que hacen verdadero su nombre y corrige el resultado esperado si hace falta. `days_left` divide la cantidad entre el uso diario. Compara con la [respuesta](../answers/README.es.md#fábricas-de-datos).

## Resumen

Una fábrica rellena lo que no importa, para que la prueba muestre lo que importa. Si un valor decide el resultado, debe estar en la prueba.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Archivos temporales con tmp_path](../tmp-path/README.es.md) · [Siguiente: Fixtures parametrizadas](../parametrized-fixtures/README.es.md)
