# Senior Quiz

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Level:** Senior

**How to use.** Answer the 12 questions before you open the answers. The comparison is exact: the letter, true or false, or the same text. A result does not certify a level. It shows which lessons to read again.

## Question 1

`quiz-senior-01` · Difficulty: easy

This is the only test of `sign`. What does a report with line and branch coverage say about the function?

```python
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def sign(product, on_sale):
    text = product.name
    if on_sale:
        text = "SALE " + text
    return text


def test_a_product_on_sale_has_a_sign():
    assert sign(CABLE, on_sale=True) == "SALE USB cable"
```

- a) No line is missing, and no branch is missing
- b) No line is missing, and one of the two branches is missing
- c) One line is missing, and one of the two branches is missing
- d) One line is missing, and no branch is missing

## Question 2

`quiz-senior-02` · Difficulty: hard

This suite has full line and branch coverage of `decide_order`. Which planted defect survives it?

```python
CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize(("amount", "paid", "backorder_allowed", "expected"), [
    (10, True, False, "ship"),
    (10, False, False, "hold"),
    (11, True, True, "backorder"),
    (11, False, False, "reject"),
])
def test_decide_order(amount, paid, backorder_allowed, expected):
    assert decide_order(CABLE, amount, paid=paid,
                        backorder_allowed=backorder_allowed) == expected


# The code under test, at the end of decide_order:
#     if amount <= product.quantity:
#         return "ship" if paid else "hold"
#     return "backorder" if backorder_allowed else "reject"
```

- a) `if amount < product.quantity:`
- b) `return "ship" if backorder_allowed else "hold"`
- c) `return "backorder" if paid else "reject"`
- d) `return "reject" if backorder_allowed else "backorder"`

## Question 3

`quiz-senior-03` · Difficulty: medium

All three tests pass in the order of the file. Someone runs the same file from the last test to the first. How many tests fail?

```python
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

STOCK = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])


def test_received_units_are_added():
    STOCK.receive("CAB-001", 5)
    assert STOCK.get("CAB-001").quantity == 15


def test_removed_units_leave():
    STOCK.remove("CAB-001", 5)
    assert STOCK.get("CAB-001").quantity == 10


def test_eleven_units_are_refused():
    with pytest.raises(InsufficientStock):
        STOCK.remove("CAB-001", 11)
```

Write the exact text, with the same capital letters and spaces.

## Question 4

`quiz-senior-04` · Difficulty: medium

This test passes in some runs and fails in others, even when it runs alone. What is the best correction?

```python
def names_to_count(stock):
    """Return each product name once. The order is not promised."""
    return list({product.name for product in stock.products()})


def test_each_name_appears_once():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
    assert names_to_count(stock) == ["Mouse", "USB cable"]
```

- a) Set `PYTHONHASHSEED` to a fixed value on the computer that runs the CI
- b) Run the test up to three times and accept it when one run passes
- c) Check only that `len(names_to_count(stock))` is equal to 2
- d) Compare `sorted(names_to_count(stock))` with the sorted list of names

## Question 5

`quiz-senior-05` · Difficulty: medium

Thirty tests check the amounts that `remove` accepts. Each one starts `python -m stockroom` in a new process, and together they take 15 seconds. What is the best plan?

- a) Test the amounts on the rule, keep one test with a process, and compare planted defects
- b) Mark the thirty tests with `slow` and run them only before a new version is delivered
- c) Keep the thirty tests and let them share one database, with a fixture of scope `session`
- d) Keep one test with a valid amount and delete the others, because they start the same process

## Question 6

`quiz-senior-06` · Difficulty: easy

This change is a refactoring: for every valid order, the answer is the same as before.

```python
# Before, at the end of decide_order:
    if amount <= product.quantity:
        return "ship" if paid else "hold"
    return "backorder" if backorder_allowed else "reject"

# After:
    if amount > product.quantity:
        return "backorder" if backorder_allowed else "reject"
    return "ship" if paid else "hold"
```

True or false?

## Question 7

`quiz-senior-07` · Difficulty: hard

This function has no written rule, and you will record what it does today in a characterization test. What does the last line print?

```python
def label(p, w=20, f=0):
    s = p.name.strip().upper()
    if len(s) > w:
        s = s[:w - 1] + "."
    if f == 1:
        s = s + " x" + str(p.quantity)
    else:
        if p.quantity == 0:
            s = "OUT " + s
        elif p.quantity <= p.reorder_point:
            s = "* " + s
    return p.sku[4:] + " " + s


cable = Product("CAB-001", "USB cable", quantity=0, reorder_point=4)
print(label(cable, w=8, f=1))
```

Write the exact text, with the same capital letters and spaces.

## Question 8

`quiz-senior-08` · Difficulty: easy

You work with TDD. You write a test for a new rule, run it before you change the code, and it passes. What do you do now?

- a) Go on to the next case, because the aim of the cycle is a green suite
- b) Write the code of the rule anyway, so that it is explicit in the function
- c) Find out why: does the rule already exist, or can the test not fail?
- d) Delete the test, because a rule that already works needs no protection

## Question 9

`quiz-senior-09` · Difficulty: medium

A shop uses Stockroom, and you have one day to add tests. According to the risk, which of these problems do you test first?

- a) The database is locked twice a week, and the command stops with an error message
- b) The weekly import of files from three suppliers may drop a good row without a message
- c) The columns of `list` lose their alignment with quantities of more than five digits
- d) The label of a product with a long name is cut in the middle of a word

## Question 10

`quiz-senior-10` · Difficulty: hard

You review this test, which passes. Which comment matters most?

```python
def test_a_refused_removal_changes_nothing():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    before = stock

    with pytest.raises(InsufficientStock):
        stock.remove("CAB-001", 11)

    assert stock == before
```

- a) `before` is the same object as `stock`. Keep `stock.products()` instead
- b) `pytest.raises` has no `match`. Add the message, because the type is not enough
- c) The test checks two things. Split it, with one `assert` in each new test
- d) The name is too long. Shorten it to `test_remove`, the method that is called

## Question 11

`quiz-senior-11` · Difficulty: medium

A test fails only in the Windows job. To reproduce it on any system, you write the file with the line endings of Windows. `path` is a file in a temporary folder. What does this code print?

```python
path.write_text("CAB-001\nMOU-001\n", encoding="utf-8", newline="\r\n")
text = path.read_bytes().decode("utf-8")
print(repr(text.split("\n")[0]))
```

Write the exact text, with the same capital letters and spaces.

## Question 12

`quiz-senior-12` · Difficulty: medium

Before you delete a test, the suite catches eight planted defects. After you delete it, the suite catches the same eight. This proves that no protection was lost.

True or false?

## Navigation

[Guide](../../README.md) · [Answers](answers/README.md)
