# Junior Quiz

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Level:** Junior

**How to use.** Answer the 12 questions before you open the answers. The comparison is exact: the letter, true or false, or the same text. A result does not certify a level. It shows which lessons to read again.

## Question 1

`quiz-junior-01` · Difficulty: easy

Six tests check `remove`, and all of them pass. What does this result prove?

- a) The function has no defect in the rules that its documentation describes
- b) The function gives the expected result in the six cases that were run
- c) The tests ran every line of the function at least once
- d) The next change to the function will not break these six cases

## Question 2

`quiz-junior-02` · Difficulty: easy

This test passes. Which sentence about it is true?

```python
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3)
```

- a) It would fail if `remove` took 4 units instead of 3
- b) It would fail if `remove` returned a product with 0 units
- c) It would show 6 and 7 in the report if one unit too many left
- d) It would still pass if `remove` returned the product unchanged

## Question 3

`quiz-junior-03` · Difficulty: medium

What does this code print?

```python
from stockroom.rules import Product, receive, remove

cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
remove(cable, 3)
receive(cable, 5)
print(cable.quantity)
```

Write the exact text, with the same capital letters and spaces.

## Question 4

`quiz-junior-04` · Difficulty: medium

In Stockroom, a SKU looks like `ABC-123`. This test passes. Why?

```python
import pytest

from stockroom.rules import Product, remove


def test_zero_units_are_refused():
    with pytest.raises(ValueError):
        cable = Product("CAB-1", "USB cable", quantity=10, reorder_point=4)
        remove(cable, 0)
```

- a) Creating the product raises `ValueError`, and `remove` never runs
- b) `remove` refuses 0 units with `ValueError`, as the name says
- c) Both lines raise `ValueError`, and `pytest.raises` accepts the two
- d) `pytest.raises` without `match` passes with or without an error

## Question 5

`quiz-junior-05` · Difficulty: easy

These four tests are in `test_stock.py`, the only test file. How many of them does `python -m pytest -k "restock and not above"` run?

```python
def test_restock_at_the_reorder_point():
    pass


def test_no_restock_above_the_reorder_point():
    pass


def test_list_shows_the_products_to_restock():
    pass


def test_receive_adds_the_units():
    pass
```

Write the exact text, with the same capital letters and spaces.

## Question 6

`quiz-junior-06` · Difficulty: medium

Somebody corrected the defect of the `reason`, but left the marker. Stockroom sets `xfail_strict = true`. This is the only test of the run. What is the exit code?

```python
import pytest

from stockroom.rules import Product, remove


@pytest.mark.xfail(reason="remove takes one unit too many")
def test_remove_takes_the_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
```

- a) 0, because the only test of the run passes
- b) 0, because the marker only changes the letter in the report
- c) 1, because a pass that nobody expected counts as a failure
- d) 5, because a marked test is not run and none is left

## Question 7

`quiz-junior-07` · Difficulty: easy

A folder has only this test. Someone types `python -m pytest -k recieve`, with a spelling mistake. No test fails, so the exit code is 0.

```python
from stockroom.rules import Product, remove


def test_remove_takes_the_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
```

True or false?

## Question 8

`quiz-junior-08` · Difficulty: hard

`boxes_to_order` returns the whole boxes that bring a product to at least `target` units. `missing` is the target minus the quantity, and the keyboard has 4 units. Which target shows the defect in the comment?

```python
from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product

KEYBOARD = Product("KEY-001", "Keyboard", quantity=4, reorder_point=4)

# In boxes_to_order, the correct last line:
#     return (missing + box - 1) // box
# The same line with a defect:
#     return missing // box + 1
boxes_to_order(KEYBOARD, target=..., box=5)
```

- a) 20
- b) 22
- c) 24
- d) 27

## Question 9

`quiz-junior-09` · Difficulty: easy

With enough stock, a paid order gives `ship` and an unpaid one gives `hold`. Without enough stock, the answer is `backorder` when waiting is allowed and `reject` when it is not. What does this code print?

```python
from stockroom.orders import decide_order
from stockroom.rules import Product

mouse = Product("MOU-001", "Mouse", quantity=5, reorder_point=2)
print(decide_order(mouse, 6, paid=True, backorder_allowed=False))
```

Write the exact text, with the same capital letters and spaces.

## Question 10

`quiz-junior-10` · Difficulty: hard

The order of the fields is SKU, name, quantity and reorder point. Which line, in the place of `...`, makes this test pass today and fail if someone deletes the check of blank names?

```python
import pytest

from stockroom.rules import Product


def test_a_blank_name_is_refused():
    with pytest.raises(ValueError):
        ...  # One line that creates a product.
```

- a) `Product("cab-001", "   ", 10, 4)`
- b) `Product("CAB-001", None, 10, 4)`
- c) `Product("CAB-001", "   ", -1, 4)`
- d) `Product("CAB-001", "   ", 10, 4)`

## Question 11

`quiz-junior-11` · Difficulty: medium

What happens when pytest runs this file from top to bottom?

```python
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture(scope="module")
def stock():
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_receive_adds_units(stock):
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7
```

- a) Both tests pass, because each one asks for the fixture by its name
- b) The first test passes, and the second fails because it finds 12 units
- c) Both tests pass, because pytest gives a copy of the value to each one
- d) The second test has an error, because the shared value was changed

## Question 12

`quiz-junior-12` · Difficulty: medium

The first test fails. The second test, which runs after it, passes.

```python
import pytest

events = []


@pytest.fixture
def box():
    events.append("open")
    yield "box"
    events.append("close")


def test_the_box_is_a_shelf(box):
    assert box == "shelf"


def test_the_box_was_closed():
    assert events == ["open", "close"]
```

True or false?

## Navigation

[Guide](../../README.md) · [Answers](answers/README.md)
