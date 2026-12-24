# Reproducir un defecto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Convertir un informe de defecto en pasos que fallan siempre

## Prerrequisitos

[Logs y salida capturada](../logs-and-captured-output/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Reproducir un defecto es hacer que ocurra cuando tú quieres. Un informe dice que algo salió mal una vez. Una reproducción tiene pasos que fallan siempre, para cualquier persona. Mientras no tengas una, no puedes saber si entendiste el defecto ni si lo corregiste.

Un informe se convierte en una prueba cuando responde a tres preguntas:

1. **¿Qué entró?** Los valores exactos, y no una descripción de ellos.
2. **¿Qué salió?** El resultado equivocado o el mensaje completo.
3. **¿Qué debería haber salido?** La regla que se rompió.

Si el defecto solo aparece a veces, falta una entrada en el informe. Busca qué era distinto esa vez: la fecha, el contenido de un archivo, una configuración, una acción anterior. Después fija ese valor en la prueba.

## Ejemplos

Una clienta escribió el viernes 15 de enero de 2027: "Ayer hice un pedido y el programa prometió la entrega para un sábado. ¡Ustedes no entregan en fin de semana! Lo intenté de nuevo hoy y dijo lunes."

La regla es "dos días después del pedido, y un fin de semana pasa al lunes". La misma acción dio dos resultados, así que hay una entrada escondida. Aquí es el día del pedido. La función recibe la fecha, así que cada prueba puede fijar una:

```python
# practice/m06/reproducing-a-defect/example/test_delivery.py
from datetime import date, timedelta


def delivery_day(today):
    """Two days after the order. A weekend moves it to Monday."""
    day = today + timedelta(days=2)
    if day.weekday() > 5:
        day += timedelta(days=1)
    return day


def test_order_on_friday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 15)) == date(2027, 1, 18)


def test_order_on_thursday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 14)) == date(2027, 1, 18)
```

```bash
python -m pytest -q --tb=short practice/m06/reproducing-a-defect/example
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m06/reproducing-a-defect/example
.F                                                                       [100%]
=================================== FAILURES ===================================
___________________ test_order_on_thursday_arrives_on_monday ___________________
practice/m06/reproducing-a-defect/example/test_delivery.py:18: in test_order_on_thursday_arrives_on_monday
    assert delivery_day(date(2027, 1, 14)) == date(2027, 1, 18)
E   assert datetime.date(2027, 1, 16) == datetime.date(2027, 1, 18)
E    +  where datetime.date(2027, 1, 16) = delivery_day(datetime.date(2027, 1, 14))
E    +    where datetime.date(2027, 1, 14) = date(2027, 1, 14)
E    +  and   datetime.date(2027, 1, 18) = date(2027, 1, 18)
=========================== short test summary info ============================
FAILED practice/m06/reproducing-a-defect/example/test_delivery.py::test_order_on_thursday_arrives_on_monday
1 failed, 1 passed in 0.02s
```

El pedido del viernes está bien, como dijo la clienta. El pedido del jueves 14 de enero da el 16 de enero, un sábado, y la regla pide el lunes 18 de enero. Esta prueba falla hoy, mañana y en cualquier computadora. Ahora hay algo que investigar.

## Errores comunes

Intentarlo una vez con tus propios valores, ver que funciona y responder que no hay defecto. Usar `date.today()` en la prueba: solo fallaría algunos días, como el programa. Reproducir otro defecto: compara el fallo con el informe, porque un error por otro motivo no demuestra nada.

## Seguridad

Un archivo real de un cliente puede contener datos personales. No lo pongas en el repositorio. Escribe uno pequeño, con datos inventados, que cause el mismo fallo.

## Actividad guiada

Una persona del área de compras informa sobre la versión anterior de Stockroom: "El programa rechaza el archivo de productos de nuestro proveedor. Lo abrí, y las columnas están bien. Copié todo en un archivo nuevo con mi editor, ¡y ese funciona!" El mensaje era:

```text
ValueError: products.csv must have the columns sku, name, quantity, reorder_point
```

Pediste el comienzo del archivo leído como bytes, es decir, sin convertirlo en texto:

```text
b'\xef\xbb\xbfsku,name,quantity,reorder_point\r\n'
```

Esta primera prueba intenta reproducir el informe, pero pasa incluso con el defecto:

```python
# practice/m06/reproducing-a-defect/start/test_supplier_file.py
from stockroom.importer import read_products

TEXT = "sku,name,quantity,reorder_point\nCAB-001,USB cable,10,4\n"


def test_the_file_of_the_supplier_is_imported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(TEXT, encoding="utf-8")
    assert [product.sku for product in read_products(path).products] == ["CAB-001"]
```

```bash
python practice/check.py m06/reproducing-a-defect
```

Compara los bytes con `TEXT`. ¿Qué tiene el archivo del proveedor que el tuyo no tiene? Cambia la prueba para que escriba un archivo así. `path.write_bytes(b"...")` escribe exactamente los bytes que le das. El Stockroom actual ya está corregido, así que ahí la prueba debe pasar. El verificador planta el defecto de la versión anterior. Para ver fallar tu prueba y comparar el mensaje con el informe, usa:

```bash
python practice/check.py m06/reproducing-a-defect --show m06-supplier-file-refused
```

Compara con la [respuesta](../answers/README.es.md#reproducir-un-defecto).

## Resumen

Una reproducción tiene la entrada exacta, el resultado equivocado y el esperado. Si solo falla a veces, encuentra la entrada escondida y fíjala en la prueba.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Logs y salida capturada](../logs-and-captured-output/README.es.md) · [Siguiente: Reducir el caso que falla](../reducing-the-case/README.es.md)
