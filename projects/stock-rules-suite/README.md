# Stock Rules Suite

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write the test suite for the stock rules and catch every planted defect

## Level

Junior. Allow 1 to 2 hours.

## Prerequisites

[Boundary Values](../../modules/m02/boundary-values/README.md), and the lessons of M01, above all [Arrange, Act, Assert](../../modules/m01/arrange-act-assert/README.md), [Names That Explain Behavior](../../modules/m01/test-names/README.md) and [Testing Exceptions](../../modules/m01/testing-exceptions/README.md). The environment is active and the terminal is in the `stockroom` folder.

## Scenario

Next week, a colleague will change `stockroom/rules.py` to support a new kind of product. Every screen and command of Stockroom uses the functions `receive`, `remove` and `needs_restock` of that file. If one of them starts to give a wrong answer, the buyer orders too late or a customer is promised units that do not exist.

The team wants a safety net before the change: a test suite that fails when one of these rules breaks, and whose report says which one. Somebody started it with three tests and then left for another task. You will finish it.

The team agreed on these rules:

- `receive` adds units to a product. The amount is at least 1.
- `remove` takes units from a product. The amount is at least 1 and never more than the stock.
- `needs_restock` says yes when the product is at or below its reorder point.
- An amount below 1 raises `ValueError`. An amount above the stock raises `InsufficientStock`.
- Both `receive` and `remove` return a product in which only the quantity is different.

## Requirements

1. Before the code, write a list of cases. Each line has the rule, the input and the expected result.
2. Each rule has at least one ordinary case, far from its boundaries.
3. Each boundary has its two neighbors: the last value on one side and the first on the other.
4. Each refusal checks the type of the error and the message.
5. Each test calls one rule and has a name that says the rule and the expected result.
6. The expected values are written in full, without repeating the calculation of the code.
7. The suite passes on the original code and catches the ten planted defects.
8. You change only the files in `practice/m09/stock-rules-suite/start`.

## Getting started

This is the file that you received:

```python
# practice/m09/stock-rules-suite/start/test_stock_rules.py
from stockroom.rules import Product, needs_restock, receive, remove


def test_receive():
    product = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(product, 5).quantity > 10


def test_remove():
    product = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(product, 5).quantity == 5


def test_restock():
    assert needs_restock(Product("MOU-001", "Mouse", quantity=0, reorder_point=5))
```

1. Run it and see the three tests pass:

```bash
python practice/check.py m09/stock-rules-suite --run
```

2. Read the three tests and ask what wrong answer each one would accept. For example, which results other than 15 pass in the first?
3. Read the functions in `stockroom/rules.py`, but take the expected results from the rules above. The code tells you where the comparisons are. It cannot tell you whether they are right.
4. Write the list of cases on paper or in a text file. For `remove`, start with the two boundaries and only then choose an ordinary case.
5. Write one group of tests, for one function. Run it, and go on to the next function.

You may split the tests into several files. Their names start with `test_`.

## Check your work

```bash
python practice/check.py m09/stock-rules-suite
```

The checker runs your suite on the correct code and then on ten copies, each with one planted defect. When a line says `MISSED`, read its description, find the rule it breaks and look for that case in your list. If the case is not there, the list was incomplete. If it is there, the test does not check what you thought.

The checker cannot see whether:

- the names help a person who reads only the report of a failure;
- a test checks two rules and hides the second when the first fails;
- the other fields of the product stay the same. None of the ten defects touches them, but the last rule does speak of them.

To judge this, open the rubric. Then compare with the [solution](solution/README.md).

## Rubric

| Criterion | Needs work | Good | Excellent |
|---|---|---|---|
| Choice of cases | Values chosen without a reason, or several far from any boundary | Two neighbors for each boundary and one ordinary case for each function | The list of cases explains why each value is there, and no case repeats another |
| Names | The name says only the function, such as `test_remove` | The name says the rule and the result | The names, read in order, work as a description of the rules |
| Shape of the tests | Preparation, action and check are mixed, or one test covers several rules | One action in each test, with the check at the end | The input that matters is visible in the test, without looking elsewhere |
| Refusals | Any exception is accepted | Type and message are checked | It is clear in the file which refusal belongs to which boundary |
| Complete results | Only part of the result is checked, as in `> 10` | The exact quantity is checked | One test for each operation compares the whole product |

## Extensions

1. After the lesson [Parametrized Tests](../../modules/m02/parametrization/README.md), write the cases of the reorder point as one parametrized test. Which other tests are worth joining, and which are better apart?
2. Plant a defect that the checker does not have. Copy the project, change the last line of `receive` in the copy so that it also sets the reorder point to 0, and run your suite there. Does it notice?
3. After the lesson [Invariants and Property Thinking](../../modules/m02/invariants-and-properties/README.md), write the property "removing what was just received gives back the same product" and check it over many cases. Which of the ten defects can this property never find?

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
