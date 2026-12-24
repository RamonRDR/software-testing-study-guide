# M02 Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Answers to the guided activities of M02. Try each activity first. When a question is open, the text says what a good answer needs.

## From a Rule to Test Cases

The sentence has two parts, "the SKUs that need restock" and "in order". The first one also has an answer when no product qualifies:

| Part of the rule | Inputs | Expected result |
|---|---|---|
| Only those that need restock | A low mouse and a full cable | `["MOU-001"]` |
| In order | A low mouse, then a low keyboard | `["KEY-001", "MOU-001"]` |
| None needs restock | A full cable | `[]` |

```python
# practice/m02/from-rule-to-cases/solution/test_to_restock.py
from stockroom.rules import Product
from stockroom.stock import Stock

LOW_MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
LOW_KEYBOARD = Product("KEY-001", "Keyboard", quantity=1, reorder_point=2)
FULL_CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_only_products_that_need_restock_are_listed():
    assert Stock([LOW_MOUSE, FULL_CABLE]).to_restock() == ["MOU-001"]


def test_the_list_is_in_sku_order():
    assert Stock([LOW_MOUSE, LOW_KEYBOARD]).to_restock() == ["KEY-001", "MOU-001"]


def test_the_list_is_empty_when_nothing_needs_restock():
    assert Stock([FULL_CABLE]).to_restock() == []
```

```text
$ python practice/check.py m02/from-rule-to-cases --solution
Tests that pass on the correct code: 3
caught  restock-always: every product needs restock
caught  m02-restock-list-out-of-order: products are listed in the order they were added
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

A stock with a single product can never check the order, and a stock with only low products cannot show that the others are left out. In the second test, the mouse is added first on purpose: if the products were already in order, the defect would not appear.

The third case is not written in the sentence. The empty list is the natural reading, but in a real project it is a good question to ask. A good answer has one row for each part and concrete values in each row.

## Equivalence Partitions

The three tests are in the same group: a positive number that divides the stock exactly. The complete list:

| Group | Expected result | Chosen case |
|---|---|---|
| Positive, whole number of days | 2 | 5 |
| Positive, fraction of a day | 2.5 | 4 |
| Zero or less | `ValueError` | -1 |
| Not a number | `TypeError` | `"2"` |

```python
# practice/m02/equivalence-partitions/solution/test_days_left.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_whole_number_of_days():
    assert days_left(CABLE, 5) == 2


def test_fraction_of_a_day():
    assert days_left(CABLE, 4) == 2.5


def test_daily_use_that_is_not_positive_is_refused():
    with pytest.raises(ValueError, match="daily_use must be greater than 0"):
        days_left(CABLE, -1)


def test_daily_use_that_is_not_a_number_is_refused():
    with pytest.raises(TypeError, match="daily_use must be a number"):
        days_left(CABLE, "2")
```

```text
$ python practice/check.py m02/equivalence-partitions --solution
Tests that pass on the correct code: 4
caught  days-left-rounds: days_left drops the fraction of a day
caught  m02-days-left-accepts-any-number: daily_use may be zero or negative
caught  m02-days-left-converts-text: daily_use that is not a number is converted
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

The second group comes from looking at the results. All the positive numbers look alike as inputs, but only some of them give a fraction, and only those notice that the fraction was dropped. Any other value from the same group is a good choice too. The exact comparison with 2.5 is safe because 2.5 has an exact binary form; for a result such as 10 / 3, use `pytest.approx`.

## Boundary Values

The boundaries are between 0 and 1, the smallest order, and between 6 and 7, the stock:

```python
# practice/m02/boundary-values/solution/test_order_amount.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

MOUSE = Product("MOU-001", "Mouse", quantity=6, reorder_point=2)


def decide(amount):
    return decide_order(MOUSE, amount, paid=True, backorder_allowed=False)


def test_an_order_for_zero_units_is_refused():
    with pytest.raises(ValueError, match="amount must be at least 1"):
        decide(0)


def test_an_order_for_one_unit_ships():
    assert decide(1) == "ship"


def test_an_order_for_the_whole_stock_ships():
    assert decide(6) == "ship"


def test_an_order_for_one_unit_above_the_stock_is_rejected():
    assert decide(7) == "reject"
```

```text
$ python practice/check.py m02/boundary-values --solution
Tests that pass on the correct code: 4
caught  m02-below-minimum-is-accepted: one less than the smallest valid number is accepted
caught  m02-minimum-is-refused: the smallest valid number is refused
caught  decision-refuses-last-unit: an order for the whole stock does not ship
caught  m02-order-ships-one-too-many: an order for one unit above the stock ships
Planted defects caught: 4 of 4
This does not prove that the suite is complete.
```

