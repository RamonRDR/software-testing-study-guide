# Marcadores integrados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Etiquetas escritas encima de una prueba con `@pytest.mark` que cambian si se ejecuta o cómo se ejecuta.

## `skip`

**Finalidad:** No ejecuta la prueba, por ejemplo porque la funcionalidad todavía no existe. Una prueba omitida no protege nada, así que indica en el motivo qué tiene que pasar para que se ejecute.

**Firma:** `@pytest.mark.skip(reason=None)`

**Ejemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.skip(reason="the supplier list does not exist yet")
def test_supplier_of_a_product():
    assert CABLE.supplier == "Example Cables"
```

**Lección:** [Marcadores, skip y xfail](../../modules/m01/markers-skip-xfail/README.es.md)

## `skipif`

**Finalidad:** Omite la prueba solo cuando la condición es verdadera, como otro sistema o un Python más antiguo. Una condición que es `True` o `False` exige un `reason`.

**Firma:** `@pytest.mark.skipif(condition, ..., *, reason=...)`

**Ejemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.skipif(sys.version_info < (3, 12), reason="needs Python 3.12")
def test_receive_adds_units():
    assert receive(CABLE, 5).quantity == 15
```

**Lección:** [Marcadores, skip y xfail](../../modules/m01/markers-skip-xfail/README.es.md)

## `xfail`

**Finalidad:** Ejecuta la prueba y espera que falle, para dejar constancia de un problema conocido. Sin `raises`, cualquier error cuenta como el fallo esperado, incluso un error de escritura.

**Firma:** `@pytest.mark.xfail(condition, ..., *, reason=..., run=True, raises=None, strict=strict_xfail)`

**Ejemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.xfail(reason="lower case is not accepted yet")
def test_sku_in_lower_case():
    assert Product("cab-001", "USB cable", 10, 4).sku == "CAB-001"
```

**Lección:** [Marcadores, skip y xfail](../../modules/m01/markers-skip-xfail/README.es.md)

## `raises`

**Finalidad:** Acepta solo este tipo de error como el fallo esperado. Cualquier otro error se informa como un fallo normal.

**Firma:** `@pytest.mark.xfail(raises=exception, reason=...)`

**Ejemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.xfail(raises=AssertionError, reason="spaces are not removed yet")
def test_name_loses_the_spaces_around_it():
    assert Product("CAB-001", " USB cable ", 10, 4).name == "USB cable"
```

**Lección:** [Marcadores, skip y xfail](../../modules/m01/markers-skip-xfail/README.es.md)

## `strict`

**Finalidad:** Hace fallar la ejecución si la prueba marcada pasa. Stockroom ya lo hace para todas las pruebas con `xfail_strict`, y el argumento decide para una sola prueba.

**Firma:** `@pytest.mark.xfail(strict=True, reason=...)`

**Ejemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.xfail(strict=True, reason="labels are not checked yet")
def test_name_has_a_limit():
    with pytest.raises(ValueError):
        Product("CAB-001", "x" * 1_000, 10, 4)
```

**Lección:** [Marcadores, skip y xfail](../../modules/m01/markers-skip-xfail/README.es.md)

## `parametrize`

**Finalidad:** Ejecuta la prueba una vez por cada caso, y cada caso pasa o falla por separado. Una lista de casos vacía omite la prueba en lugar de hacerla fallar.

**Firma:** `@pytest.mark.parametrize(argnames, argvalues, *, indirect=False, ids=None, scope=None)`

**Ejemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.parametrize("quantity", [0, 3, 4])
def test_low_product_needs_restock(quantity):
    assert needs_restock(Product("CAB-001", "USB cable", quantity, 4)) is True
```

**Lección:** [Pruebas parametrizadas](../../modules/m02/parametrization/README.es.md)

## `usefixtures`

**Finalidad:** Prepara una fixture cuyo valor la prueba no necesita. No se puede usar en otra fixture, que debe pedirla con un parámetro.

**Firma:** `@pytest.mark.usefixtures(fixturename1, fixturename2, ...)`

**Ejemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.fixture
def no_mail_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)


@pytest.mark.usefixtures("no_mail_server")
def test_mail_needs_a_server():
    with pytest.raises(RuntimeError, match="set STOCKROOM_MAIL_HOST"):
        send_mail("ana@example.com", "subject", "text")
```

**Lección:** [Tu primera fixture](../../modules/m03/first-fixture/README.es.md)

## `slow`

**Finalidad:** Agrupa pruebas con un nombre tuyo, para seleccionarlas con `-m`. El marcador por sí solo no cambia nada en la prueba.

**Firma:** `@pytest.mark.slow`, un marcador del proyecto, registrado en `markers`

**Ejemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.slow
def test_many_small_removals():
    cable = receive(CABLE, 10_000)
    for _ in range(10_000):
        cable = remove(cable, 1)
    assert cable == CABLE
```

**Lección:** [Marcadores, skip y xfail](../../modules/m01/markers-skip-xfail/README.es.md), [Pruebas de integración rápidas y fiables](../../modules/m05/reliable-integration/README.es.md)

## Ejecutar los ejemplos

Una prueba se omite y tres fallan como se esperaba. Aun así, la ejecución termina con éxito:

```text
$ python -m pytest -q practice/m10/built-in-markers
s.xxx.....                                                               [100%]
6 passed, 1 skipped, 3 xfailed in 0.05s
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Aserciones y excepciones](../assertions-and-exceptions/README.es.md) · [Siguiente: Opciones de parametrización](../parametrization-options/README.es.md)
