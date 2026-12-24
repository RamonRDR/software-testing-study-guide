# Objetos mock y verificación de llamadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Configurar un mock y verificar solo las llamadas que forman parte del contrato

## Prerrequisitos

[Reemplazar valores con monkeypatch](../monkeypatch/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

`Mock`, del módulo `unittest.mock` de la biblioteca estándar, crea un objeto que acepta cualquier llamada y la recuerda. No tienes que escribir una clase para cada doble. Configuras dos cosas:

- `history.was_sent.return_value = False` elige lo que devuelve la llamada.
- `Mock(side_effect=error)` hace que la llamada genere ese error.

Después la prueba le pregunta al mock por las llamadas. `assert_called_once_with(...)` exige exactamente una llamada con esos argumentos, y `assert_not_called()` exige que no haya ninguna.

Lo que no configuraste también responde: la llamada devuelve otro `Mock`, y en un `if` cuenta como verdadero. Por eso, un mock sin configurar puede llevar el código por el camino equivocado sin ningún aviso.

```pycon
>>> from unittest.mock import Mock
>>> history = Mock()
>>> bool(history.was_sent("MOU-001"))
True
>>> history.was_sent.return_value = False
>>> history.was_sent("MOU-001")
False
```

Comprueba solo las llamadas que forman parte del contrato, es decir, aquello con lo que cuentan los demás. Para `notify`, son el mensaje enviado y la alerta registrada. Cuántas veces consultó el historial es un detalle.

## Ejemplos

Aquí los dos dobles son mocks, y `make_stock` devuelve el inventario con 3 ratones que ya conoces:

```python
# from practice/m04/mock-objects/example/test_calls.py
def test_the_message_is_sent_and_recorded():
    send = Mock()
    history = Mock()
    history.was_sent.return_value = False
    notify(make_stock(), send, history, DAY)
    send.assert_called_once_with("Products to restock: 1", "MOU-001")
    history.record.assert_called_once_with("MOU-001", DAY)


def test_nothing_is_sent_twice_on_one_day():
    send = Mock()
    history = Mock()
    history.was_sent.return_value = True
    notify(make_stock(), send, history, DAY)
    send.assert_not_called()
```

```bash
python -m pytest -q practice/m04/mock-objects/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m04/mock-objects/example
..                                                                       [100%]
2 passed in 0.01s
```

La primera prueba dice exactamente qué mensaje se debe enviar y qué se debe registrar. No dice nada de `was_sent`, que es solo el medio para llegar ahí. La segunda prueba cambia una respuesta del historial y exige que no se envíe nada.

## Errores comunes

Escribir `assert send.assert_called_once` sin paréntesis: eso es el propio método, que siempre es verdadero, así que la prueba nunca falla. Comprobar solo `send.called`: dice que hubo una llamada, no que fuera la correcta. Comprobar todas las llamadas: la prueba falla cuando alguien reorganiza el código sin cambiar el resultado. Usar un mock donde basta un valor real: un `Product` es más fácil de leer que su imitación.

## Seguridad

Un mock esconde las consecuencias de una llamada. Si el código borra un archivo por medio de un mock, la prueba pasa y el archivo sigue ahí. Eso es seguro, pero no demuestra que el borrado real funcione.

## Actividad guiada

Las dos pruebas de `practice/m04/mock-objects/start` pasan, y ninguna encuentra su defecto:

```python
# from practice/m04/mock-objects/start/test_message.py
def make_stock():
    return Stock([
        Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_the_low_products_are_sent():
    send = Mock()
    history = Mock()
    history.was_sent.return_value = False
    notify(make_stock(), send, history, DAY)
    assert send.called


def test_a_failed_message_is_not_recorded():
    send = Mock()
    history = Mock()
    notify(make_stock(), send, history, DAY)
    history.record.assert_not_called()
```

```bash
python practice/check.py m04/mock-objects
```

1. La primera prueba acepta cualquier mensaje. Exige el mensaje exacto. Los dos SKU están separados por un salto de línea, escrito como `\n` dentro del texto.
2. La segunda prueba promete un mensaje que falló, pero su `send` nunca falla. ¿Y qué responde aquí `history.was_sent`? Configura los dos mocks y exige también que haya habido un intento de envío.

Ejecuta de nuevo el verificador y compara con la [respuesta](../answers/README.es.md#objetos-mock-y-verificación-de-llamadas).

## Resumen

Configura lo que responde el mock y después comprueba las llamadas con las que cuentan los demás. Una respuesta que no elegiste cuenta como verdadera y puede hacer que una prueba pase por el motivo equivocado.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Reemplazar valores con monkeypatch](../monkeypatch/README.es.md) · [Siguiente: Dónde aplicar el patch y autospec](../where-to-patch/README.es.md)
