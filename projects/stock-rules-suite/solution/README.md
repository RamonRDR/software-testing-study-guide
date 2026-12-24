# Stock Rules Suite: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

One file for each function. The tests of `receive`:

```python
# practice/m09/stock-rules-suite/solution/test_receive.py
import pytest

from stockroom.rules import Product, receive

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_the_amount_and_keeps_the_other_fields():
    expected = Product("CAB-001", "USB cable", quantity=35, reorder_point=4)
    assert receive(CABLE, 25) == expected


def test_receive_accepts_one_unit():
    assert receive(CABLE, 1).quantity == 11


def test_receive_refuses_zero_units():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        receive(CABLE, 0)
```

The tests of `remove`, which has two boundaries:

```python
# practice/m09/stock-rules-suite/solution/test_remove.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_remove_takes_the_amount_and_keeps_the_other_fields():
    expected = Product("CAB-001", "USB cable", quantity=6, reorder_point=4)
    assert remove(CABLE, 4) == expected


def test_remove_accepts_one_unit():
    assert remove(CABLE, 1).quantity == 9


def test_remove_accepts_the_whole_stock():
    assert remove(CABLE, 10).quantity == 0


def test_remove_refuses_one_unit_above_the_stock():
    message = "CAB-001 has 10 units, cannot remove 11"
    with pytest.raises(InsufficientStock, match=message):
        remove(CABLE, 11)


def test_remove_refuses_zero_units():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        remove(CABLE, 0)
```

And the tests of the reorder point:

```python
# practice/m09/stock-rules-suite/solution/test_restock.py
from stockroom.rules import Product, needs_restock


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_one_unit_below_the_reorder_point_needs_restock():
    assert needs_restock(cable(3))


def test_the_reorder_point_itself_needs_restock():
    assert needs_restock(cable(4))


def test_one_unit_above_the_reorder_point_does_not_need_restock():
    assert not needs_restock(cable(5))
```

## Expected result

```text
$ python practice/check.py m09/stock-rules-suite --solution
Tests that pass on the correct code: 11
caught  receive-ignores-amount: receive always adds one unit
caught  m09-receive-refuses-one-unit: receive needs at least two units
caught  m01-receive-accepts-zero: receive accepts zero units
caught  remove-ignores-amount: remove always takes one unit
caught  remove-rejects-last-unit: remove refuses to empty the stock
caught  m09-remove-lets-one-too-many: one unit above the stock is not refused as such
caught  m09-remove-accepts-zero: remove accepts zero units
caught  m09-restock-only-at-the-point: a product below its reorder point is not listed
caught  m09-restock-one-early: one unit above the reorder point needs restock
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
Planted defects caught: 10 of 10
This does not prove that the suite is complete.
```

Your number of tests may be different. What matters is that each boundary has two neighbors and that you can say why each test exists.

## Decisions

**The cases came from a list.** This is the one behind the solution, for a product with 10 units and reorder point 4:

| Rule | Ordinary case | Boundary and its neighbors |
|---|---|---|
| `receive`: at least 1 | 25 gives 35 | 0 is refused, 1 gives 11 |
| `remove`: at least 1 | 4 gives 6 | 0 is refused, 1 gives 9 |
| `remove`: never more than the stock | 4 gives 6 | 10 gives 0, 11 is refused |
| `needs_restock`: at or below the point | 3 says yes | 4 says yes, 5 says no |

**Eleven units, not fifty.** With the defect `m09-remove-lets-one-too-many`, an order for 50 units is still refused in the right way. Only 11 shows the problem: the check of `remove` lets it pass, and `Product` then refuses a quantity of -1 with `ValueError`. A test that expected any exception would be satisfied. This one expects `InsufficientStock`, because the callers of `remove` treat that error in a different way.

**The reorder point has three tests.** Two neighbors, 4 and 5, are enough for the boundary. The quantity 3 represents every product below the point, and it is the ordinary case of this rule. A defect that accepts only the exact number, `==` in place of `<=`, passes with 4 and 5 and fails with 3.

**One test for each operation compares the whole product.** The original tests looked only at the quantity. Comparing with a complete `Product` checks the last rule of the list in one line. The boundary tests still look only at the quantity, because that is their subject, and a failure there is shorter to read.

**The product `CABLE` is shared by the tests of a file.** This is safe because a `Product` cannot be changed: each operation returns a new one. With an object that changes, each test would need its own.

**Alternatives refused:**

- One long test for each function. The first failure would hide the others, and the report would say less.
- A calculation in the expected value, such as `CABLE.quantity + 25`. It repeats the code, and whoever makes the same mistake twice sees a green test.
- More ordinary cases, such as 2, 3 and 7. They belong to the same group as 4, so they add time and no protection.
- Tests for text or `None` as the amount. They are useful, but they are not in the rules of this project. The next project is about validation.

## Extensions

**1. Parametrized tests.** The three cases of the reorder point have the same action and the same kind of check, so they fit in one test. The refusal of zero units is the same for both operations and also fits:

```python
# practice/m09/stock-rules-suite/extension/test_unit_cases.py
import pytest

from stockroom.rules import Product, needs_restock, receive, remove

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize("operation", [receive, remove])
def test_zero_units_are_refused(operation):
    with pytest.raises(ValueError, match="amount must be at least 1"):
        operation(CABLE, 0)


@pytest.mark.parametrize(("quantity", "expected"), [
    pytest.param(3, True, id="one below"),
    pytest.param(4, True, id="at the point"),
    pytest.param(5, False, id="one above"),
])
def test_restock_around_the_reorder_point(quantity, expected):
    product = Product("CAB-001", "USB cable", quantity, reorder_point=4)
    assert needs_restock(product) is expected
```

Keep the refusal of 11 units apart from the refusal of 0: the error is different and the reason is too. A parametrized test that needs an `if` to decide what to check is really two tests.

**2. A planted defect of your own.** Make the copy next to the folder of the guide, and work only in it:

```bash
python -c "import shutil; shutil.copytree('.', '../../planted')"
cd ../../planted
python -m pytest -q practice/m09/stock-rules-suite/start
```

In the copy, the end of `receive` becomes:

```python
return replace(product, quantity=product.quantity + amount, reorder_point=0)
```

With only the quantity in the checks, every test passes. The comparison with the whole product fails, because the result has reorder point 0 where 4 was expected. In real use, this product would leave the restock list as soon as somebody received a delivery. When you finish, go back to the `stockroom` folder of the guide and delete `planted`.

**3. The property.**

```python
# practice/m09/stock-rules-suite/extension/test_round_trip.py
from stockroom.rules import Product, receive, remove


def test_removing_what_was_received_returns_the_same_product():
    for stock in range(4):
        product = Product("CAB-001", "USB cable", stock, reorder_point=4)
        for amount in range(1, 6):
            assert remove(receive(product, amount), amount) == product
```

The property can never find a defect that does the same wrong thing in both directions, or that is outside the two functions. The three defects of `needs_restock` are invisible to it. So are the two that accept zero and the one that lets one unit too many pass, because the loop only uses amounts that both functions must accept. A property adds to the examples with exact results. It does not replace them.

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