| Defect | Test that catches it |
|---|---|
| One less than the smallest number is accepted | 0 units |
| The smallest valid number is refused | 1 unit |
| An order for the whole stock does not ship | 6 units |
| An order for one unit above the stock ships | 7 units |

Each defect moves one boundary by one unit, in one direction, and only one of the four tests sees it. That is why two tests for each boundary are needed, and not one. The original values, 3 and 20, are far from both. If you kept them as well, that is fine, but they find none of these defects.

## Parametrized Tests

Two functions have the same name, `test_fraction_of_a_day`. In Python, the second definition replaces the first, so the case with 4 units a day never runs. Nothing fails: the only sign is "2 passed" where the file has three functions. The case that was lost is the only one that finds a dropped fraction, because 10 / 5 and 10 / 0.5 are whole numbers.

```python
# practice/m02/parametrization/solution/test_days_left.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("daily_use", "days"), [
    pytest.param(5, 2, id="whole days"),
    pytest.param(4, 2.5, id="fraction of a day"),
    pytest.param(0.5, 20, id="less than one unit a day"),
])
def test_days_left(daily_use, days):
    assert days_left(CABLE, daily_use) == days
```

```text
$ python -m pytest --collect-only -q practice/m02/parametrization/solution
practice/m02/parametrization/solution/test_days_left.py::test_days_left[whole days]
practice/m02/parametrization/solution/test_days_left.py::test_days_left[fraction of a day]
practice/m02/parametrization/solution/test_days_left.py::test_days_left[less than one unit a day]

3 tests collected in 0.01s
```

```text
$ python practice/check.py m02/parametrization --solution
Tests that pass on the correct code: 3
caught  days-left-rounds: days_left drops the fraction of a day
Planted defects caught: 1 of 1
This does not prove that the suite is complete.
```

In a parametrized test, the cases have no function names to repeat, and each one appears in the list. Other IDs are fine if they say why the case exists. "4" or "case 2" is not enough.

## Decision Tables

The suite never sees `"reject"`. That decision needs two changes from the starting order, not enough stock and no backorder, and the suite makes only one at a time. That is also why it misses the defect that turns every order without stock into a backorder.

```python
# practice/m02/decision-tables/solution/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "decision"), [
    pytest.param(10, True, True, "ship", id="enough, paid, backorder"),
    pytest.param(10, True, False, "ship", id="enough, paid, no backorder"),
    pytest.param(10, False, True, "hold", id="enough, unpaid, backorder"),
    pytest.param(10, False, False, "hold", id="enough, unpaid, no backorder"),
    pytest.param(11, True, True, "backorder", id="short, paid, backorder"),
    pytest.param(11, False, True, "backorder", id="short, unpaid, backorder"),
    pytest.param(11, True, False, "reject", id="short, paid, no backorder"),
    pytest.param(11, False, False, "reject", id="short, unpaid, no backorder"),
])
def test_decision(amount, paid, backorder_allowed, decision):
    assert decide_order(CABLE, amount, paid=paid,
                        backorder_allowed=backorder_allowed) == decision
```

```text
$ python practice/check.py m02/decision-tables --solution
Tests that pass on the correct code: 8
caught  decision-ignores-payment: an unpaid order ships
caught  decision-ignores-backorder: every order without stock waits as a backorder
caught  m02-backorder-needs-payment: an unpaid order without stock is rejected
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

The row "short, unpaid, backorder" catches the defect that asks for payment. It is the only one with an unpaid order where a backorder is allowed and there is not enough stock. In the four-row table it was hidden behind the dash.

Were the eight rows necessary? Here they are cheap, and each dash of the short table is a claim that someone could break. With more conditions, it would be reasonable to test both values only behind the dashes where a mistake is expensive. A good answer says which rows were left out and why.

## Invalid Input and Negative Cases

`Product` checks the SKU first and stops there. The name, the quantity and the reorder point are never reached. With a valid SKU, the error comes from the name, and it is also a `ValueError`:

```pycon
>>> from stockroom.rules import Product
>>> Product("cab-001", "   ", quantity=-1, reorder_point=-1)
Traceback (most recent call last):
  ...
ValueError: sku must look like ABC-123
>>> Product("CAB-001", "   ", quantity=-1, reorder_point=-1)
Traceback (most recent call last):
  ...
ValueError: name must not be empty
```

So if the check of the SKU disappears, the next one takes its place, and the test does not notice.

```python
# practice/m02/negative-cases/solution/test_product.py
import pytest

from stockroom.rules import Product


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


