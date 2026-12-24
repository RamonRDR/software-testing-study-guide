# Validation & Negative Cases: Solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## La solución

Un archivo, con los valores aceptados primero y después una prueba para cada tipo de rechazo:

```python
# practice/m09/validation-negative-cases/solution/test_product.py
import pytest

from stockroom.rules import Product


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


def test_a_valid_product_keeps_the_four_values():
    product = make_product()
    assert (product.sku, product.name) == ("CAB-001", "USB cable")
    assert (product.quantity, product.reorder_point) == (10, 4)


@pytest.mark.parametrize(("field", "value"), [
    pytest.param("sku", "AAA-000", id="first letters and digits"),
    pytest.param("sku", "ZZZ-999", id="last letters and digits"),
    pytest.param("name", "X", id="name with one letter"),
    pytest.param("name", "Cabo único 2 m", id="name with accents and digits"),
    pytest.param("quantity", 0, id="no units"),
    pytest.param("reorder_point", 0, id="reorder point zero"),
])
def test_an_extreme_valid_value_is_accepted(field, value):
    assert getattr(make_product(**{field: value}), field) == value


@pytest.mark.parametrize("sku", [
    pytest.param("", id="empty"),
    pytest.param("cab-001", id="lowercase"),
    pytest.param("CAB001", id="no hyphen"),
    pytest.param("CA-001", id="two letters"),
    pytest.param("CABX-001", id="four letters"),
    pytest.param("CAB-01", id="two digits"),
    pytest.param("CAB-0011", id="four digits"),
    pytest.param("CAB-001 ", id="space at the end"),
    pytest.param(" CAB-001", id="space at the start"),
])
def test_a_sku_with_another_format_is_refused(sku):
    with pytest.raises(ValueError, match="sku must look like ABC-123"):
        make_product(sku=sku)


@pytest.mark.parametrize("name", [
    pytest.param("", id="empty"),
    pytest.param("   ", id="only spaces"),
])
def test_a_name_without_letters_is_refused(name):
    with pytest.raises(ValueError, match="name must not be empty"):
        make_product(name=name)


@pytest.mark.parametrize("field", ["sku", "name"])
@pytest.mark.parametrize("value", [
    pytest.param(None, id="missing"),
    pytest.param(123, id="number"),
])
def test_a_text_field_with_another_type_is_refused(field, value):
    with pytest.raises(TypeError, match=f"{field} must be text"):
        make_product(**{field: value})


@pytest.mark.parametrize("field", ["quantity", "reorder_point"])
def test_a_negative_number_is_refused(field):
    with pytest.raises(ValueError, match=f"{field} must be at least 0"):
        make_product(**{field: -1})


@pytest.mark.parametrize("field", ["quantity", "reorder_point"])
@pytest.mark.parametrize("value", [
    pytest.param(None, id="missing"),
    pytest.param("10", id="text"),
    pytest.param(2.5, id="fraction"),
    pytest.param(True, id="yes or no"),
])
def test_a_number_with_another_type_is_refused(field, value):
    with pytest.raises(TypeError, match=f"{field} must be a whole number"):
        make_product(**{field: value})
```

## Resultado esperado

```text
$ python practice/check.py m09/validation-negative-cases --solution
Tests that pass on the correct code: 32
caught  m09-sku-ignores-what-follows: a SKU with extra characters at the end is accepted
caught  m09-sku-without-hyphen: a SKU without the hyphen is accepted
caught  m02-sku-accepts-lowercase: a SKU with lowercase letters is accepted
caught  m02-name-accepts-spaces: a name with only spaces is accepted
caught  m09-name-of-any-type: a name that is not text loses its documented error
caught  m09-true-counts-as-one: True is accepted as a number
caught  m09-wrong-type-is-value-error: a number of the wrong type raises ValueError
caught  m09-message-names-wrong-field: a wrong reorder point is reported as quantity
caught  m02-minimum-is-refused: the smallest valid number is refused
Planted defects caught: 9 of 9
This does not prove that the suite is complete.
```

Una buena suite puede tener más o menos casos. Compara los grupos, no el número.

## Decisiones

**Qué estaba mal al principio.** El archivo tenía un ejemplo para casi todos los problemas y no notaba casi nada, por tres motivos:

- `pytest.raises(Exception)` acepta cualquier error. Sin la comprobación del nombre, `None` llega a `self.name.strip()` y causa un `AttributeError`. El producto se sigue rechazando, pero por accidente, con un mensaje que no ayuda a nadie.
- Tres de las cuatro filas tenían dos o más valores inválidos. En la tercera, el SKU se rechaza primero, y así nadie llega a mirar la cantidad.
- El único producto válido estaba lejos de los límites. Nadie preguntó si 0 unidades es una cantidad válida.

