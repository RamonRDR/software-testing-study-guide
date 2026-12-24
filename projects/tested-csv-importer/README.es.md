# Tested CSV Importer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Probar y completar un importador de CSV que informa de cada línea rechazada

## Nivel

Junior. Reserva de 2 a 4 horas.

## Prerrequisitos

[Archivos temporales con tmp_path](../../modules/m03/tmp-path/README.es.md) y [Archivos e importación de CSV](../../modules/m05/files-and-csv/README.es.md). Los casos también necesitan [Entradas inválidas y casos negativos](../../modules/m02/negative-cases/README.es.md) y [Pruebas parametrizadas](../../modules/m02/parametrization/README.es.md). El entorno está activo y la terminal está en la carpeta `stockroom`.

## Escenario

Una tienda está pasando su inventario a Stockroom y envía sus productos en un archivo CSV con 800 filas, escritas por varias personas a lo largo de los años. La primera versión del importador se detenía a la mitad, con un error que no decía dónde. La persona de la tienda abría el archivo, corregía una fila cualquiera y lo intentaba de nuevo, muchas veces.

Lo que esa persona necesita es una lista: línea 14, este problema; línea 230, aquel problema. Con ella, una tarde basta para corregir el archivo.

Alguien del equipo empezó la versión que hace esto. Funciona para algunos problemas y no para otros, y tiene una sola prueba. Tú vas a completar el importador y a dejarlo con una suite que lo mantenga funcionando.

En este proyecto cambias código además de pruebas. El importador del paquete, `stockroom/importer.py`, ya está completo, porque las lecciones lo usan. No lo abras antes de terminar: trabaja en tu propia versión, en la carpeta `start/code`.

## Requisitos

El importador:

1. Rechaza el archivo entero, con `ValueError`, cuando el encabezado no tiene exactamente las columnas `sku,name,quantity,reorder_point`. La versión que recibiste ya lo hace.
2. Devuelve en `products` todas las filas correctas, en el orden del archivo, incluidas las que vienen después de una fila incorrecta.
3. Devuelve en `problems` un texto para cada fila incorrecta, con el formato `line 3: reason`, con el motivo en lugar de `reason`. El número es el de la línea que muestra un editor de texto, así que el encabezado es la línea 1 y las líneas en blanco cuentan.
4. Da estos motivos: el mensaje de `Product` cuando un valor rompe una regla, `quantity must be a whole number` o `reorder_point must be a whole number` cuando la celda no es un número entero, `expected 4 columns` cuando faltan o sobran celdas en la fila, y `CAB-001 appears more than once` cuando antes vino una fila correcta con el mismo SKU.
5. Sigue aceptando la marca invisible, llamada BOM, que algunas hojas de cálculo escriben al principio del archivo. La codificación `utf-8-sig` se ocupa de ella, así que mantenla.

La suite:

6. Tiene un archivo válido, un archivo rechazado y archivos con una fila incorrecta entre dos correctas.
7. Compara los productos y el texto completo de los problemas.
8. Escribe cada archivo en `tmp_path`, dentro de la prueba, con `encoding="utf-8"`.
9. Pasa con tu importador y con el del paquete, y detecta los ocho defectos plantados.

Cambias solo los archivos de `practice/m09/tested-csv-importer/start`. Los de `acceptance` se quedan como están.

## Cómo empezar

El importador que recibiste, en `start/code/importer.py`:

```python
# practice/m09/tested-csv-importer/start/code/importer.py
"""Read products from a CSV file. Good rows are kept, and bad rows are reported."""
import csv
from dataclasses import dataclass

from stockroom.rules import Product

COLUMNS = ["sku", "name", "quantity", "reorder_point"]


@dataclass(frozen=True)
class Import:
    products: list
    problems: list


def read_products(path):
    """Return the valid products of the file and one problem for each bad row."""
    products, problems = [], []
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = csv.DictReader(file)
        if rows.fieldnames != COLUMNS:
            raise ValueError(f"{path.name} must have the columns {', '.join(COLUMNS)}")
        for number, row in enumerate(rows, start=2):
            try:
                products.append(_product(row))
            except ValueError as error:
                problems.append(f"line {number}: {error}")
    return Import(products, problems)


def _product(row):
    # TODO: rows with missing or extra cells, and a repeated SKU.
    return Product(row["sku"], row["name"],
                   int(row["quantity"]), int(row["reorder_point"]))
```

Y su única prueba:

```python
# practice/m09/tested-csv-importer/start/test_importer.py
from stockroom.importer import read_products


def test_import(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(
        "sku,name,quantity,reorder_point\n"
        "CAB-001,USB cable,10,4\n"
        "mouse,Mouse,3,5\n",
        encoding="utf-8")
    result = read_products(path)
    assert len(result.products) == 1
    assert "sku" in result.problems[0]
```

