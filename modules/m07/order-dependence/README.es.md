# Pruebas que dependen del orden

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revelar una dependencia oculta cambiando el orden y ejecutando una prueba sola

## Prerrequisitos

[Pruebas inestables](../flaky-tests/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

M03 mostró dos pruebas que compartían un inventario, y la causa estaba a la vista al principio del archivo. En una suite más grande solo ves una prueba en rojo, y la que cambió algo pasó. Esta lección muestra cómo encontrarla.

Primero, haz que la dependencia aparezca. Una suite que siempre se ejecuta en el mismo orden puede esconderla durante años, hasta que alguien añade, quita o selecciona una prueba. Ejecútala de la última prueba a la primera, escribiendo los node IDs en ese orden.

Después ejecuta sola la prueba que falló. El resultado te dice qué buscar:

- **Pasa sola.** Otra prueba dejó algo atrás. Busca la que ensucia.
- **Falla sola.** Necesita algo que otra prueba preparó. Busca la que ayuda.

Para encontrar la otra prueba, ejecuta la que está en rojo después de la mitad de las que iban antes. Quédate con la mitad que cambia el resultado que tiene sola y divide otra vez hasta que quede una.

## Ejemplos

Estas tres pruebas comprueban el mensaje que envía `daily_alert`. La fixture `send_alert`, al principio del archivo, sustituye la función de correo y devuelve el destinatario y el asunto:

```python
# from practice/m07/order-dependence/example/test_buyer.py
def test_default_buyer(send_alert):
    assert send_alert()[0] == "buyer@example.com"


def test_other_buyer(send_alert):
    os.environ["STOCKROOM_BUYER"] = "ana@example.com"
    assert send_alert()[0] == "ana@example.com"


def test_subject(send_alert):
    assert send_alert()[1] == "Products to restock: 1"
```

Ejecútalas en el orden del archivo y después en el orden inverso:

```bash
python -m pytest -q practice/m07/order-dependence/example
python -m pytest -q --tb=short practice/m07/order-dependence/example/test_buyer.py::test_subject practice/m07/order-dependence/example/test_buyer.py::test_other_buyer practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
```

## Resultados esperados

```text
$ python -m pytest -q practice/m07/order-dependence/example
...                                                                      [100%]
3 passed in 0.01s
```

```text
$ python -m pytest -q --tb=short practice/m07/order-dependence/example/test_buyer.py::test_subject practice/m07/order-dependence/example/test_buyer.py::test_other_buyer practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
..F                                                                      [100%]
=================================== FAILURES ===================================
______________________________ test_default_buyer ______________________________
practice/m07/order-dependence/example/test_buyer.py:33: in test_default_buyer
    assert send_alert()[0] == "buyer@example.com"
E   AssertionError: assert 'ana@example.com' == 'buyer@example.com'
E     
E     - buyer@example.com
E     ? ^^^^^
E     + ana@example.com
E     ? ^^^
=========================== short test summary info ============================
FAILED practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
1 failed, 2 passed in 0.03s
```

`test_default_buyer` recibió una dirección que no menciona. Ejecútala sola y después justo detrás de una de las otras dos:

```bash
python -m pytest -q practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
python -m pytest -q --tb=no practice/m07/order-dependence/example/test_buyer.py::test_other_buyer practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
```

```text
$ python -m pytest -q practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
.                                                                        [100%]
1 passed in 0.02s
```

```text
$ python -m pytest -q --tb=no practice/m07/order-dependence/example/test_buyer.py::test_other_buyer practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
.F                                                                       [100%]
=========================== short test summary info ============================
FAILED practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
1 failed, 1 passed in 0.02s
```

Pasa sola y falla después de `test_other_buyer`, así que esa es la prueba que ensucia. Escribe en `os.environ`, que pertenece a todo el proceso, y nunca restaura el valor. El arreglo va ahí, y no en la prueba en rojo. `monkeypatch`, de M04, deshace el cambio al final:

```python
def test_other_buyer(send_alert, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    assert send_alert()[0] == "ana@example.com"
```

## Errores comunes

Corregir la prueba en rojo: muchas veces es la víctima. Hacer que la prueba del comprador por defecto borre la variable: sirve para ella, y la siguiente prueba recibe el mismo problema. Poner las pruebas en el orden que pasa, o darles nombres como `test_1` y `test_2`: la dependencia se queda. Confiar solo en el orden inverso: es un orden entre muchos, y una dependencia puede pasar en los dos.

## Seguridad

El estado que queda en el proceso es un problema pequeño. El que queda en una base o en una carpeta compartida puede borrar datos de otras personas. Si la prueba que ensucia toca algo real, detente y aíslala antes de ensayar otros órdenes.

## Actividad guiada

Esta suite pasa en su propio orden:

```python
# practice/m07/order-dependence/start/test_products.py
from stockroom.orders import decide_order
from stockroom.rules import Product, needs_restock

DEFAULTS = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}


def make_product(**changes):
    """Return a product with the default values, except for the changes."""
    DEFAULTS.update(changes)
    return Product(**DEFAULTS)


def test_empty_product_needs_restock():
    assert needs_restock(make_product(quantity=0)) is True


def test_order_without_stock_waits():
    product = make_product()
    assert decide_order(product, 1, paid=False, backorder_allowed=True) == "backorder"


def test_order_for_all_units_ships():
    product = make_product(quantity=10)
    assert decide_order(product, 10, paid=True, backorder_allowed=False) == "ship"


def test_default_product_does_not_need_restock():
    assert needs_restock(make_product()) is False
```

Ejecútala y después usa el verificador, que también prueba el orden inverso:

```bash
python -m pytest -q practice/m07/order-dependence/start
python practice/check.py m07/order-dependence
```

1. Ejecuta sola la prueba en rojo. ¿Necesita ayuda, u otra prueba ensució algo?
2. ¿Qué prueba la ayuda, y por medio de qué?
3. Encuentra dos pruebas que pasan en los dos órdenes del archivo, pero en las que la segunda falla cuando ejecutas solo esas dos, una justo después de la otra.
4. Arregla la causa y haz que cada prueba diga lo que necesita. Termina cuando el verificador acepte la suite.

Compara con la [respuesta](../answers/README.es.md#pruebas-que-dependen-del-orden).

## Resumen

Cambia el orden para ver la dependencia, ejecuta sola la prueba en rojo para saber de qué tipo es y divide las demás por la mitad para hallar con cuál comparte algo. Arregla la que comparte, y no el orden.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Pruebas inestables](../flaky-tests/README.es.md) · [Siguiente: Suites lentas](../slow-suites/README.es.md)
