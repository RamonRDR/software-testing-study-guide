# Reducir el caso que falla

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Eliminar lo irrelevante hasta que quede solo la causa del fallo

## Prerrequisitos

[Reproducir un defecto](../reproducing-a-defect/README.es.md), con el entorno activo y la terminal en la carpeta `stockroom`.

## Conceptos

Un caso real trae muchas cosas que no tienen nada que ver con el defecto. Reducirlo es quitarlas hasta que todo lo que queda sea necesario para el fallo. Lo que queda señala la causa.

Trabaja en pasos pequeños y ejecuta la prueba después de cada uno:

1. Quita una parte. Empieza con la mitad de los datos, porque así es rápido.
2. Si la prueba todavía falla de la misma manera, la parte era irrelevante. Déjala fuera.
3. Si la prueba pasa, la parte era necesaria, sola o junto con otra. Ponla de nuevo y quita otra cosa.
4. Detente cuando quitar cualquier parte hace pasar la prueba.

Al final, simplifica de la misma manera los valores que quedan, como los números grandes.

## Ejemplos

Esta función suma las unidades de cada familia de productos. Una familia la forman los productos cuyo SKU empieza con las mismas letras. Con seis productos, desaparecen unidades. La lista de la prueba muestra cada paso de la reducción:

```python
# from practice/m06/reducing-the-case/example/test_steps.py
def units_by_family(products):
    """Add the units of the products whose SKU starts with the same letters."""
    families = groupby(products, key=lambda product: product.sku[:3])
    return {family: sum(p.quantity for p in group) for family, group in families}


A = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
B = Product("HUB-001", "USB hub", quantity=9, reorder_point=3)
C = Product("KEY-001", "Keyboard", quantity=1, reorder_point=2)
D = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
E = Product("CAB-002", "Network cable", quantity=25, reorder_point=10)
F = Product("CAM-001", "Camera", quantity=4, reorder_point=2)


@pytest.mark.parametrize("products", [
    pytest.param([A, B, C, D, E, F], id="all six"),
    pytest.param([A, B, C], id="first half"),
    pytest.param([D, E, F], id="second half"),
    pytest.param([A, C, D, E, F], id="without B"),
    pytest.param([A, D, E, F], id="without B, C"),
    pytest.param([A, E, F], id="without B, C, D"),
    pytest.param([A, D, E], id="without B, C, F"),
])
def test_no_unit_is_lost(products):
    totals = units_by_family(products)
    assert sum(totals.values()) == sum(p.quantity for p in products)
```

Al final de los pasos, el caso tiene su propia prueba pequeña:

```python
# from practice/m06/reducing-the-case/example/test_reduced.py
def test_a_family_split_by_another_keeps_all_its_units():
    products = [
        Product("CAB-001", "USB cable", quantity=1, reorder_point=0),
        Product("MOU-001", "Mouse", quantity=1, reorder_point=0),
        Product("CAB-002", "Network cable", quantity=1, reorder_point=0),
    ]
    assert units_by_family(products) == {"CAB": 2, "MOU": 1}
```

En el primer comando, `--tb=no` oculta los tracebacks y `-rpf` lista las pruebas que pasaron y las que fallaron. Aquí solo importa el resultado de cada paso:

```bash
python -m pytest -q --tb=no -rpf practice/m06/reducing-the-case/example/test_steps.py
python -m pytest -q --tb=short practice/m06/reducing-the-case/example/test_reduced.py
```

## Resultados esperados

```text
$ python -m pytest -q --tb=no -rpf practice/m06/reducing-the-case/example/test_steps.py
F..FF.F                                                                  [100%]
=========================== short test summary info ============================
PASSED practice/m06/reducing-the-case/example/test_steps.py::test_no_unit_is_lost[first half]
PASSED practice/m06/reducing-the-case/example/test_steps.py::test_no_unit_is_lost[second half]
PASSED practice/m06/reducing-the-case/example/test_steps.py::test_no_unit_is_lost[without B, C, D]
FAILED practice/m06/reducing-the-case/example/test_steps.py::test_no_unit_is_lost[all six]
FAILED practice/m06/reducing-the-case/example/test_steps.py::test_no_unit_is_lost[without B]
FAILED practice/m06/reducing-the-case/example/test_steps.py::test_no_unit_is_lost[without B, C]
FAILED practice/m06/reducing-the-case/example/test_steps.py::test_no_unit_is_lost[without B, C, F]
4 failed, 3 passed in 0.02s
```

