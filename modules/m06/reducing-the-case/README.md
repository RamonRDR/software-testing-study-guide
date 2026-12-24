# Reducing the Failing Case

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Remove what is irrelevant until only the cause of the failure remains

## Prerequisites

[Reproducing a Defect](../reproducing-a-defect/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A real case brings many things that have nothing to do with the defect. Reducing it means removing them until each thing that remains is necessary for the failure. What is left points to the cause.

Work in small steps, and run the test after each one:

1. Remove a part. Begin with half of the data, because that is fast.
2. If the test still fails in the same way, the part was irrelevant. Leave it out.
3. If the test passes, the part was necessary, alone or together with another. Put it back and remove something else.
4. Stop when removing any part makes the test pass.

At the end, simplify the values that remain, such as large numbers, in the same way.

## Examples

This function adds the units of each family of products. A family is made of the products whose SKU starts with the same letters. With six products, units disappear. The list of the test shows each step of the reduction:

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

At the end of the steps, the case has its own small test:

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

In the first command, `--tb=no` hides the tracebacks and `-rpf` lists the tests that passed and the ones that failed. Here only the result of each step matters:

```bash
python -m pytest -q --tb=no -rpf practice/m06/reducing-the-case/example/test_steps.py
python -m pytest -q --tb=short practice/m06/reducing-the-case/example/test_reduced.py
```

## Expected results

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

Each half passes alone, so the failure needs something from both. Both halves stay, and the products leave one at a time. B and C are irrelevant. Without D it passes, so D goes back. F is irrelevant.

A, D and E remain, and removing any of them makes the test pass. Read what they are: two products of the family `CAB` with another family between them. This points to the cause: `groupby` joins only the elements that are next to each other, and the second group of `CAB` replaces the first. A correction is to sort the products by SKU before grouping them.

With one unit in each product, the failure is even easier to read:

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

## Common errors

Removing several things at once and not knowing which one mattered. Accepting any failure: if the message changes, you may be looking at another defect. Concluding that a part is innocent because the test passes with it alone: here both halves passed. Correcting the code in the middle of the reduction.

## Safety

Reduce a copy, and keep the original case until you finish. Reduction also helps with privacy: at the end, no real data should remain.

## Guided activity

`busiest` should return the SKU with the most units removed. With these eight lines, it returns the wrong product:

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

Do not correct anything yet. Remove lines from `LINES`, running the test after each step, until only two remain and the test still fails. Then make the numbers as small as you can. What do two numbers need for the failure to appear, and what does that say about the cause? Compare with the [answer](../answers/README.md#reducing-the-failing-case).

## Summary

Remove a part, run, and keep the removal only if the same failure remains. When nothing else can leave, what is left describes the cause.

## Navigation

[Guide](../../../README.md) · [Previous: Reproducing a Defect](../reproducing-a-defect/README.md) · [Next: Regression Tests](../regression-tests/README.md)
