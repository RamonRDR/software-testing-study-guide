# Defect Hunt & Regression

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reproducir, reducir y corregir defectos informados, cada uno con una prueba de regresión

## Nivel

Mid-level. Reserva de dos a tres horas.

## Prerrequisitos

[Reproducir un defecto](../../modules/m06/reproducing-a-defect/README.es.md), [Reducir el caso que falla](../../modules/m06/reducing-the-case/README.es.md) y [Pruebas de regresión](../../modules/m06/regression-tests/README.es.md). También usas archivos de [Archivos e importación de CSV](../../modules/m05/files-and-csv/README.es.md), una base de datos de [Una base SQLite aislada](../../modules/m05/sqlite-isolation/README.es.md) y comandos de [Probar una línea de comandos](../../modules/m05/command-line-tests/README.es.md). Ten el entorno activo y la terminal en la carpeta `stockroom`.

## Escenario

Una tienda ficticia usa Stockroom todos los días, desde la línea de comandos. La semana pasada alguien cambió tres módulos: `importer.py`, `database.py` y `cli.py`. La suite que la tienda tenía entonces siguió en verde, pero llegaron cuatro informes. Los escribieron personas que usan el programa y no leen su código. Algunos detalles son irrelevantes, y la explicación que da un usuario puede ser errónea.

**Informe 1, de quien recibe las entregas.** "Importé este archivo. Ya sé que la línea 5 está mal, porque olvidé el número. Por eso escribí el hub otra vez en la línea 7, y también fue rechazado. Creo que al programa no le gusta la palabra USB, porque el cable también tardó en aparecer."

```text
sku,name,quantity,reorder_point
CAB-001,USB cable,10,4
KEY-001,Keyboard,1,2
MOU-001,Mouse,5,5
HUB-001,USB hub,,3
PEN-001,USB drive,12,6
HUB-001,USB hub,7,3
SPK-001,Speaker,4,2
```

```text
5 products added
line 5: quantity must be a whole number
line 7: HUB-001 appears more than once
```

**Informe 2, de quien atiende el mostrador.** "Retiré 3 unidades del cable blanco, `CAB-002`. Cuando conté el estante al final del día, el negro estaba mal en el programa. Fue un día con mucha gente, así que quizá el programa iba lento. Con el ratón esto no pasa nunca."

```text
Before:
CAB-001     10  USB cable
CAB-002      8  USB cable
CAB-003      6  Long USB cable
MOU-001      9  Mouse

After:
CAB-001      5  USB cable
CAB-002      5  USB cable
CAB-003      6  Long USB cable
MOU-001      9  Mouse
```

**Informe 3, de quien se ocupa del script nocturno.** "El script importa un archivo y me envía un mensaje cuando el código de salida no es 0. El lunes una línea tenía una letra en la cantidad, y recibí el mensaje. El martes cuatro productos fueron rechazados, y no recibí nada. Solo lo vi porque abrí el log."

```text
0 products added
CAB-001 is already in the stock
CAB-002 is already in the stock
CAB-003 is already in the stock
MOU-001 is already in the stock
```

**Informe 4, de quien hace las compras.** "El ratón tiene 5 unidades y su punto de reposición es 5, pero la lista dice que necesita reposición. Solo debería decirlo cuando haya menos de 5. Hay que corregirlo, por favor."

```text
MOU-001      5  Mouse  restock
```

## Requisitos

1. Para cada informe, encuentra la regla documentada de la que trata. Las reglas están en las docstrings de los módulos y también en `rules.py`.
2. Decide si cada informe describe un defecto. Si alguno no lo describe, no cambies el código. Escribe dos o tres frases para responder a esa persona.
3. Reproduce cada defecto con una prueba que falle por el motivo del informe.
4. Reduce el caso. La prueba final tiene solo las líneas, los productos y los pasos sin los cuales el defecto desaparece.
5. Corrige la causa en `start/code`, con el menor cambio que siga la regla.
6. Conserva una prueba de regresión para cada defecto, en `start/test_reports.py`, con el nombre de la regla y no el número del informe.
7. La suite pasa con el Stockroom original y con tu código, las pruebas de aceptación pasan, y se detectan todos los defectos plantados.

