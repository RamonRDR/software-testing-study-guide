# Herramientas de depuración

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Herramientas para detener el código, mirar valores y encontrar el origen de un fallo. En los ejemplos, `debug` escribe sus comandos en `(Pdb)` y devuelve las respuestas.

## `--pdb`

**Finalidad:** Se detiene en cada fallo y espera comandos, para que veas los valores finales. Una función que ya terminó no se puede inspeccionar.

**Firma:** `python -m pytest --pdb`

**Ejemplo:**

```python
# from practice/m10/debugging-tools/test_debugger.py
# python -m pytest -q --pdb practice/m06/debugging-with-pdb/example/test_orders.py
```

**Lección:** [Depurar con pdb](../../modules/m06/debugging-with-pdb/README.es.md)

## `breakpoint`

**Finalidad:** Detiene el código donde lo escribes, antes de que se ejecute la línea siguiente. Quítalo al final: donde nadie puede escribir, la prueba falla con `BdbQuit`.

**Firma:** `breakpoint()`

**Ejemplo:**

```python
# from practice/m06/debugging-with-pdb/example/test_orders_stopped.py
    for product in products:
        if needs_restock(product):
            breakpoint()
            units += product.reorder_point * 2 - product.quantity
            orders[product.sku] = units
```

**Lección:** [Depurar con pdb](../../modules/m06/debugging-with-pdb/README.es.md)

## `p`

**Finalidad:** Muestra el valor de una expresión en el punto de parada. Di antes qué esperas ver. La expresión es código real, así que una llamada en ella ocurre de verdad.

**Firma:** `p expression`

**Ejemplo:**

```python
# from practice/m10/debugging-tools/test_debugger.py
def test_p_prints_a_value():
    assert debug("p products[0].sku, len(products)") == ["('KEY-001', 2)"]
```

**Lección:** [Depurar con pdb](../../modules/m06/debugging-with-pdb/README.es.md)

## `n`

**Finalidad:** Ejecuta la línea actual y se detiene en la siguiente de la misma función. La línea que muestra `pdb` todavía no se ha ejecutado.

**Firma:** `n`, `next`

**Ejemplo:**

```python
# from practice/m10/debugging-tools/test_debugger.py
def test_n_runs_the_line():
    # The first line is "total = 0".
    *_, total = debug("n", "p total")
    assert total == "0"
```

**Lección:** [Depurar con pdb](../../modules/m06/debugging-with-pdb/README.es.md)

## `s`

**Finalidad:** Hace lo mismo que `n`, pero entra en una función que la línea llama. Aquí se detiene en `needs_restock`, en el archivo `rules.py`.

**Firma:** `s`, `step`

**Ejemplo:**

```python
# from practice/m10/debugging-tools/test_debugger.py
def test_s_goes_inside_the_function():
    *_, step = debug("n", "n", "s")
    assert "rules.py" in step
    assert "needs_restock(product)" in step
```

**Lección:** [Depurar con pdb](../../modules/m06/debugging-with-pdb/README.es.md)

## `c`

**Finalidad:** Continúa hasta la siguiente parada. Aquí, `b` crea una parada en cada llamada a `needs_restock`, y la segunda es la del ratón. Para salir, usa `q`.

**Firma:** `c`, `cont`, `continue`

**Ejemplo:**

```python
# from practice/m10/debugging-tools/test_debugger.py
def test_c_continues_until_the_next_stop():
    *_, sku = debug("b needs_restock", "c", "c", "p product.sku")
    assert sku == "'MOU-001'"
```

**Lección:** [Depurar con pdb](../../modules/m06/debugging-with-pdb/README.es.md)

## `raise ... from`

**Finalidad:** Mantiene el primer error en el traceback, antes de "The above exception was the direct cause of the following exception". Busca el origen encima de esa frase.

**Firma:** `raise new_error from original_error`

**Ejemplo:**

```python
# from stockroom/storage.py
    except (ValueError, TypeError) as error:
        raise ValueError(f"{path.name} is not a valid stock file") from error
```

**Lección:** [Leer un traceback](../../modules/m06/reading-tracebacks/README.es.md)

## `git bisect run`

**Finalidad:** Encuentra el commit que rompió una regla ejecutando una prueba en cada paso. Mantén la prueba en un archivo fuera de los commits y termina con `git bisect reset`.

**Firma:** `git bisect run command`

**Ejemplo:**

```python
# from practice/m10/debugging-tools/test_debugger.py
# git bisect start HEAD HEAD~11
# git bisect run python -m pytest -q test_thursday.py
# git bisect reset
```

**Lección:** [Encontrar el commit con git bisect](../../modules/m06/bisecting-history/README.es.md)

## Ejecutar los ejemplos

Los ejemplos de `pdb` usan esta función y este auxiliar:

```python
# from practice/m10/debugging-tools/test_debugger.py
PRODUCTS = [
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
]


def units_to_order(products):
    total = 0
    for product in products:
        if needs_restock(product):
            total += product.reorder_point * 2 - product.quantity
    return total


def debug(*commands):
    """Stop at the first line of units_to_order, type the commands, return the answers."""
    screen = io.StringIO()
    debugger = pdb.Pdb(stdin=io.StringIO("\n".join([*commands, "q"]) + "\n"),
                       stdout=screen, nosigint=True, readrc=False)
    with suppress(bdb.BdbQuit):
        debugger.runcall(units_to_order, PRODUCTS)
    debugger.clear_all_breaks()
    # The first answer is the line of the stop, and the last one belongs to q.
    return [answer.strip() for answer in screen.getvalue().split("(Pdb) ")[1:-1]]
```

```text
$ python -m pytest -q practice/m10/debugging-tools
.....                                                                    [100%]
5 passed in 0.01s
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Patrones de integración](../integration-patterns/README.es.md) · [Siguiente: Opciones de cobertura](../coverage-options/README.es.md)
