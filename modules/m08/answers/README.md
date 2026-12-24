# M08 Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Answers to the guided activities of M08. Try each activity first. When a question is open, the text says what a good answer needs.

## The TDD Cycle

**Cycle 1.** The red step obtains 0 instead of 2. The simplest change asks nothing about the units in stock, because no test does. It needs `needs_restock` in the import from `stockroom.rules`:

```python
def boxes_to_order(product, target, box):
    if needs_restock(product):
        return target // box
    return 0
```

**Cycle 2.** The function answers 5 instead of 4, because it ignores the 4 units:

```python
def boxes_to_order(product, target, box):
    if needs_restock(product):
        return (target - product.quantity) // box
    return 0
```

**Cycle 3.** 16 units are missing, and `16 // 10` gives 1 instead of 2. Adding `box - 1` before the division counts a part of a box as a whole one:

```python
def boxes_to_order(product, target, box):
    if needs_restock(product):
        return (target - product.quantity + box - 1) // box
    return 0
```

**Refactor.** The case without an order goes first, and the missing units receive a name:

```python
def boxes_to_order(product, target, box):
    if not needs_restock(product):
        return 0
    missing = target - product.quantity
    return (missing + box - 1) // box
```

These are the tests at the end, on the function of Stockroom:

```python
# practice/m08/tdd-cycle/solution/test_boxes.py
from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_above_the_reorder_point_needs_no_order():
    assert boxes_to_order(cable(5), target=20, box=10) == 0


def test_empty_stock_needs_the_whole_target():
    assert boxes_to_order(cable(0), target=20, box=10) == 2


def test_units_in_stock_are_not_ordered_again():
    assert boxes_to_order(cable(4), target=20, box=4) == 4


def test_part_of_a_box_needs_a_whole_box():
    assert boxes_to_order(cable(4), target=20, box=10) == 2
```

```text
$ python practice/check.py m08/tdd-cycle --solution
Tests that pass on the correct code: 4
caught  boxes-ignore-reorder-point: a product above its reorder point is ordered too
caught  boxes-forget-stock: the units already in stock are ignored
caught  boxes-round-down: the order leaves out the last box when it is not full
caught  boxes-one-too-many: an exact number of boxes gets one more box
Planted defects caught: 4 of 4
This does not prove that the suite is complete.
```

Your names may be different. What matters is that you saw each new test fail before you changed the function. If the checker still says `MISSED` for every defect, your own function is still in the file. The function of Stockroom also refuses a box without units and a target that is too low. Those would be the next lines of the list.

## Refactoring with Tests

1. One possible result, after three steps: `needs_restock`, then `units_to_order`, then `order_line`:

```python
# from practice/m08/refactoring-with-tests/solution/test_order_text.py
def units_to_order(product):
    """Return the units that bring the product to twice its reorder point."""
    return product.reorder_point * 2 - product.quantity


def order_line(product):
    units = units_to_order(product)
    word = "unit" if units == 1 else "units"
    return f"{product.sku}: {units} {word}\n"


def order_text(products):
    """Return one line for each product that needs restock."""
    return "".join(order_line(p) for p in products if needs_restock(p))
```

```text
$ python -m pytest -q practice/m08/refactoring-with-tests/solution
..                                                                       [100%]
2 passed in 0.01s
```

2. (a) and (c) are refactorings: whoever calls the function receives the same text. The callers in the file pass the list by position, so the name of the parameter can also change here. (b) and (d) change the behavior. (b) could pass unnoticed: the products of the test are already in alphabetical order, so the tests stay green. This is a reason to look at the protection before you start.

3. Keep the line as it is, and note it. The solution also gives `CAB-001: 0 units`. Asking the supplier for 0 units is probably a mistake, but correcting it is a change of rule: it needs a decision, a test of its own and another commit. If you want protection during the refactoring, record today's result in a test. The next lesson is about this.

## Testing Legacy Code

```python
# from practice/m08/legacy-code/solution/test_label_today.py
def test_a_name_with_exactly_the_width_is_not_cut():
    assert label(product("USB cable"), w=9) == "001 USB CABLE"


def test_box_label_shows_the_units():
    assert label(product(quantity=10), f=1) == "001 USB CABLE x10"


def test_box_label_of_a_low_product_has_no_mark():
    assert label(product(quantity=3), f=1) == "001 USB CABLE x3"


def test_spaces_around_the_name_are_removed():
    assert label(product("  USB cable ")) == "001 USB CABLE"
```

