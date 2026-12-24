# Dependencias como parámetros

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Recibir una dependencia por parámetro para que la prueba la reemplace sin patch

## Prerrequisitos

[Tipos de dobles](../kinds-of-doubles/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Una dependencia es algo que una función necesita para hacer su trabajo: un servidor de correo, una lista de precios, un reloj. Cuando la función la busca por su cuenta, la prueba no tiene una forma fácil de reemplazarla. Compara `notify` con la función que la llama:

```python
# from stockroom/alerts.py
def daily_alert(stock, history):
    """Notify the buyer named in STOCKROOM_BUYER by e-mail."""
    buyer = os.environ.get("STOCKROOM_BUYER", "buyer@example.com")

    def send(subject, text):
        send_mail(buyer, subject, text)

    return notify(stock, send, history, date.today())
```

`daily_alert` encuentra por su cuenta el comprador, la función de correo y la fecha. `notify` lo recibe todo, así que a la prueba le basta con pasar otra cosa. Esto se llama inyección de dependencias, y en Python no exige ninguna biblioteca: una función es un valor y puede ser un argumento, como un número.

Las decisiones quedan en la función que recibe. La que busca se vuelve corta y tiene poco que probar.

## Ejemplos

`restock_cost` necesita un precio, pero no le importa de dónde viene:

```python
# practice/m04/dependencies-as-parameters/example/test_cost.py
from stockroom.rules import Product

PRICES = {"CAB-001": 3, "MOU-001": 12}


def restock_cost(product, amount, price_of):
    """Return what amount units cost. price_of receives the SKU."""
    return amount * price_of(product.sku)


def test_cost_multiplies_the_price_by_the_amount():
    mouse = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
    assert restock_cost(mouse, 10, PRICES.get) == 120
```

En producción, `price_of` podría consultar un servicio. Aquí es el método `get` de un diccionario, pasado sin paréntesis: `PRICES.get` es la propia función, mientras que `PRICES.get("MOU-001")` ya sería el número.

```bash
python -m pytest -q practice/m04/dependencies-as-parameters/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m04/dependencies-as-parameters/example
.                                                                        [100%]
1 passed in 0.01s
```

10 unidades a 12 cada una cuestan 120. La prueba controla el precio porque la función lo pide como parámetro.

## Errores comunes

"TypeError: 'int' object is not callable": pasaste el resultado de una función, y no la función. Pasar una dependencia que nadie reemplaza: una regla pura como `needs_restock` se puede llamar directamente. Añadir un parámetro como `testing=True`: así la prueba recorre un camino distinto del real. Reemplaza la dependencia y deja igual el camino.

## Seguridad

La inyección hace más difíciles los accidentes, porque la prueba decide qué se llama. Un valor por defecto reduce esa protección: si un parámetro `send` tuviera por defecto la función real de correo, una prueba que lo olvidara intentaría enviar un mensaje.

## Actividad guiada

La carpeta `practice/m04/dependencies-as-parameters/start` tiene una prueba de `notify`, con un día en `DAY` y un inventario con 3 ratones, por debajo del punto de reposición:

```python
# from practice/m04/dependencies-as-parameters/start/test_alerts.py
class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return sku in self.sent

    def record(self, sku, day):
        self.sent.add(sku)


def test_the_message_lists_the_product():
    messages = []

    def send(subject, text):
        messages.append((subject, text))

    assert notify(make_stock(), send, FakeHistory(), DAY) == ["MOU-001"]
    assert messages == [("Products to restock: 1", "MOU-001")]
```

Solo comprueba un mensaje que llega. Ejecuta el verificador para ver el defecto que pasa sin ser encontrado:

```bash
python practice/check.py m04/dependencies-as-parameters
```

Es difícil encontrar un servidor real que falle cuando se lo pides, pero aquí `send` es un parámetro. Añade una segunda prueba. Llama a `notify` con un `send` que lanza `ConnectionRefusedError("server is down")` y después otra vez, el mismo día y con el mismo historial, con un `send` que funciona. ¿Qué debe devolver cada llamada? `ConnectionRefusedError` es un tipo de `OSError`, así que `notify` lo trata. Ejecuta de nuevo el verificador y compara con la [respuesta](../answers/README.es.md#dependencias-como-parámetros).

## Resumen

Recibe como parámetro lo que viene de fuera. La prueba pasa algo simple en su lugar y hasta puede elegir cuándo falla.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tipos de dobles](../kinds-of-doubles/README.es.md) · [Siguiente: Fakes escritos a mano](../hand-written-fakes/README.es.md)
