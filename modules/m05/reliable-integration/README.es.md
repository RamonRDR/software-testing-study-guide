# Pruebas de integración rápidas y fiables

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar pruebas lentas y eliminar la dependencia de red, reloj y estado compartido

## Prerrequisitos

[Contratos entre capas](../contract-between-layers/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

La gente deja de ejecutar una suite que tarda y deja de creer en una que falla sin motivo. Las pruebas de integración corren los dos riesgos, porque tocan cosas fuera del código. Una prueba fiable controla todo lo que puede cambiar su resultado:

- Red: otra computadora puede estar lenta o no disponible. Pasa una función que ocupe el lugar de la llamada real.
- Reloj: la fecha es distinta cada día. Pasa una fecha fija.
- Estado compartido: datos que dejó otra prueba. Da a cada prueba su propio archivo o base.

El reloj puede engañar incluso en una prueba corta:

```python
notify(stock, send, history, date.today())
assert notify(stock, send, history, date.today()) == []
```

Si la medianoche llega entre las dos líneas, la segunda llamada ve otro día, y la prueba falla. La siguiente ejecución pasa, y nadie descubre el motivo.

Lo que queda todavía puede ser lento, como una prueba que inicia un proceso. Márcala con `slow`, el marcador de M01. Mientras programas, ejecuta las rápidas. Antes de entregar el trabajo, ejecútalas todas.

## Ejemplos

La misma comprobación a dos velocidades. La segunda inicia un proceso de verdad, con un límite de 30 segundos para no esperar sin fin:

```python
# practice/m05/reliable-integration/example/test_list.py
import subprocess
import sys

import pytest

from stockroom.cli import main


def test_list_in_this_process(tmp_path, capsys):
    assert main(["--db", str(tmp_path / "stock.db"), "list"]) == 0
    assert capsys.readouterr().out == ""


@pytest.mark.slow
def test_list_in_a_new_process(tmp_path):
    result = subprocess.run(
        [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), "list"],
        capture_output=True, text=True, encoding="utf-8", timeout=30)
    assert (result.returncode, result.stdout) == (0, "")
```

```bash
python -m pytest -q -m "not slow" practice/m05/reliable-integration/example
python -m pytest -q -m slow practice/m05/reliable-integration/example
```

## Resultados esperados

```text
$ python -m pytest -q -m "not slow" practice/m05/reliable-integration/example
.                                                                        [100%]
1 passed, 1 deselected in 0.02s
```

```text
$ python -m pytest -q -m slow practice/m05/reliable-integration/example
.                                                                        [100%]
1 passed, 1 deselected in 0.06s
```

Cada comando ejecutó una prueba y dejó fuera la otra, lo que aparece como `deselected`. Sin `-m`, se ejecutan las dos.

## Errores comunes

Ejecutar de nuevo una prueba hasta que pase: la causa sigue ahí. Usar `time.sleep` para esperar algo: es lento cuando la espera es demasiado larga, y falla cuando es demasiado corta. Marcar con `slow` una prueba que solo falla a veces: el marcador trata del tiempo, no de la confianza. No ejecutar nunca las lentas: al menos un lugar, como las comprobaciones automáticas del proyecto, debe ejecutar la suite completa.

## Seguridad

Una prueba que depende de la red también puede tener un efecto fuera, como enviar un mensaje a una persona real. Aquí, `daily_alert` se niega a funcionar sin un servidor de correo configurado. No configures uno para que pase una prueba.

## Actividad guiada

Esta suite falla en tu entorno, porque `daily_alert` intenta enviar un correo:

```python
# practice/m05/reliable-integration/start/test_alerts.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.alerts import daily_alert
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture(scope="module")
def history():
    with closing(sqlite3.connect(":memory:")) as connection:
        yield SqliteHistory(connection)


@pytest.fixture
def stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


def test_alert_is_recorded(stock, history):
    daily_alert(stock, history)
    assert history.was_sent("MOU-001", date.today())


def test_alert_is_not_repeated(stock, history):
    assert daily_alert(stock, history) == []
```

Ejecuta el verificador, sin configurar un servidor de correo:

```bash
python practice/check.py m05/reliable-integration
```

Reescribe la suite con `notify(stock, send, history, today)`, la función que llama `daily_alert`. Elimina las tres dependencias: la red, el reloj y el historial compartido. Conserva SQLite, porque es la parte que quieres integrar. Las pruebas deben demostrar que un producto no se repite el mismo día y que se envía otra vez al día siguiente. La segunda prueba no se podría escribir con `daily_alert`. ¿Por qué?

El verificador también ejecuta la suite en orden inverso. Compara con la [respuesta](../answers/README.es.md#pruebas-de-integración-rápidas-y-fiables).

## Resumen

Elimina de la prueba la red, el reloj y el estado compartido, y conserva la integración que quieres comprobar. Marca lo que siga siendo lento y asegúrate de que alguien lo ejecute. Cuando aparezca un fallo, el próximo módulo muestra cómo ir del informe a la causa.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Contratos entre capas](../contract-between-layers/README.es.md)