```text
$ python practice/check.py m08/legacy-code --solution
Tests that pass on the correct code: 5
caught  label-cuts-one-more: a name with exactly the full width is cut
caught  label-marks-box: the box label loses its units when the stock is low
caught  m08-label-keeps-spaces: the spaces around the name are printed
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

1. With `w=9`, "USB cable" has exactly 9 characters, counting the space, and is not cut.
2. No. The box label of a low product shows only the units. This may be on purpose or not. The test records it, and a person decides.
3. The spaces are removed.

`tests/test_labels.py` also records that the mark does not count in the width: with `w=9`, a low product gives `001 * USB CABLE`, which is longer than 9 characters. It also records the shelf label with 0 units and the box label with 0 units. A good answer names at least one point that your tests do not record, and says whether a change there would be noticed.

## A Risk-Based Test Strategy

One possible table:

| Risk | Impact | Likelihood | Decision |
|---|---|---|---|
| CSV import | High: wrong quantities that nobody checks | High: the file changed three times this year | First, integration test with a real file in `tmp_path` |
| Daily alert | High: products run out and only the log knows | High: the server stopped twice last month | First, unit test of `notify` with a fake mail function |
| API removals | High: orders that cannot be sent | Low: short code that rarely changes | Next in line |
| Labels | Low: the person at the shelf sees the mistake | Low: the code has not changed in years | Later. Record the behavior before the next change |
| Order of the list | Low: people take longer | Low: nothing suggests a change | Not now |

The API is the difficult line. Its impact is as high as that of the first two, but no fact makes the failure likely now. Another choice is acceptable if a fact supports it, for example that the other program will begin to use the API next week. A good answer uses the facts, leaves something out and says why.

The command shows that `tests/test_alerts.py` fails with the planted defect: an alert that failed and counts as sent is already noticed. So this part needs no new test, and the time goes to what is not protected. For the alert, you could ask about other defects, such as a failure that leaves nothing in the log. This changes the plan, but not the table: the risk is still high, and now it has protection.

## Reviewing Tests

1. `test_received_units_are_added` needs no change. It has clear values, one rule and a name that explains it.

2. Possible comments:

- `test_remove_all`: "The last `assert` is inside the `with` block, after the line that raises the exception, so it never runs. If a refused removal changed the first product, the test would still pass. Could you move it out of the block and put the rule in the name?"
- `test_to_restock`: "The expected list is calculated with `needs_restock`, the same function that the code uses. If that rule is wrong, both sides are wrong together. Could you write the SKUs by hand? The keyboard is exactly at its reorder point, so it is a good case."
- `test_days_left`: "Without a comparison, any number other than 0 passes. 10 units at 4 a day last 2.5 days, and a result of 2 would not be noticed. Could you compare with 2.5?"

3. The corrected tests:

```python
# from practice/m08/reviewing-tests/solution/test_pull_request.py
def test_a_refused_removal_changes_no_product():
    stock = make_stock()
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10


def test_products_at_or_below_the_reorder_point_need_restock():
    assert make_stock().to_restock() == ["KEY-001", "MOU-001"]


def test_days_left_keeps_the_fraction():
    assert days_left(make_stock().get("CAB-001"), daily_use=4) == 2.5
```

```text
$ python practice/check.py m08/reviewing-tests --solution
Tests that pass on the correct code: 4
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  days-left-rounds: days_left drops the fraction of a day
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

`needs_restock` also leaves the import, because the test no longer uses it.

## The Suite in CI

**Part 1**

1. No. `testing-smoke` has `needs: quality`, so it begins only when `quality` has passed on both systems. A failure in the first job hides the result of the second, so correct it first.
2. A good answer names three of these: the other system; the order from the last test to the first; the complete branch coverage; the versions of the lock in a new environment; the examples of the lessons; the checks of the job `quality`.

**Part 2**

1. `test_an_accent_is_kept` fails. With `encoding="cp1252"` in `write_text`, `ç` is written as one byte that is not valid UTF-8, and `read_products` raises `UnicodeDecodeError`. `test_a_good_row_is_imported` passes because its letters have the same bytes in both encodings.

2. The search makes both tests fail, because both files are written without an encoding. The one that passes in CI today would fail on the day when somebody writes an accent in it. The correction is the same in both. This is the second test:

```python
# from practice/m08/suite-in-ci/solution/test_supplier_rows.py
def test_an_accent_is_kept(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(HEADER + "CAB-001,Cabo de força,10,4\n", encoding="utf-8")
    assert [p.name for p in read_products(path).products] == ["Cabo de força"]
```

```text
$ python -X warn_default_encoding -m pytest -q --tb=no -W error::EncodingWarning practice/m08/suite-in-ci/solution
..                                                                       [100%]
2 passed in 0.02s
```

The importer needs no change. It already says which encoding it reads.

## Maintaining and Removing Tests

1. Update it. The rule changed on purpose, and the documentation of the function confirms it: with enough stock, a paid order ships. Merging it with `test_paid_order` or deleting it would lose the case at the limit, which no other test checks.

2. One possible result:

- `test_paid_order` stays, with the name of the rule.
- `test_paid_order_with_four_units` is merged with it: 3 and 4 units, with 10 in stock, are the same kind of input.
- `test_the_decision_is_text` is deleted: the other tests compare with exact texts, so they already fail with anything else.
- The three tests at the end stay as they are. Each one protects a different result.

```python
# from practice/m08/test-maintenance/solution/test_decisions.py
def test_a_paid_order_ships():
    assert decide(3) == "ship"


def test_an_order_can_take_the_whole_stock():
    assert decide(10) == "ship"


def test_an_unpaid_order_is_held():
    assert decide(3, paid=False) == "hold"


def test_an_order_above_the_stock_can_wait():
    assert decide(11, backorder_allowed=True) == "backorder"


def test_an_order_above_the_stock_is_rejected():
    assert decide(11) == "reject"
```

```text
$ python practice/check.py m08/test-maintenance --solution
Tests that pass on the correct code: 5
caught  decision-refuses-last-unit: an order for the whole stock does not ship
caught  decision-ignores-payment: an unpaid order ships
caught  decision-ignores-backorder: every order without stock waits as a backorder
caught  m08-order-never-waits: an order that could wait is rejected
Planted defects caught: 4 of 4
This does not prove that the suite is complete.
```

3. Without the test of the whole stock, the checker says `MISSED  decision-refuses-last-unit`. This is the protection that would be lost by deleting the test only because it was failing.

The checker does not force you to remove the repeated tests, because they do no harm to the result. That decision is yours, and the reason belongs in the commit message.

[Back to the guide](../../../README.md)