1. Ejecuta tu suite con tu versión del importador. La opción `--run` pone tu archivo en el lugar del que está en el paquete, en una copia temporal. Un `python -m pytest` normal probaría el del paquete.

```bash
python practice/check.py m09/tested-csv-importer --run
```

2. Lee las pruebas fijas en `practice/m09/tested-csv-importer/acceptance`. Son el acuerdo entre tú y el equipo sobre el comportamiento del importador. Esta es una de ellas:

```python
# from practice/m09/tested-csv-importer/acceptance/test_acceptance.py
@pytest.mark.parametrize(("row", "problem"), [
    ("mouse,Mouse,3,5", "line 3: sku must look like ABC-123"),
    ("MOU-001,Mouse,three,5", "line 3: quantity must be a whole number"),
    ("MOU-001,Mouse,3,", "line 3: reorder_point must be a whole number"),
    ("MOU-001,Mouse,3", "line 3: expected 4 columns"),
    ("MOU-001,Mouse,3,5,9", "line 3: expected 4 columns"),
    ("CAB-001,Other,1,0", "line 3: CAB-001 appears more than once"),
])
def test_bad_row_between_good_ones(read, row, problem):
    result = read(f"{HEADER}CAB-001,Cabo único,10,4\n{row}\nKEY-001,Keyboard,1,2\n")
    assert [product.sku for product in result.products] == ["CAB-001", "KEY-001"]
    assert result.problems == [problem]
```

3. Elige un motivo del requisito 4. Escribe una prueba para él en tu suite, ejecútala y mira cómo falla. Después cambia el importador hasta que pase, y sigue con el próximo.
4. Para descubrir qué devuelve `csv.DictReader` para una fila con celdas de menos o de más, pon `print(row)` en el importador por un momento y escribe una prueba que falle. pytest muestra el texto impreso junto al fallo.
5. Deja el número de la línea para el final, y busca en la documentación de `csv` el atributo `line_num`.

## Comprueba tu trabajo

```bash
python practice/check.py m09/tested-csv-importer
```

El verificador trabaja en tres pasos y se detiene en el primero que falla:

- Ejecuta las pruebas de aceptación con tu importador.
- Ejecuta tu suite con tu importador, y después con el del paquete.
- Planta ocho defectos en el importador del paquete, uno a la vez, y ejecuta tu suite con cada uno.

Al principio falla el primer paso, y el mensaje muestra qué pruebas de aceptación faltan. El verificador no puede decir si tu suite nota todos los errores de la versión que recibiste, porque algunos solo los buscan las pruebas de aceptación. Para cada requisito del importador, comprueba que tienes una prueba propia. El verificador tampoco puede ver si los motivos ayudan a alguien que no programa. Léelos como si fueras la persona de la tienda.

Cuando se detecte todo, compara con la [solución](solution/README.es.md).

## Rúbrica

| Criterio | Por mejorar | Bien | Excelente |
|---|---|---|---|
| Orden del trabajo | El importador se terminó primero y las pruebas vinieron después | Cada comportamiento nuevo tuvo una prueba que falló antes | Los commits o las notas muestran cada paso: una prueba en rojo, después el cambio |
| Archivos en las pruebas | El contenido está en otro archivo, o el mismo archivo grande sirve a todas las pruebas | Cada prueba escribe el archivo pequeño que necesita | La línea que importa destaca del resto |
| Comprobaciones | Solo el número de productos o de problemas | Productos y problemas completos | Una comparación muestra qué entró, qué quedó fuera y por qué |
| Importador | Varias copias de la misma comprobación, o un `except Exception` | Cada motivo sale de un solo lugar | Quien lee sigue una fila desde el archivo hasta una de las dos listas sin tener que volver |
| Reglas del producto | El importador comprueba de nuevo el formato del SKU o los límites | Usa los errores de `Product` | Captura solo `ValueError`, y un error inesperado sigue visible |

## Extensiones

1. Un nombre puede tener un salto de línea entre comillas, y entonces una fila ocupa dos líneas del archivo. ¿Qué número da tu importador a un problema en esa fila? ¿Le sirve a la persona?
2. Un SKU aparece dos veces, pero la primera fila se rechaza por su cantidad. ¿Se debe aceptar la segunda? Decide y escribe la prueba.
3. Una fila tiene texto en las dos celdas de número. ¿Cuántos problemas tiene la lista para esa fila? Escribe una prueba para el comportamiento actual y di qué cambiaría si la tienda los pidiera todos.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
