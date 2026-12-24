# Junior Quiz: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Question 1

**Answer:** b) The function gives the expected result in the six cases that were run

A test proves something only about the case that it runs. Other values may still show a defect, so six green tests do not prove that `remove` is free of defects. Nor do they say how much of the code ran, because the summary shows only which tests passed.

**Lesson:** [Why Test Software](../../../modules/m00/why-test/README.md)

## Question 2

**Answer:** d) It would still pass if `remove` returned the product unchanged

`remove` returns a `Product`, and any `Product` counts as true in an `assert`. The test never looks at the quantity, so it also accepts 6 units, 0 units or no change at all. The expected value is missing: `assert remove(cable, 3).quantity == 7`.

**Lesson:** [Watching a Test Fail](../../../modules/m00/watching-a-test-fail/README.md), [assert and Its Failure Report](../../../modules/m01/assert-and-introspection/README.md)

## Question 3

**Answer:** `10`

`remove` and `receive` are pure functions of the rules: they return a new product and never change the one they receive. Nobody kept the two results, so `cable` still has 10 units. The answer 12 would be right for a `Stock`, which changes in place.

**Lesson:** [The Stockroom Project](../../../modules/m00/the-stockroom-project/README.md)

## Question 4

**Answer:** a) Creating the product raises `ValueError`, and `remove` never runs

The SKU `CAB-1` has only one digit, so creating the product raises `ValueError` and the block ends there. The rule of zero units is never checked, although the name of the test says that it is. Create the product before the `with`, keep only `remove` inside it, and add `match`.

**Lesson:** [Testing Exceptions](../../../modules/m01/testing-exceptions/README.md)

## Question 5

**Answer:** `2`

Three names contain `restock`, in any position: the first, the second and the third. The part `not above` removes the second. It is easy to forget the third, because there the word is at the end.

**Lesson:** [Selecting Which Tests to Run](../../../modules/m01/selecting-tests/README.md)

## Question 6

**Answer:** c) 1, because a pass that nobody expected counts as a failure

With `xfail_strict = true`, a test that was expected to fail and passes counts as a failure, and a failure gives exit code 1. This is useful: it reminds the team to remove the marker. Without the strict setting, the run would show `X` and end with 0.

**Lesson:** [Markers, skip and xfail](../../../modules/m01/markers-skip-xfail/README.md), [Reading Reports and Exit Codes](../../../modules/m01/reading-reports/README.md)

## Question 7

**Answer:** False

No name contains `recieve`, so no test runs, and pytest ends with 5. The code 0 means that the tests that ran passed. The difference matters in an automatic system: with 0, a selection with a spelling mistake would look like a success.

**Lesson:** [Reading Reports and Exit Codes](../../../modules/m01/reading-reports/README.md), [Selecting Which Tests to Run](../../../modules/m01/selecting-tests/README.md)

## Question 8

**Answer:** c) 24

With target 24, exactly 20 units are missing. Four boxes are enough, and the defect asks for five. With the other targets the last box is not full, and both lines give the same number. The boundary is the point where the units fill the boxes exactly. A value beside it, such as 22, is not enough.

**Lesson:** [Boundary Values](../../../modules/m02/boundary-values/README.md)

## Question 9

**Answer:** `reject`

The order asks for 6 units and there are 5. In the rows without enough stock, payment does not matter: only `backorder_allowed` decides, and here it is `False`. Reading `paid=True` first leads to `ship`, which needs enough stock.

**Lesson:** [Decision Tables](../../../modules/m02/decision-tables/README.md)

## Question 10

**Answer:** d) `Product("CAB-001", "   ", 10, 4)`

Only the name may be invalid. In the lines with a lower-case SKU or with the quantity -1, another rule also raises `ValueError`, so the test stays green without the check of the name. `None` is not text, so it raises `TypeError`, and the test fails already today.

**Lesson:** [Invalid Input and Negative Cases](../../../modules/m02/negative-cases/README.md)

## Question 11

**Answer:** b) The first test passes, and the second fails because it finds 12 units

With `scope="module"`, the two tests share one `Stock`, and a `Stock` changes in place. The first test leaves 15 units, so the second finds 12 where it expects 7. pytest does not notice that a shared value changed. With the default scope, each test gets a new stock, and both pass.

**Lesson:** [Fixture Scope](../../../modules/m03/fixture-scope/README.md), [Isolation and Test Order](../../../modules/m03/isolation-and-order/README.md)

## Question 12

**Answer:** True

pytest runs the lines after `yield` when the test ends, whether it passed or failed. So the box is closed before the second test begins. The failure would have skipped the cleanup only if it were written as the last line of the first test. The shared list is here only to show the order. In a real suite it would make the tests depend on each other.

**Lesson:** [Setup and Cleanup with yield](../../../modules/m03/setup-and-cleanup/README.md)

## Navigation

[Guide](../../../README.md) · [Back to the questions](../README.md)
