# Debugging Tools

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Tools to stop the code, look at values and find the origin of a failure. In the examples, `debug` types its commands at `(Pdb)` and returns the answers.

## `--pdb`

**Purpose:** Stops at each failure and waits for commands, so that you can see the final values. A function that already returned can no longer be inspected.

**Signature:** `python -m pytest --pdb`

**Example:**

```python
# from practice/m10/debugging-tools/test_debugger.py
# python -m pytest -q --pdb practice/m06/debugging-with-pdb/example/test_orders.py
```

**Lesson:** [Debugging with pdb](../../modules/m06/debugging-with-pdb/README.md)

## `breakpoint`

**Purpose:** Stops the code where you write it, before the next line runs. Remove it at the end: where nobody can type, the test fails with `BdbQuit`.

**Signature:** `breakpoint()`

**Example:**

```python
# from practice/m06/debugging-with-pdb/example/test_orders_stopped.py
    for product in products:
        if needs_restock(product):
            breakpoint()
            units += product.reorder_point * 2 - product.quantity
            orders[product.sku] = units
```

**Lesson:** [Debugging with pdb](../../modules/m06/debugging-with-pdb/README.md)

## `p`

**Purpose:** Prints the value of an expression at the stop. Say first what you expect to see. The expression is real code, so a call in it really happens.

**Signature:** `p expression`

**Example:**

```python
# from practice/m10/debugging-tools/test_debugger.py
def test_p_prints_a_value():
    assert debug("p products[0].sku, len(products)") == ["('KEY-001', 2)"]
```

**Lesson:** [Debugging with pdb](../../modules/m06/debugging-with-pdb/README.md)

## `n`

**Purpose:** Runs the current line and stops at the next one of the same function. The line that `pdb` shows has not run yet.

**Signature:** `n`, `next`

**Example:**

```python
# from practice/m10/debugging-tools/test_debugger.py
def test_n_runs_the_line():
    # The first line is "total = 0".
    *_, total = debug("n", "p total")
    assert total == "0"
```

**Lesson:** [Debugging with pdb](../../modules/m06/debugging-with-pdb/README.md)

## `s`

**Purpose:** Does the same as `n`, but goes inside a function that the line calls. Here it stops in `needs_restock`, in the file `rules.py`.

**Signature:** `s`, `step`

**Example:**

```python
# from practice/m10/debugging-tools/test_debugger.py
def test_s_goes_inside_the_function():
    *_, step = debug("n", "n", "s")
    assert "rules.py" in step
    assert "needs_restock(product)" in step
```

**Lesson:** [Debugging with pdb](../../modules/m06/debugging-with-pdb/README.md)

## `c`

**Purpose:** Continues until the next stop. Here `b` creates a stop at each call of `needs_restock`, and the second one is for the mouse. To leave, use `q`.

**Signature:** `c`, `cont`, `continue`

**Example:**

```python
# from practice/m10/debugging-tools/test_debugger.py
def test_c_continues_until_the_next_stop():
    *_, sku = debug("b needs_restock", "c", "c", "p product.sku")
    assert sku == "'MOU-001'"
```

**Lesson:** [Debugging with pdb](../../modules/m06/debugging-with-pdb/README.md)

## `raise ... from`

**Purpose:** Keeps the first error in the traceback, before "The above exception was the direct cause of the following exception". Look for the origin above that sentence.

**Signature:** `raise new_error from original_error`

**Example:**

```python
# from stockroom/storage.py
    except (ValueError, TypeError) as error:
        raise ValueError(f"{path.name} is not a valid stock file") from error
```

**Lesson:** [Reading a Traceback](../../modules/m06/reading-tracebacks/README.md)

## `git bisect run`

**Purpose:** Finds the commit that broke a rule by running a test at each step. Keep the test in a file outside the commits, and finish with `git bisect reset`.

**Signature:** `git bisect run command`

**Example:**

```python
# from practice/m10/debugging-tools/test_debugger.py
# git bisect start HEAD HEAD~11
# git bisect run python -m pytest -q test_thursday.py
# git bisect reset
```

**Lesson:** [Finding the Commit with git bisect](../../modules/m06/bisecting-history/README.md)

## Run the examples

The examples of `pdb` use this function and this helper:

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

## Navigation

[Guide](../../README.md) · [Previous: Integration Patterns](../integration-patterns/README.md) · [Next: Coverage Options](../coverage-options/README.md)