## Cómo empezar

Todo está en `practice/m09/defect-hunt-regression/start`. La carpeta `code` tiene los tres módulos como la tienda los usa ahora, con los defectos. Cámbialos ahí y deja la carpeta `stockroom/stockroom` como está. El archivo de pruebas tiene dos fixtures, `run` e `import_text`, que empiezan cada prueba con una base de datos vacía. Esta importa un texto:

```python
# from practice/m09/defect-hunt-regression/start/test_reports.py
@pytest.fixture
def import_text(run, tmp_path):
    """Write the text to a CSV file and import it."""
    def import_text(text):
        path = tmp_path / "delivery.csv"
        path.write_text(text, encoding="utf-8")
        return run("import", str(path))
    return import_text


def test_a_good_file_is_imported(import_text):
    assert import_text(DELIVERY) == (0, "2 products added\n", "")
```

Empieza por el Informe 1. Escribe una prueba con el archivo entero del informe y ejecuta tu suite con tu versión del código:

```bash
python practice/check.py m09/defect-hunt-regression --run
```

Mira cómo falla la prueba con el mensaje del informe. Después quita líneas, unas pocas cada vez, y ejecútala de nuevo tras cada paso. Abre `code/importer.py` solo cuando el caso sea pequeño.

No empieces buscando los defectos en el código, ni comparándolo con los módulos originales. En el trabajo no hay una copia correcta con la que comparar. Los informes son lo que tienes.

## Comprueba tu trabajo

```bash
python practice/check.py m09/defect-hunt-regression
```

El verificador ejecuta primero en tu código las pruebas de aceptación, que son fijas. Mientras quede un defecto, se detiene ahí y dice `the acceptance tests fail on your code`. Los nombres de esas pruebas son solo los números de los informes: dicen qué falla todavía, y no por qué.

Después ejecuta tu suite con tu código y con el Stockroom original, y trae de vuelta cada defecto para ver si tus pruebas lo notan. Para ver cómo falla tu prueba con uno de ellos, usa su nombre:

```bash
python practice/check.py m09/defect-hunt-regression --show m09-import-hides-known-sku
```

El verificador no ve si redujiste los casos, si tus pruebas fallaron antes de la corrección, ni qué respondiste a la persona cuyo informe no es un defecto. Para eso, usa la rúbrica. Después compara con la [solución](solution/README.es.md).

## Rúbrica

| Criterio | Todavía no | Bien | Muy bien |
|---|---|---|---|
| Reproducción | La corrección llegó antes que la prueba | Cada prueba se vio fallar antes de la corrección | El mensaje del fallo muestra el mismo problema que el informe |
| Reducción | La prueba copia el informe entero | Las líneas y los productos irrelevantes ya no están | Sabes decir qué ocurre si se quita cualquier parte restante |
| Corrección | Trata solo los valores del informe | Corrige la causa para cualquier valor | Es pequeña, y nada más cambió en el módulo |
| Informe que no es un defecto | El código se cambió para complacer a la persona | La regla se mantuvo, y la respuesta dice cuál es | La respuesta también dice qué puede hacer la persona, o quién puede cambiar la regla |
| Nombres de las pruebas | Llevan los números de los informes | Dicen la regla | Quien nunca vio los informes entiende qué dejó de funcionar |

## Extensiones

1. Los tres defectos pasaron por una suite en verde. Para cada uno, describe una suite que parece cuidadosa y no lo nota.
2. El defecto del Informe 2 también existe en `receive`. ¿Necesita su propia prueba de regresión? Decide y da el motivo.
3. Imagina que la persona del Informe 4 convence al equipo y la regla cambia. Enumera qué tendría que cambiar, y en qué orden.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Solución](solution/README.es.md)
