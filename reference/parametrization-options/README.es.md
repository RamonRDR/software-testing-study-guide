# Opciones de parametrización

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Formas de ejecutar una prueba con varios casos usando `@pytest.mark.parametrize` y de dar a cada caso un nombre legible.

## `argnames`

**Finalidad:** Da nombre a los valores de cada caso, como un texto o una tupla de textos. La función debe tener parámetros con los mismos nombres.

**Firma:** `@pytest.mark.parametrize(argnames, argvalues)`

**Ejemplo:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize(("amount", "left"), [(1, 9), (10, 0)])
def test_remove_leaves_the_rest(amount, left):
    assert remove(CABLE, amount).quantity == left
```

**Lección:** [Pruebas parametrizadas](../../modules/m02/parametrization/README.es.md)

## `argvalues`

**Finalidad:** Da los casos, uno por cada ejecución de la prueba. Sirve cualquier lista o rango, y con varios nombres cada caso es una tupla.

**Firma:** `@pytest.mark.parametrize("name", argvalues)`

**Ejemplo:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize("amount", range(1, 4))
def test_receive_then_remove_changes_nothing(amount):
    assert remove(receive(CABLE, amount), amount) == CABLE
```

**Lección:** [Pruebas parametrizadas](../../modules/m02/parametrization/README.es.md), [Invariantes y razonamiento por propiedades](../../modules/m02/invariants-and-properties/README.es.md)

## `pytest.param`

**Finalidad:** Reúne los valores de un caso con su nombre o sus marcadores. Úsalo cuando los valores por sí solos no dicen por qué existe el caso.

**Firma:** `pytest.param(*values, marks=(), id=None)`

**Ejemplo:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize(("quantity", "expected"), [
    pytest.param(4, True, id="at the point"),
    pytest.param(5, False, id="one above"),
])
def test_needs_restock(quantity, expected):
    assert needs_restock(Product("CAB-001", "USB cable", quantity, 4)) is expected
```

**Lección:** [Pruebas parametrizadas](../../modules/m02/parametrization/README.es.md), [Valores límite](../../modules/m02/boundary-values/README.es.md)

## `id`

**Finalidad:** Da nombre a un caso. El nombre aparece entre corchetes en el informe y forma parte del ID de la prueba, así que indica qué tiene de especial el caso.

**Firma:** `pytest.param(*values, id="name of the case")`

**Ejemplo:**

```text
$ python -m pytest -q --collect-only practice/m10/parametrization-options/test_cases.py::test_needs_restock
practice/m10/parametrization-options/test_cases.py::test_needs_restock[at the point]
practice/m10/parametrization-options/test_cases.py::test_needs_restock[one above]

2 tests collected in 0.01s
```

**Lección:** [Pruebas parametrizadas](../../modules/m02/parametrization/README.es.md)

## `ids`

**Finalidad:** Da nombre a todos los casos en una lista, en el mismo orden y con la misma longitud. Cuando se inserta un caso en el medio, hay que cambiar las dos listas, así que prefiere `id` en tablas largas.

**Firma:** `@pytest.mark.parametrize(argnames, argvalues, ids=[...])`

**Ejemplo:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize("amount", [0, -1], ids=["zero", "negative"])
def test_receive_refuses(amount):
    with pytest.raises(ValueError):
        receive(CABLE, amount)
```

**Lección:** [Pruebas parametrizadas](../../modules/m02/parametrization/README.es.md)

## `marks`

**Finalidad:** Pone un marcador en un solo caso. Aquí, `-m "not slow"` deja fuera el caso con 10 000 entregas y conserva el otro.

**Firma:** `pytest.param(*values, marks=marker)`

**Ejemplo:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize("times", [
    10,
    pytest.param(10_000, marks=pytest.mark.slow),
])
def test_many_deliveries(times):
    cable = CABLE
    for _ in range(times):
        cable = receive(cable, 1)
    assert cable.quantity == 10 + times
```

**Lección:** [Pruebas parametrizadas](../../modules/m02/parametrization/README.es.md), [Marcadores, skip y xfail](../../modules/m01/markers-skip-xfail/README.es.md)

## Dos marcadores `parametrize`

**Finalidad:** Ejecuta todas las combinaciones de las dos listas, aquí 2 × 2 = 4 casos. El número crece deprisa, así que úsalo solo cuando una misma comprobación vale para todas las combinaciones.

**Firma:** `@pytest.mark.parametrize(...)` `@pytest.mark.parametrize(...)`

**Ejemplo:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize("amount", [11, 12])
@pytest.mark.parametrize("paid", [True, False])
def test_payment_does_not_matter_without_stock(amount, paid):
    assert decide_order(CABLE, amount, paid=paid, backorder_allowed=False) == "reject"
```

**Lección:** [Tablas de decisión](../../modules/m02/decision-tables/README.es.md), [Invariantes y razonamiento por propiedades](../../modules/m02/invariants-and-properties/README.es.md)

## Ejecutar los ejemplos

Seis funciones de prueba se convierten en 15 pruebas:

```text
$ python -m pytest -q practice/m10/parametrization-options
...............                                                          [100%]
15 passed in 0.04s
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Marcadores integrados](../built-in-markers/README.es.md) · [Siguiente: Opciones de fixtures](../fixture-options/README.es.md)