Cada mitad pasa sola, así que el fallo necesita algo de las dos. Las dos mitades se quedan, y los productos salen de uno en uno. B y C son irrelevantes. Sin D la prueba pasa, así que D vuelve. F es irrelevante.

Quedan A, D y E, y quitar cualquiera de ellos hace pasar la prueba. Lee qué son: dos productos de la familia `CAB` con otra familia entre ellos. Eso señala la causa: `groupby` junta solo los elementos que están uno al lado del otro, y el segundo grupo de `CAB` reemplaza al primero. Una corrección es ordenar los productos por SKU antes de agruparlos.

Con una unidad en cada producto, el fallo es todavía más fácil de leer:

```text
$ python -m pytest -q --tb=short practice/m06/reducing-the-case/example/test_reduced.py
F                                                                        [100%]
=================================== FAILURES ===================================
______________ test_a_family_split_by_another_keeps_all_its_units ______________
practice/m06/reducing-the-case/example/test_reduced.py:19: in test_a_family_split_by_another_keeps_all_its_units
    assert units_by_family(products) == {"CAB": 2, "MOU": 1}
E   AssertionError: assert {'CAB': 1, 'MOU': 1} == {'CAB': 2, 'MOU': 1}
E     
E     Omitting 1 identical items, use -vv to show
E     Differing items:
E     {'CAB': 1} != {'CAB': 2}
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED practice/m06/reducing-the-case/example/test_reduced.py::test_a_family_split_by_another_keeps_all_its_units
1 failed in 0.02s
```

## Errores comunes

Quitar varias cosas a la vez y no saber cuál importaba. Aceptar cualquier fallo: si el mensaje cambia, puede que estés mirando otro defecto. Concluir que una parte es inocente porque la prueba pasa solo con ella: aquí las dos mitades pasaron. Corregir el código en medio de la reducción.

## Seguridad

Reduce una copia y guarda el caso original hasta terminar. La reducción también ayuda a la privacidad: al final, no debería quedar ningún dato real.

## Actividad guiada

`busiest` debería devolver el SKU con más unidades retiradas. Con estas ocho líneas, devuelve el producto equivocado:

```python
# practice/m06/reducing-the-case/start/test_busiest.py
def busiest(lines):
    """Return the SKU with the most units removed."""
    return max(lines, key=lambda line: line.split()[1]).split()[0]


LINES = [
    "CAB-001 120",
    "CAB-002 35",
    "CAM-001 4",
    "HUB-001 18",
    "KEY-001 27",
    "KEY-002 40",
    "MOU-001 6",
    "MOU-002 95",
]


def test_the_busiest_product_has_the_most_units():
    units = {sku: int(number) for sku, number in map(str.split, LINES)}
    most = max(units.values())
    assert units[busiest(LINES)] == most
```

```bash
python -m pytest -q --tb=short practice/m06/reducing-the-case/start
```

No corrijas nada todavía. Quita líneas de `LINES`, ejecutando la prueba después de cada paso, hasta que queden solo dos y la prueba todavía falle. Después deja los números tan pequeños como puedas. ¿Qué necesitan tener dos números para que aparezca el fallo, y qué dice eso sobre la causa? Compara con la [respuesta](../answers/README.es.md#reducir-el-caso-que-falla).

## Resumen

Quita una parte, ejecuta y mantén el cambio solo si queda el mismo fallo. Cuando ya no puede salir nada más, lo que queda describe la causa.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Reproducir un defecto](../reproducing-a-defect/README.es.md) · [Siguiente: Pruebas de regresión](../regression-tests/README.es.md)
