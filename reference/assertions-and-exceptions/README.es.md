# Aserciones y excepciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Formas de comparar un resultado con el valor esperado y de comprobar que una operación se rechaza.

## `assert`

**Finalidad:** Comprueba un resultado esperado. Cuando falla, pytest muestra los valores de las partes de la expresión. Una coma después de la expresión añade un mensaje tuyo.

**Firma:** `assert expression`

**Ejemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_receive_adds_units():
    assert receive(CABLE, 5).quantity == 15
```

**Lección:** [assert y su informe de fallo](../../modules/m01/assert-and-introspection/README.es.md)

## `is`

**Finalidad:** Comprueba que el resultado es el propio `True`, `False` o `None`. Un simple `assert value` también acepta cualquier otro valor que cuente como verdadero, como una lista con elementos.

**Firma:** `assert value is True`

**Ejemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_a_product_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True
```

**Lección:** [Ver fallar una prueba](../../modules/m00/watching-a-test-fail/README.es.md)

## `==`

**Finalidad:** Compara colecciones enteras y muestra las diferencias. Las listas también comparan el orden. Cuando el orden no forma parte de la regla, compara diccionarios o conjuntos.

**Firma:** `assert result == expected`

**Ejemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_a_delivery_changes_one_quantity():
    stock = Stock([MOUSE, CABLE])
    stock.receive("CAB-001", 5)
    quantities = {product.sku: product.quantity for product in stock.products()}
    assert quantities == {"MOU-001": 3, "CAB-001": 15}
```

**Lección:** [Comparar números y colecciones](../../modules/m01/comparing-values/README.es.md)

## `pytest.approx`

**Finalidad:** Compara números con fracción usando una tolerancia, que por defecto es una millonésima del valor esperado. Las cantidades enteras no la necesitan.

**Firma:** `pytest.approx(expected, rel=None, abs=None, nan_ok=False)`

**Ejemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_days_left_for_a_fraction():
    assert days_left(CABLE, 0.1) == pytest.approx(100)
```

**Lección:** [Comparar números y colecciones](../../modules/m01/comparing-values/README.es.md)

## `abs`

**Finalidad:** Define la mayor diferencia aceptada, en la unidad del valor. Un número demasiado grande oculta un defecto, así que tómalo de la regla.

**Firma:** `pytest.approx(expected, abs=tolerance)`

**Ejemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_days_left_with_two_decimal_places():
    assert days_left(CABLE, 3) == pytest.approx(3.33, abs=0.01)
```

**Lección:** [Comparar números y colecciones](../../modules/m01/comparing-values/README.es.md)

## `pytest.raises`

**Finalidad:** Comprueba que el bloque genera esta excepción. También se aceptan los tipos derivados, así que usa el más exacto y deja dentro del bloque solo la llamada que debe fallar.

**Firma:** `pytest.raises(expected_exception, *, match=None, check=None)`

**Ejemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_remove_refuses_more_than_the_stock():
    with pytest.raises(InsufficientStock):
        remove(CABLE, 11)
```

**Lección:** [Probar excepciones](../../modules/m01/testing-exceptions/README.es.md), [Entradas inválidas y casos negativos](../../modules/m02/negative-cases/README.es.md)

## `match`

**Finalidad:** Exige que el mensaje corresponda a una expresión regular, que se busca en cualquier parte del texto. Sin el `$` final, este patrón también aceptaría "at least 10".

**Firma:** `pytest.raises(expected_exception, match=pattern)`

**Ejemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_remove_says_which_value_is_wrong():
    with pytest.raises(ValueError, match="amount must be at least 1$"):
        remove(CABLE, 0)
```

**Lección:** [Probar excepciones](../../modules/m01/testing-exceptions/README.es.md)

## `re.escape`

**Finalidad:** Hace que `match` lea un texto literalmente. Úsalo cuando el mensaje tiene signos como `.`, `(` o `*`, que significan otra cosa en una expresión regular.

**Firma:** `re.escape(pattern)`

**Ejemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_load_names_the_broken_file(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("not a list", encoding="utf-8")
    with pytest.raises(ValueError, match=re.escape("stock.json is not a valid")):
        load(path)
```

**Lección:** [Probar excepciones](../../modules/m01/testing-exceptions/README.es.md)

## `caught.value`

**Finalidad:** Da la propia excepción, para comprobar un detalle que no está en el mensaje. Léela después del bloque: una línea dentro del bloque, después de la llamada que falla, nunca se ejecuta.

**Firma:** `with pytest.raises(expected_exception) as caught:`

**Ejemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_the_original_error_is_kept(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("{}", encoding="utf-8")
    with pytest.raises(ValueError) as caught:
        load(path)
    assert str(caught.value.__cause__) == "the file must contain a list of products"
```

**Lección:** [Probar excepciones](../../modules/m01/testing-exceptions/README.es.md), [Leer un traceback](../../modules/m06/reading-tracebacks/README.es.md)

## Ejecutar los ejemplos

Todos los ejemplos pasan:

```text
$ python -m pytest -q practice/m10/assertions-and-exceptions
.........                                                                [100%]
9 passed in 0.02s
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Opciones de configuración](../configuration-options/README.es.md) · [Siguiente: Marcadores integrados](../built-in-markers/README.es.md)