@pytest.mark.parametrize(("changes", "message"), [
    pytest.param({"sku": "cab-001"}, "sku must look like ABC-123", id="lowercase sku"),
    pytest.param({"name": "   "}, "name must not be empty", id="name with only spaces"),
    pytest.param({"quantity": -1}, "quantity must be at least 0", id="negative quantity"),
    pytest.param({"reorder_point": -1}, "reorder_point must be at least 0",
                 id="negative reorder point"),
])
def test_one_invalid_field_is_refused(changes, message):
    with pytest.raises(ValueError, match=message):
        make_product(**changes)


def test_the_valid_product_is_accepted():
    assert make_product().sku == "CAB-001"
```

```text
$ python practice/check.py m02/negative-cases --solution
Tests that pass on the correct code: 5
caught  m02-sku-accepts-lowercase: a SKU with lowercase letters is accepted
caught  m02-name-accepts-spaces: a name with only spaces is accepted
caught  m02-quantity-accepts-negatives: a negative quantity is accepted
caught  m02-reorder-point-accepts-negatives: a negative reorder point is accepted
Planted defects caught: 4 of 4
This does not prove that the suite is complete.
```

`make_product` starts from valid values and changes only what the case names, so each case has a single problem. The message matters here because the four problems raise the same type. Four separate tests are as good as one parametrized test.

The last test protects the others. If `make_product` had an invalid value by mistake, or if `Product` refused everything, it would fail.

## State After a Failure

No. In the original test, the mouse comes first and is the one that fails, so the defect stops before it changes anything. There were two problems: the test did not look at the state, and its inputs could not have changed it.

```python
# practice/m02/state-after-failure/solution/test_remove_all.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock, UnknownProduct


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.mark.parametrize(("amounts", "error"), [
    pytest.param({"CAB-001": 1, "MOU-001": 4}, InsufficientStock, id="second is short"),
    pytest.param({"CAB-001": 1, "KEY-001": 1}, UnknownProduct, id="second is unknown"),
])
def test_a_refused_remove_all_changes_no_product(amounts, error):
    stock = make_stock()
    before = stock.products()

    with pytest.raises(error):
        stock.remove_all(amounts)

    assert stock.products() == before
```

```text
$ python practice/check.py m02/state-after-failure --solution
Tests that pass on the correct code: 2
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
Planted defects caught: 1 of 1
This does not prove that the suite is complete.
```

The cable, which is valid, now comes before the product that fails. With the defect, the cable has 9 units at the end instead of 10. The mouse would still have 3, so checking only the product that failed would miss the defect.

`before` keeps the list that `stock.products()` returned. A comparison with a dictionary of quantities written by hand is equally good. A good answer has the valid product first, the check outside the `with` block, and the whole stock in the comparison.

## Invariants and Property Thinking

The smallest valid quantity is 0, and the smallest valid amount is 1:

```python
# practice/m02/invariants-and-properties/solution/test_round_trip.py
from stockroom.rules import Product, receive, remove


def test_receive_then_remove_gives_the_same_product():
    for quantity in range(0, 21):
        for amount in range(1, 21):
            cable = Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)
            back = remove(receive(cable, amount), amount)
            assert back == cable, f"{quantity} in stock, {amount} received"


def test_receive_adds_the_exact_amount():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(cable, 5).quantity == 15
```

```text
$ python practice/check.py m02/invariants-and-properties --solution
Tests that pass on the correct code: 2
caught  receive-ignores-amount: receive always adds one unit
caught  remove-ignores-amount: remove always takes one unit
caught  remove-rejects-last-unit: remove refuses to empty the stock
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

The loops check 21 × 20 = 420 cases. The defect that refuses to empty the stock appears only when the starting quantity is 0, because only then does the removal take everything:

```text
$ python practice/check.py m02/invariants-and-properties --solution --show remove-rejects-last-unit
F.                                                                       [100%]
=================================== FAILURES ===================================
_______________ test_receive_then_remove_gives_the_same_product ________________
suite/test_round_trip.py:9: in test_receive_then_remove_gives_the_same_product
    back = remove(receive(cable, amount), amount)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
stockroom/rules.py:53: in remove
    raise InsufficientStock(
E   stockroom.rules.InsufficientStock: CAB-001 has 1 units, cannot remove 1
=========================== short test summary info ============================
FAILED suite/test_round_trip.py::test_receive_then_remove_gives_the_same_product
1 failed, 1 passed in 0.02s
```

A loop that starts at 1 would miss it, however large the numbers were. More cases do not replace the boundaries.

The round trip can never see a defect that is undone on the way back. If `receive` and `remove` both used 1 instead of the amount, the product would come back the same. That is why the solution also keeps an example with an exact result, 10 plus 5 is 15. The checker does not ask for it, but a good answer explains why it is there.

[Back to the guide](../../../README.md)
