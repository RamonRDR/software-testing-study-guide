# Cuando hay demasiados mocks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconocer pruebas atadas a la implementación y reescribirlas en torno al comportamiento

## Prerrequisitos

[Controlar el tiempo y la aleatoriedad](../controlling-time/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Una prueba llena de mocks puede repetir el código línea por línea: llama a esto, luego a aquello, con estos argumentos. Una prueba así está atada a la implementación y se equivoca en los dos sentidos:

- Falla cuando alguien reorganiza el código y el resultado sigue igual.
- Pasa cuando una parte real tiene un defecto, porque el mock responde en su lugar.

Pregúntate qué notaría alguien que usa la función. La prueba debe dar una entrada y comprobar ese resultado visible. Usa los objetos reales cuando son rápidos y no tienen efectos externos, como `Stock` y las reglas. Guarda los dobles para la frontera del programa: correo, red, reloj.

Si una prueba sigue necesitando muchos dobles, quizá la función tiene demasiadas tareas. Piensa en separar la decisión de la comunicación antes de escribir otro mock.

## Ejemplos

Dos versiones de una función devuelven los nombres de los productos que necesitan reposición. Las dos son correctas. Cada prueba se ejecuta con ambas:

```python
# from practice/m04/too-many-mocks/example/test_versions.py
CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def first_version(stock):
    """Return the names of the products that need restock."""
    return [stock.get(sku).name for sku in stock.to_restock()]


def second_version(stock):
    """The same result, reading the products only once."""
    return [p.name for p in stock.products() if needs_restock(p)]


@pytest.mark.parametrize("low_names", [first_version, second_version])
def test_with_a_mock(low_names):
    stock = Mock()
    stock.to_restock.return_value = ["MOU-001"]
    stock.get.return_value = MOUSE
    assert low_names(stock) == ["Mouse"]
    stock.to_restock.assert_called_once_with()
    stock.get.assert_called_once_with("MOU-001")


@pytest.mark.parametrize("low_names", [first_version, second_version])
def test_with_a_real_stock(low_names):
    assert low_names(Stock([CABLE, MOUSE])) == ["Mouse"]
```

```bash
python -m pytest -q --tb=short practice/m04/too-many-mocks/example
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m04/too-many-mocks/example
.F..                                                                     [100%]
=================================== FAILURES ===================================
_______________________ test_with_a_mock[second_version] _______________________
practice/m04/too-many-mocks/example/test_versions.py:28: in test_with_a_mock
    assert low_names(stock) == ["Mouse"]
           ^^^^^^^^^^^^^^^^
practice/m04/too-many-mocks/example/test_versions.py:20: in second_version
    return [p.name for p in stock.products() if needs_restock(p)]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: 'Mock' object is not iterable
=========================== short test summary info ============================
FAILED practice/m04/too-many-mocks/example/test_versions.py::test_with_a_mock[second_version]
1 failed, 3 passed in 0.03s
```

Con el mock, la segunda versión falla porque llama a `products()` en lugar de `to_restock()`. Quien usa la función no vería ninguna diferencia. Con un `Stock` real, las dos versiones pasan, y la prueba tiene además un producto que debe quedar fuera.

## Errores comunes

Reemplazar por norma todas las clases menos la probada: reemplaza solo lo que es lento, incierto o externo. Arreglar una prueba así con otro `return_value`: se romperá de nuevo en el próximo cambio. Irse al otro extremo y prohibir los mocks: para un mensaje que no se debe enviar, comprobar la llamada es justo lo correcto.

## Seguridad

Al cambiar un doble por el objeto real, comprueba primero que no llega al exterior. `Stock` vive en memoria. `send_mail` no, así que su lugar sigue siendo de un doble.

## Actividad guiada

Esta prueba imita todo lo que rodea a `notify` y comprueba cuatro llamadas:

```python
# from practice/m04/too-many-mocks/start/test_alerts.py
def test_notify():
    stock = Mock()
    stock.to_restock.return_value = ["MOU-001"]
    history = Mock()
    history.was_sent.return_value = False
    send = Mock()
    notify(stock, send, history, DAY)
    stock.to_restock.assert_called_once_with()
    history.was_sent.assert_called_once_with("MOU-001", DAY)
    send.assert_called_once()
    history.record.assert_called_once_with("MOU-001", DAY)
```

Ejecuta el verificador. ¿Por qué la prueba no puede ver la regla del punto de reposición?

```bash
python practice/check.py m04/too-many-mocks
```

Reescríbela en torno a lo que nota el comprador: un producto exactamente en su punto de reposición aparece en un mensaje, y solo una vez al día. Usa un `Stock` real con dos productos, un fake para el historial y una lista para los mensajes. Termina cuando el verificador encuentre los dos defectos.

¿Qué dobles conservaste, y por qué? Compara con la [respuesta](../answers/README.es.md#cuando-hay-demasiados-mocks).

## Resumen

Comprueba lo que notan los demás, no los pasos del código. Usa objetos reales dentro del programa y dobles en su frontera. El próximo módulo prueba de verdad las partes que tocan archivos, bases de datos y comandos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Controlar el tiempo y la aleatoriedad](../controlling-time/README.es.md)
