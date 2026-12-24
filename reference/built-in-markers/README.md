# Built-in Markers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Labels written above a test with `@pytest.mark` that change whether or how it runs.

## `skip`

**Purpose:** Does not run the test, for example because the feature does not exist yet. A skipped test protects nothing, so say in the reason what has to happen before it runs.

**Signature:** `@pytest.mark.skip(reason=None)`

**Example:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.skip(reason="the supplier list does not exist yet")
def test_supplier_of_a_product():
    assert CABLE.supplier == "Example Cables"
```

**Lesson:** [Markers, skip and xfail](../../modules/m01/markers-skip-xfail/README.md)

## `skipif`

**Purpose:** Skips the test only when the condition is true, such as another system or an older Python. A condition that is `True` or `False` requires a `reason`.

**Signature:** `@pytest.mark.skipif(condition, ..., *, reason=...)`

**Example:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.skipif(sys.version_info < (3, 12), reason="needs Python 3.12")
def test_receive_adds_units():
    assert receive(CABLE, 5).quantity == 15
```

**Lesson:** [Markers, skip and xfail](../../modules/m01/markers-skip-xfail/README.md)

## `xfail`

**Purpose:** Runs the test and expects it to fail, to record a known problem. Without `raises`, any error counts as the expected failure, even a typing mistake.

**Signature:** `@pytest.mark.xfail(condition, ..., *, reason=..., run=True, raises=None, strict=strict_xfail)`

**Example:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.xfail(reason="lower case is not accepted yet")
def test_sku_in_lower_case():
    assert Product("cab-001", "USB cable", 10, 4).sku == "CAB-001"
```

**Lesson:** [Markers, skip and xfail](../../modules/m01/markers-skip-xfail/README.md)

## `raises`

**Purpose:** Accepts only this type of error as the expected failure. Any other error is reported as a normal failure.

**Signature:** `@pytest.mark.xfail(raises=exception, reason=...)`

**Example:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.xfail(raises=AssertionError, reason="spaces are not removed yet")
def test_name_loses_the_spaces_around_it():
    assert Product("CAB-001", " USB cable ", 10, 4).name == "USB cable"
```

**Lesson:** [Markers, skip and xfail](../../modules/m01/markers-skip-xfail/README.md)

## `strict`

**Purpose:** Makes the run fail if the marked test passes. Stockroom already does this for all tests with `xfail_strict`, and the argument decides for one test.

**Signature:** `@pytest.mark.xfail(strict=True, reason=...)`

**Example:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.xfail(strict=True, reason="labels are not checked yet")
def test_name_has_a_limit():
    with pytest.raises(ValueError):
        Product("CAB-001", "x" * 1_000, 10, 4)
```

**Lesson:** [Markers, skip and xfail](../../modules/m01/markers-skip-xfail/README.md)

## `parametrize`

**Purpose:** Runs the test once for each case, and each case passes or fails alone. An empty list of cases skips the test instead of failing.

**Signature:** `@pytest.mark.parametrize(argnames, argvalues, *, indirect=False, ids=None, scope=None)`

**Example:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.parametrize("quantity", [0, 3, 4])
def test_low_product_needs_restock(quantity):
    assert needs_restock(Product("CAB-001", "USB cable", quantity, 4)) is True
```

**Lesson:** [Parametrized Tests](../../modules/m02/parametrization/README.md)

## `usefixtures`

**Purpose:** Prepares a fixture whose value the test does not need. It cannot be used on another fixture, which must ask with a parameter.

**Signature:** `@pytest.mark.usefixtures(fixturename1, fixturename2, ...)`

**Example:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.fixture
def no_mail_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)


@pytest.mark.usefixtures("no_mail_server")
def test_mail_needs_a_server():
    with pytest.raises(RuntimeError, match="set STOCKROOM_MAIL_HOST"):
        send_mail("ana@example.com", "subject", "text")
```

**Lesson:** [Your First Fixture](../../modules/m03/first-fixture/README.md)

## `slow`

**Purpose:** Groups tests with a name of your own, to select them with `-m`. The marker alone changes nothing in the test.

**Signature:** `@pytest.mark.slow`, a marker of the project, registered in `markers`

**Example:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.slow
def test_many_small_removals():
    cable = receive(CABLE, 10_000)
    for _ in range(10_000):
        cable = remove(cable, 1)
    assert cable == CABLE
```

**Lesson:** [Markers, skip and xfail](../../modules/m01/markers-skip-xfail/README.md), [Fast and Reliable Integration Tests](../../modules/m05/reliable-integration/README.md)

## Run the examples

One test is skipped, and three fail as expected. The run still succeeds:

```text
$ python -m pytest -q practice/m10/built-in-markers
s.xxx.....                                                               [100%]
6 passed, 1 skipped, 3 xfailed in 0.05s
```

## Navigation

[Guide](../../README.md) · [Previous: Assertions and Exceptions](../assertions-and-exceptions/README.md) · [Next: Parametrization Options](../parametrization-options/README.md)
