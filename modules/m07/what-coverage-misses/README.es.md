# Lo que la cobertura no demuestra

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Mostrar un defecto que sobrevive a una suite con cobertura total

## Prerrequisitos

[Cobertura de líneas y ramas](../line-and-branch-coverage/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

La cobertura registra lo que se ejecutó. No registra si una prueba notaría un resultado equivocado. Por eso una suite puede ejecutar todas las líneas y todas las ramas, mostrar 100% y aun así dejar pasar un defecto.

Los motivos comunes son cuatro:

- La prueba no comprueba el resultado, o comprueba solo una parte.
- Los valores elegidos dan el mismo resultado con y sin el defecto.
- Una decisión cabe en una línea, como `"ship" if paid else "hold"`. La herramienta ve una línea ejecutada, y no las dos respuestas.
- Falta una regla en el código. Una línea que nadie escribió no puede aparecer como ausente.

Una cobertura baja es un aviso fiable: ese código no se probó. Una cobertura alta no demuestra lo contrario.

## Ejemplos

Esta suite prueba `days_left`, que divide las existencias entre las unidades que salen cada día:

```python
# practice/m07/what-coverage-misses/example/test_forecast.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_days_left():
    assert days_left(CABLE, 5) == 2


def test_daily_use_must_be_positive():
    with pytest.raises(ValueError, match="greater than 0"):
        days_left(CABLE, 0)


def test_daily_use_must_be_a_number():
    with pytest.raises(TypeError, match="must be a number"):
        days_left(CABLE, "5")
```

```bash
python -m pytest -q --cov=stockroom.forecast --cov-branch --cov-report= practice/m07/what-coverage-misses/example
python -m coverage report --show-missing
```

## Resultados esperados

```text
$ python -m pytest -q --cov=stockroom.forecast --cov-branch --cov-report= practice/m07/what-coverage-misses/example
...                                                                      [100%]
3 passed in 0.05s
```

```text
$ python -m coverage report --show-missing
Name                    Stmts   Miss Branch BrPart  Cover   Missing
-------------------------------------------------------------------
stockroom/forecast.py       6      0      4      0   100%
-------------------------------------------------------------------
TOTAL                       6      0      4      0   100%
```

No falta nada, y aun así la suite acepta un defecto. Si `/` se convirtiera en `//`, que descarta la fracción, las tres pruebas pasarían, porque 10 entre 5 da un número entero:

```pycon
>>> 10 / 5, 10 // 5
(2.0, 2)
>>> 10 / 4, 10 // 4
(2.5, 2)
```

Con un uso diario de 4, la prueba esperaría 2.5 y encontraría el defecto. La tabla sería la misma de antes. Lo que cambió fue el valor, y la cobertura no mira los valores.

## Errores comunes

Fijar un porcentaje como meta: la gente empieza a escribir pruebas que ejecutan código y no comprueban nada. Tomar 100% como el final del trabajo: es el momento de mirar los valores y cada `assert`. Ignorar la cobertura porque demuestra poco: lo que muestra como ausente sigue ausente. Copiar el resultado del código en el `assert`: así la prueba también está de acuerdo con el defecto.

## Seguridad

Un número alto puede dar una falsa confianza justo donde un error cuesta caro, como en el dinero o los permisos. En un informe, di qué reglas se comprobaron y no presentes el porcentaje como una garantía.

## Actividad guiada

`decide_order` tiene cuatro respuestas. Esta suite prueba dos de ellas:

```python
# practice/m07/what-coverage-misses/start/test_orders.py
from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_paid_order_ships():
    assert decide_order(CABLE, 3, paid=True, backorder_allowed=False) == "ship"


def test_order_above_the_stock_waits():
    assert decide_order(CABLE, 11, paid=True, backorder_allowed=True) == "backorder"
```

Antes de ejecutarla, anota la cobertura que esperas. Después mide y ejecuta el verificador:

```bash
python -m pytest -q --cov=stockroom.orders --cov-branch --cov-report= practice/m07/what-coverage-misses/start
python -m coverage report --show-missing
python practice/check.py m07/what-coverage-misses
```

Compara la tabla con el número de defectos encontrados. Esta es la parte de `decide_order` que decide:

```python
# from stockroom/orders.py
    if amount <= product.quantity:
        return "ship" if paid else "hold"
    return "backorder" if backorder_allowed else "reject"
```

Explica por qué la tabla no muestra las respuestas que faltan. Después escribe las pruebas que encuentran los tres defectos y mide otra vez. Compara con la [respuesta](../answers/README.es.md#lo-que-la-cobertura-no-demuestra).

## Resumen

La cobertura muestra lo que no se ejecutó. Solo un buen valor y un `assert` completo muestran que un resultado equivocado se notaría. La próxima lección mide exactamente eso.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Cobertura de líneas y ramas](../line-and-branch-coverage/README.es.md) · [Siguiente: Evaluar la suite con defectos plantados](../planted-defects/README.es.md)
