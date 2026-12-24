# Objetos mock y verificaciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Objetos de `unittest.mock` que ocupan el lugar de una dependencia y recuerdan sus llamadas. Comprueba solo las llamadas con las que otros cuentan.

## `Mock`

**Finalidad:** Crea un objeto que acepta cualquier llamada. Configura cada respuesta que usa el código: aquí, la olvidada cuenta como verdadera, y no se envía ninguna alerta.

**Firma:** `Mock(spec=None, side_effect=None, return_value=DEFAULT, wraps=None, name=None, spec_set=None, unsafe=False, **kwargs)`

**Ejemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_an_unconfigured_mock_counts_as_true():
    history = Mock()
    assert bool(history.was_sent("MOU-001", FRIDAY)) is True
    assert notify(make_stock(), Mock(), history, FRIDAY) == []
```

**Lección:** [Objetos mock y verificación de llamadas](../../modules/m04/mock-objects/README.es.md)

## `return_value`

**Finalidad:** Elige lo que devuelve cada llamada. Para dar respuestas distintas a llamadas distintas, usa `side_effect`.

**Firma:** `mock.method.return_value = value`

**Ejemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_a_chosen_number():
    rng = Mock()
    rng.randrange.return_value = 427
    assert new_reference(lambda: FRIDAY, rng) == "ORD-20270115-0427"
```

**Lección:** [Objetos mock y verificación de llamadas](../../modules/m04/mock-objects/README.es.md), [Controlar el tiempo y la aleatoriedad](../../modules/m04/controlling-time/README.es.md)

## `side_effect`

**Finalidad:** Genera una excepción, o usa un elemento de una lista en cada llamada. Cuando la lista se acaba, la siguiente llamada genera `StopIteration`.

**Firma:** `Mock(side_effect=effect)`

**Ejemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_a_failed_alert_works_the_next_time():
    send = Mock(side_effect=[ConnectionRefusedError("server is down"), None])
    history = make_history()
    assert notify(make_stock(), send, history, FRIDAY) == []
    assert notify(make_stock(), send, history, FRIDAY) == ["MOU-001"]
```

**Lección:** [Objetos mock y verificación de llamadas](../../modules/m04/mock-objects/README.es.md)

## `assert_called_once_with`

**Finalidad:** Exige exactamente una llamada, con estos argumentos. Los compara todos, así que un detalle que nadie prometió puede romper la prueba.

**Firma:** `mock.assert_called_once_with(*args, **kwargs)`

**Ejemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_the_message_lists_the_low_products():
    send = Mock()
    notify(make_stock(), send, make_history(), FRIDAY)
    send.assert_called_once_with("Products to restock: 1", "MOU-001")
```

**Lección:** [Objetos mock y verificación de llamadas](../../modules/m04/mock-objects/README.es.md)

## `assert_called_once`

**Finalidad:** Exige exactamente una llamada e ignora sus argumentos. No olvides los paréntesis: sin ellos, no se comprueba nada.

**Firma:** `mock.assert_called_once()`

**Ejemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_two_low_products_need_one_message():
    stock = make_stock()
    stock.add(Product("KEY-001", "Keyboard", quantity=1, reorder_point=2))
    send = Mock()
    notify(stock, send, make_history(), FRIDAY)
    send.assert_called_once()
```

**Lección:** [Dónde aplicar el patch y autospec](../../modules/m04/where-to-patch/README.es.md), [Objetos mock y verificación de llamadas](../../modules/m04/mock-objects/README.es.md)

## `assert_not_called`

**Finalidad:** Exige que no haya habido ninguna llamada. También pasa cuando el código se detuvo antes por otro motivo, así que conserva una segunda prueba en la que la llamada sí ocurre.

**Firma:** `mock.assert_not_called()`

**Ejemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_nothing_is_sent_twice_on_one_day():
    send = Mock()
    notify(make_stock(), send, make_history(was_sent=True), FRIDAY)
    send.assert_not_called()
```

**Lección:** [Objetos mock y verificación de llamadas](../../modules/m04/mock-objects/README.es.md)

## `call_args`

**Finalidad:** Da los argumentos de la última llamada, para comprobar solo la parte que importa. Es `None` cuando no hubo ninguna llamada.

**Firma:** `mock.call_args`, con `args` y `kwargs`

**Ejemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_the_text_has_one_line_for_each_product():
    send = Mock()
    notify(make_stock(), send, make_history(), FRIDAY)
    subject, text = send.call_args.args
    assert text.splitlines() == ["MOU-001"]
```

**Lección:** [Objetos mock y verificación de llamadas](../../modules/m04/mock-objects/README.es.md), [Cuando hay demasiados mocks](../../modules/m04/too-many-mocks/README.es.md)

## `call_args_list`

**Finalidad:** Da todas las llamadas en orden. El mock guarda el propio argumento y no una copia, así que una lista que cambia después también cambia aquí.

**Firma:** `mock.call_args_list`, comparado con una lista de `call(...)`

**Ejemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_each_day_is_recorded():
    history = make_history()
    for day in (FRIDAY, SATURDAY):
        notify(make_stock(), Mock(), history, day)
    assert history.record.call_args_list == [
        call("MOU-001", FRIDAY), call("MOU-001", SATURDAY)]
```

**Lección:** [Objetos mock y verificación de llamadas](../../modules/m04/mock-objects/README.es.md), [Cuando hay demasiados mocks](../../modules/m04/too-many-mocks/README.es.md)

## `create_autospec`

**Finalidad:** Crea un mock con los métodos y parámetros del objeto real, que rechaza llamadas imposibles. Con una clase, `instance=True` imita un objeto de esa clase.

**Firma:** `create_autospec(spec, spec_set=False, instance=False, *, unsafe=False, **kwargs)`

**Ejemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_the_history_refuses_a_call_without_the_day():
    history = create_autospec(SqliteHistory, instance=True)
    with pytest.raises(TypeError, match="missing a required argument: 'day'"):
        history.was_sent("MOU-001")
```

**Lección:** [Dónde aplicar el patch y autospec](../../modules/m04/where-to-patch/README.es.md)

## `MagicMock`

**Finalidad:** Es un `Mock` que también funciona con `with`, `len` y otras operaciones de Python. Es lo que `patch` crea por defecto.

**Firma:** `MagicMock(...)`, con los argumentos de `Mock`

**Ejemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_only_magicmock_works_with_with():
    with MagicMock() as server:
        server.send_message("text")
    with pytest.raises(TypeError):
        with Mock():
            pass
```

**Lección:** [Objetos mock y verificación de llamadas](../../modules/m04/mock-objects/README.es.md), [Dónde aplicar el patch y autospec](../../modules/m04/where-to-patch/README.es.md)

## Ejecutar los ejemplos

Todos los ejemplos pasan:

```text
$ python -m pytest -q practice/m10/mock-objects-and-checks
..........                                                               [100%]
10 passed in 0.03s
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Fixtures integradas](../built-in-fixtures/README.es.md) · [Siguiente: Herramientas de patch](../patching-tools/README.es.md)
