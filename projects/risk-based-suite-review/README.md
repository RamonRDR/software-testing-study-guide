# Risk-Based Suite Review

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Review a suite and defend a test strategy based on risk and cost

## Level

Senior. Reserve three to four hours, and at least one of them for the writing.

## Prerequisites

[A Risk-Based Test Strategy](../../modules/m08/risk-based-strategy/README.md), [Reviewing Tests](../../modules/m08/reviewing-tests/README.md) and [Maintaining and Removing Tests](../../modules/m08/test-maintenance/README.md). You also use [Boundary Values](../../modules/m02/boundary-values/README.md), [When There Are Too Many Mocks](../../modules/m04/too-many-mocks/README.md), [Contracts Between Layers](../../modules/m05/contract-between-layers/README.md) and [Refactoring with Tests](../../modules/m08/refactoring-with-tests/README.md). Have the environment active and the terminal in the `stockroom` folder.

## Scenario

A fictional online shop asks you to review the suite below before a busy season. It has 16 cases, all green, and the team feels safe. The person responsible for the shop wants a short text that says what is protected, what is not, and why the time went where it went.

```python
# practice/m09/risk-based-suite-review/start/test_labels.py
import pytest

from stockroom.labels import label
from stockroom.rules import Product


@pytest.mark.parametrize(("name", "text"), [
    ("USB cable", "001 USB CABLE"),
    ("Mouse", "001 MOUSE"),
    ("Keyboard", "001 KEYBOARD"),
    ("USB hub", "001 USB HUB"),
])
def test_shelf_label(name, text):
    assert label(Product("CAB-001", name, quantity=10, reorder_point=4)) == text


def test_box_label():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert label(cable, f=1) == "001 USB CABLE x10"
```

```python
# practice/m09/risk-based-suite-review/start/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize("amount", [1, 2, 3, 4, 5, 6])
def test_paid_order_ships(amount):
    assert decide_order(CABLE, amount, paid=True, backorder_allowed=False) == "ship"


def test_unpaid_order_is_held():
    assert decide_order(CABLE, 3, paid=False, backorder_allowed=False) == "hold"


def test_large_order_is_rejected():
    assert decide_order(CABLE, 500, paid=True, backorder_allowed=False) == "reject"
```

```python
# practice/m09/risk-based-suite-review/start/test_stock.py
from unittest import mock

import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove(stock):
    stock.remove("CAB-001", 3)
    assert stock._products["CAB-001"].quantity == 7


def test_remove_calls_the_rule(stock):
    with mock.patch("stockroom.rules.remove") as remove:
        stock.remove("CAB-001", 3)
    remove.assert_called_once()


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10
```

This is what you found out when you talked to the team:

1. **Orders with several products.** The sales program sends them to the database, `SqliteStock`. Last month two refused orders left the stock wrong, and nobody knew it until the count, three weeks later.
2. **Boxes for the supplier.** `boxes_to_order` was written again this month. One box too few stops the packing for days. One box too many only takes up space.
3. **Decision about an order.** `decide_order` has not changed for two years. An unpaid order that ships is lost money. In a promotion the shop often sells the last units, and an order refused by mistake is a sale that nobody knows was lost.
4. **Labels.** The code is old and does not change. The person at the shelf sees a wrong label at once.
5. **Stock in memory.** The tablet of the stockroom uses `Stock`. A colleague is changing the structure of `stock.py` this week, without changing what it does. The new version is ready, and two tests of the suite fail with it.
6. **Forecast.** `days_left` appears on a screen. Nobody decides anything with it.

Two people read every change in the suite, so the team accepts at most 12 cases until the next review, in three months.

## Requirements

1. Review every test of the three files. For each one, write what it protects and one decision: keep, change, merge or delete, with the reason.
2. Write a risk table for the six facts, with impact, likelihood and decision. Each "high" needs a fact.
3. Write a strategy of at most 200 words: what is tested first, at which level, what stays out, what the suite will cost and when the team looks at it again.
4. Change the suite to follow your strategy. It has at most 12 cases, as pytest counts them.
5. The suite passes on the original Stockroom and also on the new version of `stock.py`. It does not depend on the internal structure of the code.
6. The suite catches the planted defects. They are only in what the facts show as important.
7. The strategy and the suite agree. A test without a line in the table, or a line that says "first" without a test, needs a correction in one of the two.

## Getting started

The suite is in `practice/m09/risk-based-suite-review/start`. This project comes with the folder `code` already done: `code/stock.py` is the new version of your colleague. Do not change it. Run the suite as it is, with that version:

```bash
python practice/check.py m09/risk-based-suite-review --run
```

Two tests fail. Before you correct them, decide whose problem it is. The docstrings of `code/stock.py` promise the same as before. What did the two tests assume?

Write the review and the table before you write any test. It is tempting to begin with the code, but then the strategy only describes what you have already done. When the table is ready, ask of each line whether some test would notice that failure today. For a line about `decide_order`, look at the values and not at the number of cases.

## Check your work

```bash
python practice/check.py m09/risk-based-suite-review
```

The checker runs fixed acceptance tests on `code/stock.py`, to show that the new version follows the rules, and then runs your suite on it. While the suite depends on the internal structure, the message is `your suite must also pass on your code`. Here, "your code" is the version of your colleague. After that, it plants five defects in the original Stockroom.

The checker shows the number of cases, but it does not refuse more than 12. It cannot say whether a test that you deleted was important, and it does not read the strategy. If a defect is `MISSED`, return to the table before you write the test: was the risk there, and did it have a decision?

Judge the texts with the rubric. If you can, give the strategy to somebody who does not program and ask which risk the team accepted. Then compare with the [solution](solution/README.md).

## Rubric

| Criterion | Not yet | Good | Very good |
|---|---|---|---|
| Risk table | Almost everything is "high" | Each value has a fact from the scenario | The order between the lines is clear, and it says what fact would change it |
| Review of the tests | It says that a test is good or bad | It says what each test protects and why it stays, changes or goes | It shows a protection that seemed to exist and did not |
| Strategy | It describes the tools or the number of tests | It says what is first, what stays out and why | A person who does not program understands the accepted risk |
| Suite | It has more cases than the limit, or repeats the same kind of input | Up to 12 cases, and each one can fail for its own reason | Each case has a line in the table, and the new structure of `stock.py` changes no test |
| Honesty | It says that the shop is now safe | It says what was not tested | It says how the team would notice a failure in what was left out |

## Extensions

1. The team gives you two more cases. Where do you spend them, and what would change your mind?
2. A colleague proposes a goal of 95% of coverage in place of the strategy. Run the start suite with coverage of `stockroom/orders.py`, and use the result in your answer.
3. Three months later, the supplier begins to sell single units, and labels are now read by a scanner. Which lines of the table change?

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
