# Archivos temporales con tmp_path

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Probar código que lee y escribe archivos sin tocar datos reales

## Prerrequisitos

[Compartir fixtures con conftest.py](../conftest/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Una prueba que escribe en un lugar fijo, como `stock.json` en la carpeta actual, puede reemplazar un archivo real. Además, deja el archivo ahí, y la siguiente ejecución ya no empieza de cero.

pytest ya ofrece una fixture para esto: `tmp_path`. Da a cada prueba una carpeta nueva y vacía, como un objeto `Path` de la biblioteca estándar de Python. Con `tmp_path / "stock.json"` obtienes la ruta de un archivo dentro de ella.

Para que funcione, el código debe aceptar la ruta como argumento. En Stockroom, `save(stock, path)` escribe un inventario en un archivo JSON, y `load(path)` lo vuelve a leer.

## Ejemplos

```python
# practice/m03/tmp-path/example/test_files.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save


def test_save_replaces_the_file(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("old content", encoding="utf-8")
    save(Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)]), path)
    assert load(path).get("CAB-001").quantity == 10


def test_load_refuses_a_broken_file(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("not json", encoding="utf-8")
    with pytest.raises(ValueError, match="stock.json is not a valid stock file"):
        load(path)


def test_each_test_starts_with_an_empty_folder(tmp_path):
    assert list(tmp_path.iterdir()) == []
```

Las dos primeras pruebas usan el mismo nombre de archivo, y ninguna ve el archivo de la otra. Para probar un archivo no válido, escribe tú su texto: así la prueba muestra qué tiene de malo.

```bash
python -m pytest -q practice/m03/tmp-path/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m03/tmp-path/example
...                                                                      [100%]
3 passed in 0.02s
```

La tercera prueba confirma que su carpeta está vacía, aunque dos pruebas ya escribieron archivos.

## Errores comunes

Comprobar solo que el archivo existe: un archivo vacío también pasaría. Comparar solo lo que devuelve `load`: si `save` y `load` cometen el mismo error, o si uno deshace lo que hizo el otro, el archivo puede estar mal y la prueba sigue pasando. Omitir `encoding="utf-8"` al leer o escribir texto: el resultado puede depender del sistema. Construir la ruta con texto y barras: `tmp_path / "nombre"` funciona en cualquier sistema.

## Seguridad

Por defecto, pytest guarda las carpetas temporales de las tres últimas ejecuciones, para que puedas mirar un archivo después de un fallo. Es una razón más para no poner datos reales en una prueba. No apuntes la opción `--basetemp` a una carpeta con archivos tuyos: pytest borra esa carpeta antes de empezar.

## Actividad guiada

Esta prueba compara solo la cantidad:

```python
# practice/m03/tmp-path/start/test_storage.py
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save

MOUSE = Product("MOU-001", "Ratón óptico", quantity=8, reorder_point=5)


def test_load_returns_what_was_saved(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([MOUSE]), path)
    assert load(path).get("MOU-001").quantity == 8
```

El verificador muestra dos defectos que no encuentra. En uno, `save` siempre escribe 0 como punto de reposición. En el otro, escribe las letras con acento como códigos, y el archivo se vuelve difícil de leer para una persona:

```bash
python practice/check.py m03/tmp-path
```

Cambia la prueba para que compare el producto completo y añade una segunda prueba para los acentos. ¿Por qué `load` no te ayuda a encontrar el segundo defecto? Compara con la [respuesta](../answers/README.es.md#archivos-temporales-con-tmp_path).

## Resumen

`tmp_path` da a cada prueba su propia carpeta vacía. Pasa la ruta al código, compara todos los datos y lee el propio archivo cuando su contenido forma parte de la regla.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Compartir fixtures con conftest.py](../conftest/README.es.md) · [Siguiente: Fábricas de datos](../data-factories/README.es.md)
