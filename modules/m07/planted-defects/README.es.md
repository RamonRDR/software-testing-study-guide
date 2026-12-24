# Evaluar la suite con defectos plantados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Plantar defectos pequeños en una copia del código y reforzar las pruebas que no los detectan

## Prerrequisitos

[Lo que la cobertura no demuestra](../what-coverage-misses/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Para saber si una suite nota un defecto, pon uno ahí y observa. Eso es un defecto plantado: un cambio pequeño, en una copia del código, que rompe una regla. Si una prueba falla, la suite lo detectó. Si todo pasa, el defecto sobrevivió.

Un buen defecto plantado es un error que una persona cometería: `<` en lugar de `<=`, una condición que desaparece, un valor fijo, una línea eliminada. Planta uno a la vez, o no sabrás cuál de ellos notó la prueba.

Cuando un defecto sobrevive, pregunta qué regla rompe:

- La regla existe, y ninguna prueba la comprueba. Escribe la prueba.
- Nadie prometió ese comportamiento, o el resultado es igual para cualquier entrada. Entonces no hace falta ninguna prueba.

El verificador que usas desde M00 hace este trabajo con defectos elegidos a mano. Hay herramientas que crean los cambios por su cuenta y ejecutan la suite para cada uno. Eso se llama prueba de mutación. Tarda mucho, y su resultado necesita la misma lectura.

## Ejemplos

Esta prueba guarda un inventario, lo carga de nuevo y compara los productos:

```python
# practice/m07/planted-defects/example/test_storage.py
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save

CABLE = Product("CAB-001", "Cabo único", quantity=10, reorder_point=4)


def test_load_returns_what_was_saved(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([CABLE]), path)
    assert load(path).products() == [CABLE]
```

Para plantar a mano, haz una copia del proyecto junto a la carpeta de la guía y trabaja solo en ella:

```bash
python -c "import shutil; shutil.copytree('.', '../../planted')"
cd ../../planted
```

En la copia, abre `stockroom/storage.py` y busca este fragmento:

```python
# from stockroom/storage.py
    text = json.dumps([asdict(product) for product in stock.products()],
                      ensure_ascii=False, indent=2)
```

Cambia `ensure_ascii=False` por `ensure_ascii=True`, guarda y ejecuta la prueba en la copia:

```bash
python -m pytest -q practice/m07/planted-defects/example/test_storage.py
```

## Resultados esperados

En la copia, con el defecto, la prueba pasa:

```text
.                                                                        [100%]
1 passed in 0.03s
```

El defecto sobrevivió. `load` entiende las dos formas, así que los productos vuelven iguales. Pero, en el archivo, `Cabo único` se convirtió en `Cabo \u00fanico`, y quien lo abre no puede leer bien el nombre. Esa es una regla del proyecto que esta suite no prueba:

```python
# from practice/m07/planted-defects/example/test_readable_file.py
def test_accents_are_readable_in_the_file(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([CABLE]), path)
    assert "Cabo único" in path.read_text(encoding="utf-8")
```

Ya está en la misma carpeta. En la copia, `python -m pytest -q --tb=no practice/m07/planted-defects/example` ejecuta las dos pruebas, y la nueva detecta el defecto:

```text
F.                                                                       [100%]
=========================== short test summary info ============================
FAILED practice/m07/planted-defects/example/test_readable_file.py::test_accents_are_readable_in_the_file
1 failed, 1 passed in 0.03s
```

Deshaz el cambio antes de plantar el siguiente. Dos más, ensayados de la misma manera:

| Cambio en la copia | Resultado | Lectura |
|---|---|---|
| `stock.products()` pasa a `stock.products()[1:]` | Detectado | Se pierde el primer producto, y la primera prueba lo nota |
| `indent=2` pasa a `indent=None` | Sobrevivió | Nadie prometió cuántos espacios tiene el archivo. No hace falta ninguna prueba |

En el proyecto original, las dos pruebas pasan:

```text
$ python -m pytest -q practice/m07/planted-defects/example
..                                                                       [100%]
2 passed in 0.02s
```

## Errores comunes

Plantar en el archivo original y olvidar deshacerlo. Plantar algo que impide el import, como un error de sintaxis: todas las pruebas fallan, y no aprendes nada. Escribir una prueba para cada superviviente sin preguntar qué regla rompe: las pruebas de detalles dificultan todo cambio futuro. Usar el número de defectos detectados como nota: depende de los defectos que elegiste.

## Seguridad

Trabaja siempre en una copia, o haz un commit antes. Al terminar, vuelve a la carpeta `stockroom` de la guía y borra `planted`. En un proyecto con una base o un servicio de verdad, comprueba que la copia no use la misma configuración.

## Actividad guiada

El verificador hace lo mismo. Cada defecto es una entrada de `practice/defects.json`, como esta:

```json
{
  "file": "stockroom/storage.py",
  "description": "save writes accented letters as codes",
  "old": "ensure_ascii=False",
  "new": "ensure_ascii=True"
}
```

Y esta función de `practice/check.py` lo pone en la copia:

```python
# from practice/check.py
def plant(source, defect):
    """Return the source with the defect, which must fit in exactly one place."""
    if source.count(defect["old"]) != 1:
        raise CheckError("the defect does not match " + target(defect)
                         + ". Restore that file and try again.")
    return source.replace(defect["old"], defect["new"])
```

¿Por qué exige exactamente un lugar? Ahora mira esta suite del historial de alertas, en `practice/m07/planted-defects/start`:

```python
# from practice/m07/planted-defects/start/test_history.py
def test_history_remembers_an_alert(history):
    assert not history.was_sent("CAB-001", FRIDAY)
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", FRIDAY)
```

Y el código que prueba:

```python
# from stockroom/database.py
    def was_sent(self, sku, day):
        """Tell whether this product had an alert on this day."""
        return self._connection.execute(
            "SELECT 1 FROM alerts WHERE sku = ? AND day = ?",
            (sku, day.isoformat())).fetchone() is not None

    def record(self, sku, day):
        """Remember the alert. Recording it twice changes nothing."""
        with self._connection:
            self._connection.execute("INSERT OR IGNORE INTO alerts VALUES (?, ?)",
                                     (sku, day.isoformat()))
```

Anota tres cambios pequeños en este código que romperían una promesa. Plántalos a mano en una copia, uno a la vez, y anota cuáles sobreviven. Después refuerza la suite en la carpeta `start` del proyecto original y usa el verificador, que tiene sus propios tres defectos:

```bash
python practice/check.py m07/planted-defects
```

Compara con la [respuesta](../answers/README.es.md#evaluar-la-suite-con-defectos-plantados).

## Resumen

Planta un defecto pequeño en una copia, ejecuta las pruebas y lee el superviviente: o falta una prueba, o nadie prometió ese comportamiento.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Lo que la cobertura no demuestra](../what-coverage-misses/README.es.md) · [Siguiente: Pruebas inestables](../flaky-tests/README.es.md)
