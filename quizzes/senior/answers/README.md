# Senior Quiz: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Question 1

**Answer:** b) No line is missing, and one of the two branches is missing

The condition is true, so every line runs, and line coverage is satisfied. The `if` has a second way out, in which the code skips the block, and nobody tried it. Without `--cov-branch`, the report would show 100% and hide this.

**Lesson:** [Line and Branch Coverage](../../../modules/m07/line-and-branch-coverage/README.md)

## Question 2

**Answer:** c) `return "backorder" if paid else "reject"`

In both cases with 11 units, `paid` and `backorder_allowed` have the same value, so the code may look at the wrong one and still be right. A case with 11 units, `paid=True` and `backorder_allowed=False` separates them. The change to `<` does not survive, because the suite has the boundary of 10 units.

**Lesson:** [Checking a Suite with Planted Defects](../../../modules/m07/planted-defects/README.md), [What Coverage Does Not Prove](../../../modules/m07/what-coverage-misses/README.md), [Decision Tables](../../../modules/m02/decision-tables/README.md)

## Question 3

**Answer:** `2`

The refusal passes, because there are 10 units, and it changes nothing. Then 5 units leave, and the test finds 5 where it expects 10. At last 5 units arrive, and the test finds 10 where it expects 15. The refusal passes in both orders, but it also shares the stock. A fixture that creates a new `Stock` for each test corrects the file.

**Lesson:** [Order-Dependent Tests](../../../modules/m07/order-dependence/README.md), [Isolation and Test Order](../../../modules/m03/isolation-and-order/README.md)

## Question 4

**Answer:** d) Compare `sorted(names_to_count(stock))` with the sorted list of names

The names come from a set, and the order of a set of texts may change between runs. The rule does not promise an order, so the test must not demand one. A fixed `PYTHONHASHSEED` makes the result repeat, but the test still demands an order that nobody promised, and fails on any computer without that setting.

**Lesson:** [Flaky Tests](../../../modules/m07/flaky-tests/README.md), [Comparing Numbers and Collections](../../../modules/m01/comparing-values/README.md)

## Question 5

**Answer:** a) Test the amounts on the rule, keep one test with a process, and compare planted defects

The rule needs no process, so its cases can run in memory in a moment. What only exists in the process, the start of the program, needs one test. Planted defects before and after give evidence that no protection was lost. With `slow`, the tests cost the same, and a defect in the rule is found later.

**Lesson:** [Slow Suites](../../../modules/m07/slow-suites/README.md), [Choosing the Test Level](../../../modules/m05/choosing-the-level/README.md)

## Question 6

**Answer:** True

The condition was turned around and the two answers changed places, so the result is the same, also at the boundary: `amount > product.quantity` is false exactly when `amount <= product.quantity` is true. With `>=` the boundary would move, and it would no longer be a refactoring. The tests must stay unchanged and green.

**Lesson:** [Refactoring with Tests](../../../modules/m08/refactoring-with-tests/README.md)

## Question 7

**Answer:** `001 USB CAB. x0`

The name has 9 letters and spaces and the limit is 8, so 7 remain, with a period. With `f=1` the function writes the units and never looks at the mark `OUT`, even with 0 units. This may surprise you, but the test records it as it is. To correct it is a separate decision.

**Lesson:** [Testing Legacy Code](../../../modules/m08/legacy-code/README.md)

## Question 8

**Answer:** c) Find out why: does the rule already exist, or can the test not fail?

A test that never failed has not shown that it can detect anything. Either the rule already exists, and the test may stay, or the test does not check what you think. Breaking the code on purpose tells which. To go on to the next case would leave this doubt in the suite.

**Lesson:** [The TDD Cycle](../../../modules/m08/tdd-cycle/README.md)

## Question 9

**Answer:** b) The weekly import of files from three suppliers may drop a good row without a message

A product that disappears in silence has high impact, because the stock is wrong and nobody notices. It is also likely: the files come every week from several people. The locked database is frequent too, but the program stops and says so, nothing is lost, and the person tries again.

**Lesson:** [A Risk-Based Test Strategy](../../../modules/m08/risk-based-strategy/README.md)

## Question 10

**Answer:** a) `before` is the same object as `stock`. Keep `stock.products()` instead

`before = stock` gives a second name to the same object. If the removal changed the stock, both names would show the change, and the last line would still pass. The first question of a review is whether the test can fail. A `match` would check the message better, but it would not repair the promise in the name.

**Lesson:** [Reviewing Tests](../../../modules/m08/reviewing-tests/README.md), [State After a Failure](../../../modules/m02/state-after-failure/README.md)

## Question 11

**Answer:** `'CAB-001\r'`

With `newline="\r\n"`, each line ends with two characters. `read_bytes` returns them as they are, and the split at `\n` leaves the `\r` at the end of the SKU, so a comparison with `CAB-001` fails. `read_text` would hide the difference, because it turns both endings into `\n`.

**Lesson:** [The Suite in CI](../../../modules/m08/suite-in-ci/README.md)

## Question 12

**Answer:** False

It is good evidence, but only for those eight defects. The deleted test may have protected a rule that none of them breaks. So read also the rule that the test checked, say which other test checks it, and write this reason in the commit message.

**Lesson:** [Maintaining and Removing Tests](../../../modules/m08/test-maintenance/README.md), [Checking a Suite with Planted Defects](../../../modules/m07/planted-defects/README.md)

## Navigation

[Guide](../../../README.md) · [Back to the questions](../README.md)
