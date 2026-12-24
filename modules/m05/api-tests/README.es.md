# Probar una API pequeña

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Probar estado, cuerpo y errores de una aplicación FastAPI pequeña en el mismo proceso

## Prerrequisitos

[Probar una línea de comandos](../command-line-tests/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Una API web recibe una petición y devuelve una respuesta. La respuesta tiene dos partes de las que depende un cliente: el estado, un número que dice cómo fue, y el cuerpo, aquí en JSON.

FastAPI es una biblioteca de Python para escribir APIs así. La API de Stockroom es pequeña: `create_app(stock)` devuelve una aplicación que lee y cambia el inventario que recibe. `TestClient`, que viene con FastAPI, envía peticiones a la aplicación dentro del mismo proceso. No se inicia ningún servidor, y nada pasa por la red.

Las reglas ya tienen sus propias pruebas. En este nivel, el riesgo está en la traducción: ¿cada error de las reglas se convierte en la respuesta correcta? Stockroom promete tres:

- 404: el producto no existe.
- 409: la petición está bien formada, pero las existencias no lo permiten.
- 422: los datos enviados no son válidos, como una cantidad 0. FastAPI responde esto antes de que se ejecute nuestro código.

Un programa que llama a la API decide qué hacer por el estado, así que "algún error" no basta.

## Ejemplos

Cada prueba recibe un cliente con su propio inventario. Para retirar unidades, el cliente envía una petición POST con la cantidad en JSON:

```python
# practice/m05/api-tests/example/test_products.py
import pytest
from fastapi.testclient import TestClient

from stockroom.api import create_app
from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def client():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    return TestClient(create_app(stock))


def test_removed_units_leave_the_stock(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 3})
    assert response.status_code == 200
    assert response.json() == {
        "sku": "CAB-001", "name": "USB cable", "quantity": 7, "reorder_point": 4}
    assert client.get("/products/CAB-001").json()["quantity"] == 7


def test_unknown_product(client):
    response = client.get("/products/KEY-001")
    assert response.status_code == 404
    assert response.json() == {"detail": "KEY-001 is not in the stock"}
```

```bash
python -m pytest -q practice/m05/api-tests/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m05/api-tests/example
..                                                                       [100%]
2 passed in 0.27s
```

La primera prueba comprueba la respuesta y después vuelve a pedir el producto. Una API que calculara 7 sin guardarlo pasaría solo la primera parte.

## Errores comunes

Comprobar solo el estado: el cuerpo puede tener el producto equivocado o el mensaje equivocado. Aceptar cualquier estado que no sea 200: un cliente no puede distinguir "prueba con una cantidad menor" de "este producto no existe". Repetir por la API todos los casos de las reglas: basta un caso para cada tipo de respuesta. Extrañarse de una excepción de Python en la prueba en lugar de un estado: `TestClient` deja pasar un error que la aplicación no trató. Para un cliente real sería un 500, y es un defecto que hay que corregir.

## Seguridad

Nunca apuntes estas pruebas a una dirección publicada. Con `TestClient`, las peticiones se quedan en el proceso y los datos son inventados.

## Actividad guiada

La carpeta start tiene el mismo cliente del ejemplo y una prueba:

```python
# from practice/m05/api-tests/start/test_refusals.py
def test_removal_above_the_stock_is_refused(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 11})
    assert response.status_code != 200
```

Ejecuta el verificador:

```bash
python practice/check.py m05/api-tests
```

Haz que esta prueba encuentre los dos primeros defectos: el estado equivocado y una respuesta que no dice cuántas unidades hay. Después añade una prueba para una petición con cantidad 0. Compara con la [respuesta](../answers/README.es.md#probar-una-api-pequeña).

Una pregunta más: con el tercer defecto plantado, tu nueva prueba no falla por un estado equivocado. ¿Cómo falla, y por qué? Este comando muestra el informe:

```bash
python practice/check.py m05/api-tests --show api-accepts-zero
```

## Resumen

Prueba una API en el mismo proceso con un cliente, y comprueba el estado exacto y el cuerpo. Escribe un caso para cada tipo de respuesta y deja los muchos casos a las pruebas de las reglas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Probar una línea de comandos](../command-line-tests/README.es.md) · [Siguiente: Contratos entre capas](../contract-between-layers/README.es.md)
