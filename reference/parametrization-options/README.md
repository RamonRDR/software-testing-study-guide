# Parametrization Options

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Ways to run one test over several cases with `@pytest.mark.parametrize`, and to give each case a readable name.

## `argnames`

**Purpose:** Names the values of each case, as one text or a tuple of texts. The function must have parameters with the same names.

**Signature:** `@pytest.mark.parametrize(argnames, argvalues)`

**Example:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize(("amount", "left"), [(1, 9), (10, 0)])
def test_remove_leaves_the_rest(amount, left):
    assert remove(CABLE, amount).quantity == left
```

**Lesson:** [Parametrized Tests](../../modules/m02/parametrization/README.md)

## `argvalues`

**Purpose:** Gives the cases, one for each run of the test. Any list or range works, and with several names each case is a tuple.

**Signature:** `@pytest.mark.parametrize("name", argvalues)`

**Example:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize("amount", range(1, 4))
def test_receive_then_remove_changes_nothing(amount):
    assert remove(receive(CABLE, amount), amount) == CABLE
```

**Lesson:** [Parametrized Tests](../../modules/m02/parametrization/README.md), [Invariants and Property Thinking](../../modules/m02/invariants-and-properties/README.md)

## `pytest.param`

**Purpose:** Holds the values of one case together with its name or its markers. Use it when the values alone do not say why the case exists.

**Signature:** `pytest.param(*values, marks=(), id=None)`

**Example:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize(("quantity", "expected"), [
    pytest.param(4, True, id="at the point"),
    pytest.param(5, False, id="one above"),
])
def test_needs_restock(quantity, expected):
    assert needs_restock(Product("CAB-001", "USB cable", quantity, 4)) is expected
```

**Lesson:** [Parametrized Tests](../../modules/m02/parametrization/README.md), [Boundary Values](../../modules/m02/boundary-values/README.md)

## `id`

**Purpose:** Names one case. The name appears in brackets in the report and is part of the node ID, so say what is special about the case.

**Signature:** `pytest.param(*values, id="name of the case")`

**Example:**

```text
$ python -m pytest -q --collect-only practice/m10/parametrization-options/test_cases.py::test_needs_restock
practice/m10/parametrization-options/test_cases.py::test_needs_restock[at the point]
practice/m10/parametrization-options/test_cases.py::test_needs_restock[one above]

2 tests collected in 0.01s
```

**Lesson:** [Parametrized Tests](../../modules/m02/parametrization/README.md)

## `ids`

**Purpose:** Names all the cases in one list, in the same order and with the same length. When a case is inserted in the middle, both lists must change, so prefer `id` for long tables.

**Signature:** `@pytest.mark.parametrize(argnames, argvalues, ids=[...])`

**Example:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize("amount", [0, -1], ids=["zero", "negative"])
def test_receive_refuses(amount):
    with pytest.raises(ValueError):
        receive(CABLE, amount)
```

**Lesson:** [Parametrized Tests](../../modules/m02/parametrization/README.md)

## `marks`

**Purpose:** Puts a marker on one case only. Here `-m "not slow"` leaves out the case with 10,000 deliveries and keeps the other.

**Signature:** `pytest.param(*values, marks=marker)`

**Example:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize("times", [
    10,
    pytest.param(10_000, marks=pytest.mark.slow),
])
def test_many_deliveries(times):
    cable = CABLE
    for _ in range(times):
        cable = receive(cable, 1)
    assert cable.quantity == 10 + times
```

**Lesson:** [Parametrized Tests](../../modules/m02/parametrization/README.md), [Markers, skip and xfail](../../modules/m01/markers-skip-xfail/README.md)

## Two `parametrize` markers

**Purpose:** Runs every combination of the two lists, here 2 × 2 = 4 cases. The number grows fast, so use it only when one check holds for all the combinations.

**Signature:** `@pytest.mark.parametrize(...)` `@pytest.mark.parametrize(...)`

**Example:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize("amount", [11, 12])
@pytest.mark.parametrize("paid", [True, False])
def test_payment_does_not_matter_without_stock(amount, paid):
    assert decide_order(CABLE, amount, paid=paid, backorder_allowed=False) == "reject"
```

**Lesson:** [Decision Tables](../../modules/m02/decision-tables/README.md), [Invariants and Property Thinking](../../modules/m02/invariants-and-properties/README.md)

## Run the examples

Six test functions become 15 tests:

```text
$ python -m pytest -q practice/m10/parametrization-options
...............                                                          [100%]
15 passed in 0.04s
```

## Navigation

[Guide](../../README.md) · [Previous: Built-in Markers](../built-in-markers/README.md) · [Next: Fixture Options](../fixture-options/README.md)
