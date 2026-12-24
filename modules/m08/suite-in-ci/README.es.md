# La suite en la CI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Entender cómo se ejecuta una suite en CI y reproducir localmente un fallo de CI

## Prerrequisitos

[Revisar pruebas](../reviewing-tests/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

La CI, o integración continua, ejecuta las comprobaciones de un proyecto en otra computadora cada vez que alguien propone un cambio. Esa computadora es nueva en cada ejecución: solo tiene lo que las instrucciones pusieron en ella.

Las instrucciones de esta guía están en [`quality.yml`](../../../.github/workflows/quality.yml), en la carpeta `.github/workflows` de la raíz del repositorio. En palabras, dicen:

- **Cuándo:** en un pull request hacia `main`, en cada cambio que llega a `main` y cuando alguien las inicia a mano.
- **Dónde:** cada job se ejecuta en dos sistemas. Un job es una lista de pasos en una computadora:

```yaml
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]
```

- **Primer job, `quality`:** comprobaciones que solo necesitan Python 3.12, como los enlaces y el plan de las lecciones.
- **Segundo job, `testing-smoke`:** solo empieza si el primero pasa. Crea un entorno virtual, instala las versiones de `requirements/runtime.txt`, ejecuta los ejemplos de las lecciones y después ejecuta `python -m scripts.testing_smoke`. Ese script ejecuta las pruebas de Stockroom de la primera a la última y de la última a la primera, y exige una cobertura completa de ramas.

Cuando una prueba pasa en tu computadora y falla en la CI, uno de los dos tiene algo que el otro no tiene. Busca la diferencia antes de cambiar el código.

## Ejemplos

Las diferencias más comunes, y cómo traer cada una a tu computadora:

| Diferencia | Señal en el informe | Cómo reproducirla |
|---|---|---|
| Orden | Solo falla la ejecución en orden inverso | Escribe los node IDs en ese orden |
| Variable de entorno | El valor usado no es el tuyo, o falta | `monkeypatch.setenv` o `monkeypatch.delenv` |
| Codificación | Solo falla Windows, con letras extrañas o `UnicodeDecodeError` | Pasa `encoding="cp1252"` |
| Finales de línea | Solo falla un sistema, y hay `\r` en los valores | Escribe el archivo con `newline="\r\n"` |
| Versiones | Un nombre no existe, o un mensaje es diferente | Instala el lock en un entorno nuevo |

Supón que esta prueba falla solo en el job `windows-latest`:

```python
# practice/m08/suite-in-ci/example/test_accents.py
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import save


def test_the_file_keeps_the_accents(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([Product("CAB-001", "Cabo de força", quantity=10, reorder_point=4)]), path)
    text = path.read_text()
    assert "Cabo de força" in text
```

`read_text` no recibe la codificación, así que Python 3.12 le pregunta al sistema. Linux responde UTF-8, y muchas computadoras con Windows responden `cp1252`. Si la tuya es una de ellas, la prueba ya te falla. Para reproducir el fallo en cualquier lugar, un segundo archivo escribe esa codificación en la llamada:

```python
# from practice/m08/suite-in-ci/example/test_as_on_windows.py
    text = path.read_text(encoding="cp1252")
    assert "Cabo de força" in text
```

También hay una forma de buscar este problema antes de que lo encuentre la CI. Con `-X warn_default_encoding`, Python avisa cuando se abre un archivo de texto sin codificación. Con `-W error::EncodingWarning`, pytest trata ese aviso como un fallo. La opción `--tb=no` oculta los detalles.

## Resultados esperados

En un sistema que usa UTF-8:

```text
$ python -m pytest -q practice/m08/suite-in-ci/example/test_accents.py
.                                                                        [100%]
1 passed in 0.02s
```

Con la codificación del otro sistema, aparece el fallo:

```text
$ python -m pytest -q --tb=short practice/m08/suite-in-ci/example/test_as_on_windows.py
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________ test_the_file_keeps_the_accents ________________________
practice/m08/suite-in-ci/example/test_as_on_windows.py:11: in test_the_file_keeps_the_accents
    assert "Cabo de força" in text
E   assert 'Cabo de força' in '[\n  {\n    "sku": "CAB-001",\n    "name": "Cabo de forÃ§a",\n    "quantity": 10,\n    "reorder_point": 4\n  }\n]\n'
=========================== short test summary info ============================
FAILED practice/m08/suite-in-ci/example/test_as_on_windows.py::test_the_file_keeps_the_accents
1 failed in 0.02s
```

Los bytes del archivo son correctos. Se leyeron con la tabla equivocada, y por eso la `ç` se convirtió en dos caracteres:

```pycon
>>> "ç".encode("utf-8").decode("cp1252")
'Ã§'
```

El defecto está en la prueba, y `encoding="utf-8"` lo corrige en todos los sistemas.

La búsqueda encuentra la misma línea, en cualquier sistema:

```text
$ python -X warn_default_encoding -m pytest -q --tb=no -W error::EncodingWarning practice/m08/suite-in-ci/example/test_accents.py
F                                                                        [100%]
=========================== short test summary info ============================
FAILED practice/m08/suite-in-ci/example/test_accents.py::test_the_file_keeps_the_accents
1 failed in 0.02s
```

## Errores comunes

Ejecutar la CI de nuevo hasta que pase: una diferencia de entorno no desaparece. Marcar la prueba para omitirla en Windows, lo que oculta el defecto a quienes usan Windows. Corregir a base de intentos, un commit por cada suposición, cuando la diferencia se puede reproducir en tu computadora en un minuto. Leer solo la última línea del informe: primero mira qué job y qué paso fallaron.

## Seguridad

Cualquier persona puede leer los informes de un repositorio público. Nunca imprimas contraseñas ni todas las variables de entorno para investigar un fallo.

## Actividad guiada

Parte 1. Abre `.github/workflows/quality.yml` y responde:

1. Si el job `quality` falla en Windows, ¿se ejecuta `testing-smoke`?
2. Ejecutas `python -m pytest -q tests` y todo pasa. Di tres cosas que la CI comprueba y ese comando no.

Parte 2. Estas pruebas pasan en Linux, y una de ellas falla en el job de Windows:

```python
# practice/m08/suite-in-ci/start/test_supplier_rows.py
from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


def test_a_good_row_is_imported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(HEADER + "MOU-001,Mouse,3,5\n")
    assert [p.sku for p in read_products(path).products] == ["MOU-001"]


def test_an_accent_is_kept(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(HEADER + "CAB-001,Cabo de força,10,4\n")
    assert [p.name for p in read_products(path).products] == ["Cabo de força"]
```

1. ¿Cuál, y por qué la otra no? Añade `encoding="cp1252"` a las dos llamadas de `write_text` para reproducir el fallo y después deshaz el cambio.
2. Busca todas las líneas que dependen del sistema y corrígelas todas:

```bash
python -X warn_default_encoding -m pytest -q --tb=no -W error::EncodingWarning practice/m08/suite-in-ci/start
```

Compara con la [respuesta](../answers/README.es.md#la-suite-en-la-ci).

## Resumen

La CI es otra computadora con instrucciones escritas. Cuando solo falla ella, encuentra la diferencia, reprodúcela en tu computadora y corrige la causa.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Revisar pruebas](../reviewing-tests/README.es.md) · [Siguiente: Mantener y eliminar pruebas](../test-maintenance/README.es.md)
