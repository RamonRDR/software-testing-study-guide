# Assertions and Exceptions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Ways to compare a result with the expected value and to check that an operation is refused.

## `assert`

**Purpose:** Checks one expected result. When it fails, pytest shows the values of the parts of the expression. A comma after the expression adds a message of yours.

**Signature:** `assert expression`

**Example:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_receive_adds_units():
    assert receive(CABLE, 5).quantity == 15
```

**Lesson:** [assert and Its Failure Report](../../modules/m01/assert-and-introspection/README.md)

## `is`

**Purpose:** Checks that the result is `True`, `False` or `None` itself. A plain `assert value` also accepts any other value that counts as true, such as a list with items.

**Signature:** `assert value is True`

**Example:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_a_product_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True
```

**Lesson:** [Watching a Test Fail](../../modules/m00/watching-a-test-fail/README.md)

## `==`

**Purpose:** Compares whole collections and shows the differences. Lists compare the order too. When the order is not part of the rule, compare dictionaries or sets.

**Signature:** `assert result == expected`

**Example:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_a_delivery_changes_one_quantity():
    stock = Stock([MOUSE, CABLE])
    stock.receive("CAB-001", 5)
    quantities = {product.sku: product.quantity for product in stock.products()}
    assert quantities == {"MOU-001": 3, "CAB-001": 15}
```

**Lesson:** [Comparing Numbers and Collections](../../modules/m01/comparing-values/README.md)

## `pytest.approx`

**Purpose:** Compares numbers with a fraction using a tolerance, which by default is one millionth of the expected value. Whole quantities do not need it.

**Signature:** `pytest.approx(expected, rel=None, abs=None, nan_ok=False)`

**Example:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_days_left_for_a_fraction():
    assert days_left(CABLE, 0.1) == pytest.approx(100)
```

**Lesson:** [Comparing Numbers and Collections](../../modules/m01/comparing-values/README.md)

## `abs`

**Purpose:** Sets the largest accepted difference, in the unit of the value. Too large a number hides a defect, so take it from the rule.

**Signature:** `pytest.approx(expected, abs=tolerance)`

**Example:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_days_left_with_two_decimal_places():
    assert days_left(CABLE, 3) == pytest.approx(3.33, abs=0.01)
```

**Lesson:** [Comparing Numbers and Collections](../../modules/m01/comparing-values/README.md)

## `pytest.raises`

**Purpose:** Checks that the block raises this exception. Derived types are accepted too, so use the most exact one, and keep only the call that must fail inside the block.

**Signature:** `pytest.raises(expected_exception, *, match=None, check=None)`

**Example:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_remove_refuses_more_than_the_stock():
    with pytest.raises(InsufficientStock):
        remove(CABLE, 11)
```

**Lesson:** [Testing Exceptions](../../modules/m01/testing-exceptions/README.md), [Invalid Input and Negative Cases](../../modules/m02/negative-cases/README.md)

## `match`

**Purpose:** Requires the message to fit a regular expression, which is searched anywhere in the text. Without the final `$`, this pattern would also accept "at least 10".

**Signature:** `pytest.raises(expected_exception, match=pattern)`

**Example:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_remove_says_which_value_is_wrong():
    with pytest.raises(ValueError, match="amount must be at least 1$"):
        remove(CABLE, 0)
```

**Lesson:** [Testing Exceptions](../../modules/m01/testing-exceptions/README.md)

## `re.escape`

**Purpose:** Makes `match` read a text literally. Use it when the message has signs such as `.`, `(` or `*`, which mean something else in a regular expression.

**Signature:** `re.escape(pattern)`

**Example:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_load_names_the_broken_file(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("not a list", encoding="utf-8")
    with pytest.raises(ValueError, match=re.escape("stock.json is not a valid")):
        load(path)
```

**Lesson:** [Testing Exceptions](../../modules/m01/testing-exceptions/README.md)

## `caught.value`

**Purpose:** Gives the exception itself, to check a detail that is not in the message. Read it after the block: a line inside the block, after the call that fails, never runs.

**Signature:** `with pytest.raises(expected_exception) as caught:`

**Example:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_the_original_error_is_kept(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("{}", encoding="utf-8")
    with pytest.raises(ValueError) as caught:
        load(path)
    assert str(caught.value.__cause__) == "the file must contain a list of products"
```

**Lesson:** [Testing Exceptions](../../modules/m01/testing-exceptions/README.md), [Reading a Traceback](../../modules/m06/reading-tracebacks/README.md)

## Run the examples

All the examples pass:

```text
$ python -m pytest -q practice/m10/assertions-and-exceptions
.........                                                                [100%]
9 passed in 0.02s
```

## Navigation

[Guide](../../README.md) · [Previous: Configuration Options](../configuration-options/README.md) · [Next: Built-in Markers](../built-in-markers/README.md)
