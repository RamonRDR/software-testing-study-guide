# Fakes escritos a mano

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir un fake pequeño que se comporta como la dependencia real para la regla probada

## Prerrequisitos

[Dependencias como parámetros](../dependencies-as-parameters/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Un fake es una versión pequeña y funcional de una dependencia. Lo escribes cuando la prueba necesita memoria: lo que una llamada guarda, otra debe encontrarlo.

El fake no tiene que hacer todo lo que hace la dependencia real. Tiene que coincidir con ella en lo que importa para la regla probada. Aquí la regla es "una vez al día para cada producto", así que un historial debe distinguir dos cosas: el producto y el día.

Si el fake es más simple que la regla, pueden pasar dos cosas malas. Un programa correcto falla, o un defecto pasa porque el fake no lo ve.

## Ejemplos

Este fake olvida el día. `THURSDAY` y `FRIDAY` son dos fechas seguidas:

```python
# from practice/m04/hand-written-fakes/example/test_simple_fake.py
class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return sku in self.sent

    def record(self, sku, day):
        self.sent.add(sku)


def ignore(subject, text):
    pass


def test_the_same_product_is_not_sent_twice_on_one_day():
    history = FakeHistory()
    assert notify(make_stock(), ignore, history, THURSDAY) == ["MOU-001"]
    assert notify(make_stock(), ignore, history, THURSDAY) == []


def test_the_product_is_sent_again_on_the_next_day():
    history = FakeHistory()
    assert notify(make_stock(), ignore, history, THURSDAY) == ["MOU-001"]
    assert notify(make_stock(), ignore, history, FRIDAY) == ["MOU-001"]
```

```bash
python -m pytest -q --tb=short practice/m04/hand-written-fakes/example
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m04/hand-written-fakes/example
.F                                                                       [100%]
=================================== FAILURES ===================================
________________ test_the_product_is_sent_again_on_the_next_day ________________
practice/m04/hand-written-fakes/example/test_simple_fake.py:40: in test_the_product_is_sent_again_on_the_next_day
    assert notify(make_stock(), ignore, history, FRIDAY) == ["MOU-001"]
E   AssertionError: assert [] == ['MOU-001']
E     
E     Right contains one more item: 'MOU-001'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED practice/m04/hand-written-fakes/example/test_simple_fake.py::test_the_product_is_sent_again_on_the_next_day
1 failed, 1 passed in 0.02s
```

`notify` es correcta. Pasó `FRIDAY` a `was_sent`, pero el fake lo ignoró y respondió que el producto ya se había enviado. Cuando falla una prueba con un fake, hay dos sospechosos: el código y el fake.

## Errores comunes

Arreglar el programa por culpa de un fake equivocado: primero compara el fake con la dependencia real. Copiar la regla dentro del fake: si él decidiera cuándo se puede enviar una alerta, la prueba comprobaría el fake. Dejar que el fake crezca hasta necesitar sus propias pruebas: en ese punto, usa la dependencia real, como SQLite en un archivo temporal.

## Seguridad

Un fake que recibe datos reales también puede guardarlos. Llénalo solo con productos y direcciones inventados.

## Actividad guiada

En `practice/m04/hand-written-fakes/start/test_history.py` está el mismo `FakeHistory`, y solo la prueba del mismo día. Ejecuta el verificador:

```bash
python practice/check.py m04/hand-written-fakes
```

El defecto que pasa sin ser encontrado registra el día como texto, mientras que `notify` pregunta con una fecha. En producción, la alerta se repetiría.

1. Añade la prueba del día siguiente y ejecuta el verificador. ¿Qué dice, aunque el programa sea correcto?
2. Corrige el fake para que recuerde juntos el producto y el día, y ejecuta de nuevo el verificador.

¿Por qué ahora la prueba del mismo día encuentra el defecto? Compara con la [respuesta](../answers/README.es.md#fakes-escritos-a-mano).

## Resumen

Un buen fake es pequeño, pero coincide con la dependencia real en todo lo que usa la regla. Lo que el fake ignora, la prueba no puede verlo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Dependencias como parámetros](../dependencies-as-parameters/README.es.md) · [Siguiente: Reemplazar valores con monkeypatch](../monkeypatch/README.es.md)
