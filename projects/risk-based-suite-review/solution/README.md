# Risk-Based Suite Review: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

This is one good answer, not the only one. Yours may differ, if each decision has a reason that comes from the facts.

**Review of the tests**

| Test | What it protects | Decision |
|---|---|---|
| `test_shelf_label`, 4 cases | The common shelf label. The four names are the same kind of input | Merge into one case |
| `test_box_label` | The units on the label of a box | Keep |
| `test_paid_order_ships`, 6 cases | A paid order far from the limit. The largest amount is 6, with 10 in stock | Merge into one case, on the limit |
| `test_unpaid_order_is_held` | Nothing leaves without payment | Keep |
| `test_large_order_is_rejected` | An order far above the stock | Change to 11, the first amount that does not fit |
| `test_remove` | The units that leave, but it reads `_products`, which is internal | Change to use `get` |
| `test_remove_calls_the_rule` | That one function calls another. It passes even if the result is wrong | Delete |
| `test_refused_order_changes_nothing` | A refused order, only in memory | Keep, and run it on the database too |

**Risk table**

| What may go wrong | Impact | Likelihood | Decision |
|---|---|---|---|
| A refused order takes units from some products in the database | High: the stock is wrong for weeks | High: it happened twice last month | First, integration test with SQLite |
| The order to the supplier has one box too few | High: the packing stops for days | High: the code is new | First, unit test on the limit of a full box |
| An unpaid order ships, or the last units are refused | High: lost money, and nobody notices a lost sale | Low: two years without changes | Second. The unit tests cost little |
| The new `stock.py` changes a result | Medium: people see the tablet and count by hand | High: it is changing this week | Second. The same tests run on both stocks |
| A wrong label | Low: seen at once | Low: old code | One case for each kind of label |
| A wrong forecast | Low: nobody decides with it | Low: nothing suggests a change | No test. Look again if somebody begins to use it |

**Strategy**

"We test first what can go wrong without anybody seeing it. That means orders with several products in the real database, and the number of boxes that we ask from the supplier. The database is tested with SQLite, because the failure of last month was in how the changes are saved. The rules are tested alone, on the values where the answer changes.

The suite has 11 cases and runs in less than a second. We removed nine cases that repeated others or could not find a wrong result, and added four where a failure costs more.

We accept three risks. The forecast has no test. The marks of the labels for low and empty stock have no test, and the person at the shelf will notice a mistake. Orders that wait for new stock have no test, because the shop did not report that it uses them. Please tell us if this is wrong.

The green suite does not say that the shop has no defects. We look at this table again in three months, or earlier if an accepted risk happens."

**The suite**

```python
# practice/m09/risk-based-suite-review/solution/test_labels.py
from stockroom.labels import label
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_shelf_label():
    assert label(CABLE) == "001 USB CABLE"


def test_box_label_has_the_units():
    assert label(CABLE, f=1) == "001 USB CABLE x10"
```

```python
# practice/m09/risk-based-suite-review/solution/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "decision"), [
    pytest.param(10, True, "ship", id="paid, all the units"),
    pytest.param(10, False, "hold", id="unpaid"),
    pytest.param(11, True, "reject", id="one unit too many"),
])
def test_decision(amount, paid, decision):
    assert decide_order(CABLE, amount, paid=paid, backorder_allowed=False) == decision
```

```python
# practice/m09/risk-based-suite-review/solution/test_stock.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


@pytest.fixture(params=["memory", "sqlite"])
def stock(request):
    if request.param == "memory":
        yield Stock([CABLE, MOUSE])
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            stock = SqliteStock(connection)
            stock.add(CABLE)
            stock.add(MOUSE)
            yield stock


def test_remove_takes_the_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.products() == [CABLE, MOUSE]
```

```python
# practice/m09/risk-based-suite-review/solution/test_purchasing.py
import pytest

from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product


@pytest.mark.parametrize(("target", "boxes"), [
    pytest.param(22, 2, id="exactly two full boxes"),
    pytest.param(23, 3, id="one unit more"),
])
def test_boxes_reach_the_target(target, boxes):
    cable = Product("CAB-001", "USB cable", quantity=2, reorder_point=4)
    assert boxes_to_order(cable, target=target, box=10) == boxes
```

## Expected result

```text
$ python practice/check.py m09/risk-based-suite-review --solution
Acceptance tests that pass on your code: 5
Tests that pass on the correct code: 11
caught  database-saves-before-failing: a failed remove_all keeps the changes made before the error
caught  boxes-round-down: the order leaves out the last box when it is not full
caught  decision-ignores-payment: an unpaid order ships
caught  decision-refuses-last-unit: an order for the whole stock does not ship
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 5 of 5
This does not prove that the suite is complete.
```

There are 11 cases where there were 16. `code/stock.py` did not change.

## Decisions

**The start suite was large in the wrong place.** Ten of its 16 cases were shelf labels and paid orders of 1 to 6 units. With them, `decide_order` seemed the best protected function, and still an order for the 10 units in stock could be refused without any red test.

**The fragile tests were wrong, not the refactoring.** Nobody promised that a `Stock` has an attribute `_products`, or that it calls `rules.remove` through its module. The docstrings promise what comes out. With tests on that, the refactoring does not touch the suite, and the suite can say something about the refactoring.

**One set of tests for the two stocks.** The table asked for a test of the database and for care with the new `stock.py`. The fixture with two parameters gives both, and costs only two more cases. It uses SQLite in memory: the fact is about undoing changes, and that does not need a file.

**Two cases for the boxes.** An exact number of boxes and one unit more are the two sides of the limit. One box too many costs little, but the first case comes almost free and keeps the pair readable.

**Rejected: a test for each function, so that no file is empty.** It spreads the 12 cases evenly, and the risk is not spread evenly.

**Rejected: keeping `test_remove_calls_the_rule` "just in case".** With the wrong units, it stays green. With a correct refactoring, it turns red. It gives the wrong answer in both situations.

## Extensions

1. A good place is `Stock.receive` and `SqliteStock.receive`: deliveries also change the quantity, and no case tests them. Another is a product above its reorder point, which must order 0 boxes. You would change your mind with a fact, for example that customers now wait for new stock. Then the two cases go to `backorder`.
2. With `--cov=stockroom.orders --cov-branch`, the report gives 100% for `orders.py`. Even so, the start suite does not notice an order for the last units being refused, and no test ever receives `backorder`. The choice between `backorder` and `reject` is in a single line, so running one of them already counts as covered. A goal of coverage would say that this file is finished. It would also lead the team to write tests for the labels and the forecast, where lines are missing and little is lost. Coverage is useful to ask what nobody runs, and the table says whether that matters.
3. The line of the boxes loses its reason if the supplier no longer sells boxes: the test goes when the function goes, and not before. The line of the labels goes up. A person noticed a wrong label at once, but a scanner may read it and continue, so the impact becomes high until you find out what the scanner does. The strategy is written with the facts of one day, and that is why it has a date for the next review.

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
