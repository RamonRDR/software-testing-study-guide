# Evaluar la salud de una suite

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Evaluar una suite por los defectos que detecta, su coste y la confianza que genera

## Prerrequisitos

[Suites lentas](../slow-suites/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

El número de pruebas no dice si una suite es buena, y la cobertura tampoco. Haz tres preguntas y responde a cada una con algo que ejecutaste:

1. **Defectos.** ¿Qué errores detecta, y cuáles sobreviven? Mira los defectos plantados y los reales que se escaparon.
2. **Coste.** ¿Cuánto tarda? ¿Cuántas pruebas deben cambiar cuando cambia una regla?
3. **Confianza.** Cuando está en rojo, ¿hay un defecto? Cuando está en verde, ¿se comprobó de verdad la regla que dice el nombre de cada prueba? ¿Las pruebas pasan en cualquier orden?

No existe una nota única que junte las tres. Una suite puede ser rápida y no detectar nada, o detectarlo todo y ser tan lenta que nadie la ejecuta. Las respuestas deben terminar en una decisión: qué reforzar, qué juntar, qué eliminar.

## Ejemplos

Esta suite de `Stock` tiene cinco pruebas en verde:

```python
# from practice/m07/suite-health/start/test_stock.py
@pytest.fixture
def stock():
    time.sleep(0.05)  # Give the stock time to get ready.
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.mark.parametrize(("amount", "left"), [(2, 8), (3, 7), (4, 6)])
def test_remove_takes_units(stock, amount, left):
    stock.remove("CAB-001", amount)
    assert stock.get("CAB-001").quantity == left


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 1, "MOU-001": 4})


def test_to_restock(stock):
    assert "MOU-001" in stock.to_restock()
```

Mide el tiempo y después planta los defectos:

```bash
python -m pytest -q --durations=3 practice/m07/suite-health/start
python practice/check.py m07/suite-health
```

## Resultados esperados

La salida de una ejecución, con tiempos que cambian en cada computadora:

```text
.....                                                                    [100%]
============================= slowest 3 durations ==============================
0.05s setup    practice/m07/suite-health/start/test_stock.py::test_remove_takes_units[2-8]
0.05s setup    practice/m07/suite-health/start/test_stock.py::test_remove_takes_units[3-7]
0.05s setup    practice/m07/suite-health/start/test_stock.py::test_remove_takes_units[4-6]
5 passed in 0.27s
```

```text
$ python practice/check.py m07/suite-health
Tests that pass on the correct code: 5
caught  remove-ignores-amount: remove always takes one unit
MISSED  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
MISSED  restock-always: every product needs restock
Planted defects caught: 1 of 3
```

Las tres respuestas, con la evidencia:

| Pregunta | Evidencia | Lectura |
|---|---|---|
| Defectos | 1 de 3 detectado | Dos reglas pueden romperse sin ningún aviso |
| Coste | `setup` tarda 0.05 s en cada prueba | La fixture duerme para nada: un `Stock` está listo en cuanto se crea |
| Confianza | `test_refused_order_changes_nothing` pasa cuando el pedido cambia las existencias | El nombre promete más de lo que la prueba comprueba |

El número cinco también engaña. Tres de las pruebas son el mismo caso con otras cantidades, así que detectan los mismos defectos.

## Errores comunes

Responder por opinión: "la suite es buena" necesita un comando y su resultado. Añadir pruebas para subir un número. Juzgar a quien la escribió, y no a la suite: esta pudo ser correcta para una regla antigua. Intentar arreglarlo todo a la vez: empieza por el defecto que costaría más caro.

## Seguridad

Antes de eliminar una prueba que parece inútil, averigua para qué defecto se escribió, por su nombre o por el historial del proyecto. Elimínala solo después de ver que las demás detectan ese defecto.

## Actividad guiada

Mejora la suite de `practice/m07/suite-health/start` hasta que cada una de las tres respuestas sea mejor. Decide qué hacer con:

1. la pausa en la fixture;
2. los tres casos de `test_remove_takes_units`;
3. la prueba cuyo nombre promete demasiado;
4. `test_to_restock`, que también pasa si todos los productos necesitan reposición.

```bash
python practice/check.py m07/suite-health
```

El verificador también ejecuta esta suite en orden inverso. Al final, completa otra vez la tabla con tu nueva evidencia y escribe una frase para un colega: ¿se puede confiar en esta suite, y para qué? Compara con la [respuesta](../answers/README.es.md#evaluar-la-salud-de-una-suite).

## Resumen

Defectos detectados, coste y confianza, cada uno con evidencia, y después una decisión. El próximo módulo usa estas respuestas para cambiar código y pruebas con menos riesgo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Suites lentas](../slow-suites/README.es.md)
