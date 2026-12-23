# State After a Failure

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Verify that a rejected operation leaves the data unchanged

## Prerequisites

[Invalid Input and Negative Cases](../negative-cases/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

The state is the data that the code keeps between calls. The functions in `rules.py` have none, because they return new products. A `Stock` does: it changes in place.

When such an operation refuses something, there are two questions. Did it give the right error? And is the data still as it was before? A test that stops at the error answers only the first. The defect that remains is one of the worst to discover later: the user sees an error, believes that nothing happened, and the stock is already wrong.

The test has four steps: prepare the data, keep a copy of the state, try the operation that must fail, and compare the state with the copy.

## Examples

`add` refuses a repeated SKU. The first product must stay as it was:

```python
# practice/m02/state-after-failure/example/test_add.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


def test_a_refused_product_does_not_replace_the_first_one():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    stock = Stock([cable])

    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))

    assert stock.products() == [cable]
```

The last line is outside the `with` block. Inside it, nothing after the call that raises would run. Here the state has only one product, so `[cable]` is the copy.

The second command shows what the last line is for. It plants a defect: `add` replaces the product and only then raises the error. The project's own suite has a similar test:

```bash
python -m pytest -q practice/m02/state-after-failure/example
python practice/check.py tests/test_stock.py --show m02-add-changes-before-failing
```

## Expected results

```text
$ python -m pytest -q practice/m02/state-after-failure/example
.                                                                        [100%]
1 passed in 0.01s
```

```text
$ python practice/check.py tests/test_stock.py --show m02-add-changes-before-failing
.F.........                                                              [100%]
=================================== FAILURES ===================================
_______________________ test_add_rejects_a_repeated_sku ________________________
suite/test_stock.py:26: in test_add_rejects_a_repeated_sku
    assert stock.get("CAB-001").name == "USB cable"
E   AssertionError: assert 'Another cable' == 'USB cable'
E     
E     - USB cable
E     + Another cable
=========================== short test summary info ============================
FAILED suite/test_stock.py::test_add_rejects_a_repeated_sku - AssertionError:...
1 failed, 10 passed in 0.03s
```

The error was right, with the right message, and that part of the test passed. The failure is in the next line: the stock now has "Another cable". Without that line, the test would pass with the defect.

## Common errors

Checking only the error. Checking only the product that failed: look at the whole state, because the damage is usually in another one. Keeping `before = stock`: that is the same object with another name, and the comparison is always true. Keep `stock.products()`, which returns a new list, and the products in it cannot be changed.

## Safety

After a real operation that fails halfway, do not repeat it before you check the data: the part that worked may be done twice.

## Guided activity

`remove_all` takes units from several products, and its text promises "all of them or none":

```python
# from stockroom/stock.py
    def remove_all(self, amounts):
        """Take units from several products, all of them or none.

        amounts maps each SKU to the units to take.
        """
        changed = {sku: rules.remove(self.get(sku), amount)
                   for sku, amount in amounts.items()}
        self._products.update(changed)
```

The start folder tests a request that must be refused:

```python
# practice/m02/state-after-failure/start/test_remove_all.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove_all_refuses_more_than_the_stock():
    stock = make_stock()
    with pytest.raises(InsufficientStock, match="MOU-001 has 3 units, cannot remove 4"):
        stock.remove_all({"MOU-001": 4, "CAB-001": 1})
```

The planted defect takes the units one product at a time and stops at the first problem. The products are processed in the order in which the dictionary was written. With the amounts in this test, would the state change before the error?

In `practice/m02/state-after-failure/start/test_remove_all.py`, make the suite find the defect. Include a request with a product that is not in the stock, which raises `UnknownProduct`, also from `stockroom.stock`. Then run:

```bash
python practice/check.py m02/state-after-failure
```

Compare with the [answer](../answers/README.md#state-after-a-failure).

## Summary

A refusal has two results: the error and the data left untouched. Keep a copy of the state, let the operation fail after a part that would work, and compare everything.

## Navigation

[Guide](../../../README.md) · [Previous: Invalid Input and Negative Cases](../negative-cases/README.md) · [Next: Invariants and Property Thinking](../invariants-and-properties/README.md)
