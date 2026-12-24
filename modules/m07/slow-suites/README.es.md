# Suites lentas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Medir las pruebas más lentas y reducir el tiempo sin perder protección

## Prerrequisitos

[Pruebas que dependen del orden](../order-dependence/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Una suite lenta se ejecuta menos veces, y un defecto detectado más tarde cuesta más. Pero lo que suponemos sobre qué es lento suele ser falso, así que mide primero. La opción `--durations=3` muestra los tres pasos más lentos y dice si el tiempo se fue en la prueba (`call`), en su preparación (`setup`) o en su limpieza (`teardown`).

Por lo general, unas pocas pruebas gastan la mayor parte del tiempo. Para cada una, pregunta qué está esperando:

- **Una pausa de verdad.** Pasa la espera como parámetro y compruébala en lugar de esperarla.
- **Un proceso, un archivo o una base** que la regla no necesita. Prueba la regla en un nivel más bajo y conserva una prueba de la conexión real.
- **Una preparación costosa que se repite en cada prueba.** Un alcance mayor de la fixture ayuda cuando nada la modifica, como en M03.

Borrar u omitir una prueba también es rápido, pero entonces un defecto puede pasar. Después de cada cambio, comprueba que la suite todavía detecta los mismos defectos.

## Ejemplos

`send_with_retries` espera entre los intentos. Dos de estas pruebas comprueban la misma regla: una espera de verdad, y la otra pasa una función que solo anota las pausas:

```python
# practice/m07/slow-suites/example/test_retries.py
import time

import pytest


def send_with_retries(send, wait=time.sleep):
    """Try to send three times, with a pause between the attempts."""
    for pause in (0.05, 0.1):
        try:
            return send()
        except OSError:
            wait(pause)
    return send()


def broken_send():
    raise ConnectionRefusedError("server is down")


def test_gives_up_after_three_attempts_slow():
    with pytest.raises(ConnectionRefusedError):
        send_with_retries(broken_send)


def test_gives_up_after_three_attempts_fast():
    pauses = []
    with pytest.raises(ConnectionRefusedError):
        send_with_retries(broken_send, wait=pauses.append)
    assert pauses == [0.05, 0.1]


def test_sends_once_when_the_server_works():
    assert send_with_retries(lambda: "sent") == "sent"
```

```bash
python -m pytest -q --durations=3 practice/m07/slow-suites/example
```

## Resultados esperados

Esta es la salida de una ejecución. Los tiempos cambian en cada computadora, así que compara la proporción, y no los números:

```text
...                                                                      [100%]
============================= slowest 3 durations ==============================
0.15s call     practice/m07/slow-suites/example/test_retries.py::test_gives_up_after_three_attempts_slow

(2 durations < 0.005s hidden.  Use -vv to show these durations.)
3 passed in 0.17s
```

Una prueba gasta casi todo el tiempo. Las otras dos quedan por debajo de 0.005 segundos, y pytest las oculta. La versión rápida de la misma prueba también es más fuerte: comprueba la duración de las pausas, y la lenta solo las espera. Aquí la lenta se puede eliminar.

Sin la opción, el resultado es el de siempre:

```text
$ python -m pytest -q practice/m07/slow-suites/example
...                                                                      [100%]
3 passed in 0.16s
```

## Errores comunes

Mejorar una prueba de 0.01 segundos porque es fácil, cuando otra tarda dos segundos. Reemplazar todo por dobles: la suite es rápida, y nadie comprueba que las partes reales encajan. Ampliar el alcance de una fixture que las pruebas modifican: ganas tiempo y una dependencia del orden. Medir una sola vez: la primera ejecución puede incluir un trabajo que las siguientes no repiten.

## Seguridad

Antes de sustituir un proceso o una base, averigua qué defecto muestra solo el real. Haz esa comprobación con la versión lenta todavía presente, para poder comparar.

## Actividad guiada

Alguien pensó que esta suite era lenta y omitió dos pruebas. Cada una inicia un nuevo proceso de Python:

```python
# from practice/m07/slow-suites/start/test_refusals.py
@pytest.fixture
def run(tmp_path):
    """Run a command in a new process. Return its code, output and errors."""
    def run(*arguments):
        result = subprocess.run(
            [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), *arguments],
            capture_output=True, text=True, encoding="utf-8", timeout=30)
        return result.returncode, result.stdout, result.stderr
    return run


def test_list_of_an_empty_stock(run):
    assert run("list") == (0, "", "")


@pytest.mark.skip(reason="slow")
def test_remove_refuses_an_unknown_product(run):
    assert run("remove", "KEY-001", "1") == (1, "", "error: KEY-001 is not in the stock\n")


@pytest.mark.skip(reason="slow")
def test_receive_refuses_an_unknown_product(run):
    assert run("receive", "KEY-001", "1") == (1, "", "error: KEY-001 is not in the stock\n")
```

Mídela y después ejecuta el verificador, que no acepta pruebas omitidas:

```bash
python -m pytest -q --durations=3 practice/m07/slow-suites/start
python practice/check.py m07/slow-suites
```

Recupera las dos pruebas y reduce el número de procesos. `main`, de `stockroom.cli`, ejecuta un comando en el proceso actual y devuelve su código de salida, y `capsys` lee lo que imprimió. El verificador planta tres defectos. Si usas solo `main`, uno de ellos sobrevive: ¿cuál, y por qué? Termina con los tres detectados y con un solo proceso iniciado. Compara con la [respuesta](../answers/README.es.md#suites-lentas).

## Resumen

Mide, empieza por la más lenta, quita la espera o el nivel que la regla no necesita y conserva una prueba de la conexión real. La demostración es un tiempo menor con los mismos defectos detectados.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Pruebas que dependen del orden](../order-dependence/README.es.md) · [Siguiente: Evaluar la salud de una suite](../suite-health/README.es.md)