**Los grupos del SKU.** El formato tiene un número fijo de letras y de dígitos, así que cada cuenta es un límite: dos y cuatro letras, dos y cuatro dígitos. El guion, las mayúsculas y lo que viene antes o después son grupos separados. El espacio al final merece un caso propio, porque es lo que la gente copia de una hoja de cálculo, y porque es invisible en un informe.

**Más casos que defectos.** Nueve casos bastarían para los nueve defectos. Los demás existen porque la regla tiene más partes que defectos el verificador. Un SKU con dos letras se rechaza hoy, y un cambio en el patrón podría aceptarlo mañana.

**`make_product` recibe solo lo que cambia.** En `make_product(quantity=-1)`, quien lee ve el único valor inválido, y un segundo problema no puede entrar por descuido.

**Los dos campos numéricos comparten sus pruebas.** La regla es la misma para los dos, y el mensaje lleva el nombre del campo. Ese nombre importa: con el defecto `m09-message-names-wrong-field`, el producto se rechaza con el tipo correcto, y el formulario muestra el error junto al campo equivocado.

**Alternativas rechazadas:**

- Una tabla grande con los cuatro campos, el error y el mensaje en cada fila. Funcionaría, pero quien lee tendría que comparar filas para ver qué es distinto. Una prueba para cada tipo de rechazo tiene un nombre que dice la regla.
- Comprobar el mensaje con `==`. `match` busca el texto dentro del mensaje, y eso basta aquí: el campo y la regla. Si el mensaje gana un detalle al final, la prueba sigue siendo válida.
- Un caso para cada letra y dígito. Están en el mismo grupo. El primero y el último de cada uno, `AAA-000` y `ZZZ-999`, son los límites.

## Extensiones

**1. Dos problemas.** Las reglas dicen que cada valor se rechaza, pero no qué comprobación va primero. La prueba debe prometer solo eso:

```python
# practice/m09/validation-negative-cases/extension/test_two_problems.py
import pytest

from stockroom.rules import Product


def test_a_product_with_two_problems_is_refused():
    with pytest.raises(ValueError):
        Product("cab-001", "USB cable", quantity=-1, reorder_point=4)
```

Los dos errores son `ValueError`, así que la prueba pasa en cualquier orden. Si el formulario necesitara mostrar todos los problemas a la vez, esa sería una regla nueva, y `Product` tendría que cambiar. Este es el único lugar en el que un caso con dos problemas tiene sentido, porque los dos problemas son el tema.

**2. Dígitos de otro sistema de escritura.** El caso usa tres dígitos arábigo-índicos, escritos como códigos para que cualquier editor los muestre bien:

```python
# practice/m09/validation-negative-cases/extension/test_other_digits.py
import pytest

from stockroom.rules import Product


def test_digits_of_another_alphabet_are_refused():
    sku = "CAB-\u0661\u0662\u0663"
    assert sku[4:].isdigit()
    with pytest.raises(ValueError, match="sku must look like ABC-123"):
        Product(sku, "USB cable", quantity=10, reorder_point=4)
```

El cambio pequeño es `\d` en lugar de `[0-9]` en el patrón. En Python, `\d` acepta los dígitos de cualquier sistema de escritura. La suite de la solución deja pasar ese cambio, y ninguno de los nueve defectos lo muestra. Si merece una prueba permanente depende de quién puede escribir un SKU. Para un formulario abierto a otras empresas, la merece.

**3. El archivo guardado.** `load` crea de nuevo cada `Product`, así que la validación también vale allí. El error, sin embargo, es otro, porque la persona tiene que corregir un archivo:

```python
# practice/m09/validation-negative-cases/extension/test_saved_file.py
import pytest

from stockroom.storage import load

PRODUCT = '[{"sku": "CAB-001", "name": "USB cable", "quantity": %s, "reorder_point": 4}]'


@pytest.fixture
def path(tmp_path):
    return tmp_path / "stock.json"


def test_a_saved_product_with_a_negative_quantity_is_refused(path):
    path.write_text(PRODUCT % "-1", encoding="utf-8")
    with pytest.raises(ValueError, match="stock.json is not a valid stock file"):
        load(path)


def test_the_same_file_with_a_valid_quantity_is_loaded(path):
    path.write_text(PRODUCT % "0", encoding="utf-8")
    assert load(path).get("CAB-001").quantity == 0
```

Bastan un caso rechazado y su vecino aceptado. Demuestran que `load` usa la validación. Las reglas de cada campo ya se prueban donde viven, y repetir aquí la tabla entera haría que dos suites cambiaran con cada regla.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Proyecto](../README.es.md)
