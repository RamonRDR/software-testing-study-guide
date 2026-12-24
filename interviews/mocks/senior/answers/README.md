# Senior Mock Interview: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Other answers can be as good. Use the rubric to judge what yours has.

## Stage 1: Opening (5 minutes)

In a former team, I asked for a test in every correction, and I also asked that each class have its own test file with mocks for everything around it. The first rule was good. The second one cost us a year. The suite was fast and always green, but the parts did not fit together: two defects of the import reached clients, because a mock returned a list where the real code returned an object. Each reorganization broke dozens of tests. Today I would ask for tests of behavior, with real objects where they are fast, and a few tests of the connection with the database. I would also look at the escaped defects each quarter, so that a bad rule of mine would be seen in three months and not in twelve.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Admits a decision of their own, and not of others
- Shows the consequence with facts
- Says what would be different today, and how the mistake would be seen earlier

## Stage 2: Concepts (10 minutes)

One: no. I ask which rule the defect breaks. If the rule exists, I write the test. If nobody promised that behavior, or the result is the same for every input, there is nothing to protect. For example, `<` in place of `<=` in a loop that looks for the largest value changes only which of two equal values is kept.

Two: the test needs something that another one prepared, such as a row in a shared database or a variable. I run it after half of the tests that come before it, and divide until I find the one that helps. Then the test must prepare its own data.

Three: the origin of the expected result. In a regression test it comes from the rule, so a failure means that the defect is back. In a characterization test it comes from the code of today, right or wrong, so a failure means only that something changed. Somebody must then decide whether the change is good.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Gives a case in which a survivor needs no test
- Reads the failure alone as a missing preparation, and says how to search
- Separates the two kinds of test by the origin of the expected result
- Says what a failure of each one means

## Stage 3: Review of a pull request (15 minutes)

The most serious one is in the code: `receive` runs before `remove`. When the source refuses, the target already has 11 more units, and the promise "all of them or none" is broken. The second test does not see it, because it looks only at the source. My comment: "With 11 units, the target ends with 13. The test checks only the source. Could you check both stocks?" The names could also say the rule. These tests show both failures that can stop a transfer:

```python
def test_a_refused_transfer_changes_neither_stock():
    source, target = cables(10), cables(2)
    with pytest.raises(InsufficientStock):
        transfer(source, target, "CAB-001", 11)
    assert source.get("CAB-001").quantity == 10
    assert target.get("CAB-001").quantity == 2


def test_an_unknown_product_in_the_target_changes_nothing():
    source, target = cables(10), Stock()
    with pytest.raises(UnknownProduct):
        transfer(source, target, "CAB-001", 3)
    assert source.get("CAB-001").quantity == 10
```

The first fails today, with 13 where it expects 2. The second passes today, but it would fail if somebody only changed the order of the two lines: the units would leave the source and arrive nowhere. So I would suggest:

```python
def transfer(source, target, sku, amount):
    """Move units of one product to another stock, all of them or none."""
    target.get(sku)  # Refuse an unknown product before anything changes.
    source.remove(sku, amount)
    target.receive(sku, amount)
```

I would also say what is good: the case of the refusal was remembered, and its data is easy to read. And I would offer to look at it together, because this is an early review.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Finds that a refused transfer changes the target
- Explains why full coverage and green tests did not show it
- Writes a test that fails on this code, and thinks of the unknown product
- Leaves comments with a fact, its consequence and a suggestion, in a respectful tone

## Stage 4: Writing tests on paper (15 minutes)

I record what it does today, and each decision in the code gives me a question: what happens with 0 units, with three and four lines, with 10 and 11 units, with and without `urgent`? The least visible case joins two of them: a line with 0 units does not count for the limit of three.

```python
import pytest

ONE, TWO, THREE, FOUR = ("CAB-001", 1), ("CAB-002", 2), ("CAB-003", 3), ("CAB-004", 4)
EMPTY = ("CAB-009", 0)


@pytest.mark.parametrize(("items", "expected"), [
    pytest.param([], "", id="nothing"),
    pytest.param([ONE], "001:1;", id="one line"),
    pytest.param([EMPTY, TWO], "002:2;", id="zero is left out"),
    pytest.param([ONE, TWO, THREE], "001:1;002:2;003:3;", id="three lines"),
    pytest.param([ONE, TWO, THREE, FOUR], "4 lines|001:1;002:2;003:3;004:4;", id="four lines"),
    pytest.param([ONE, TWO, THREE, EMPTY], "001:1;002:2;003:3;", id="zero is not counted"),
])
def test_text_of_the_list(items, expected):
    assert pick_text(items) == expected


@pytest.mark.parametrize(("quantity", "urgent", "expected"), [
    (10, 1, "001:10;"),
    (11, 1, "001:11!;"),
    (11, 0, "001:11;"),
])
def test_mark_of_large_urgent_lines(quantity, urgent, expected):
    assert pick_text([("CAB-001", quantity)], urgent) == expected


def test_products_with_the_same_number_look_the_same():
    assert pick_text([("CAB-001", 1), ("MOU-001", 1)]) == "001:1;001:1;"
```

The last test records something strange: the list does not distinguish a cable from a mouse with the same number. I would not correct it now, because somebody may know how to read it. I would ask: does this cause mistakes? Does another program read this text? Why does the total appear only from four lines? Next week, only the case of four lines should change. If another one fails, I changed too much.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Takes the expected results from the code of today, without correcting them
- Covers both sides of the limits: 0 units, three lines, 10 units
- Combines conditions, such as a line with 0 units and the count
- Notices something strange, and asks before changing it

## Stage 5: A situation at work (10 minutes)

First the shop, and then the suite. We keep the file of Friday, give the shop the list of the 40 products, and look for other shops with the same problem. With the file, I repeat the failure, reduce it to a few rows, and see a test fail before we correct the code.

To the director I would say: "The coverage tells us that the code ran. It does not tell us that a wrong result would be seen. Our tests checked the rows that were imported, and none compared how many rows went in with how many came out." I do not name a person, because the review and the suite let it pass too.

Then I promise little, with dates. This week: the regression test, and a check that good rows plus reported rows are equal to the rows of the file. This month: for the five operations that change the stock, we plant defects that lose data in silence, and see which survive. I would not promise that it never happens again, and I would not ask for 100% coverage. In one month, I come back with the list of survivors.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Takes care of the users and keeps the evidence before it changes the code
- Explains the limit of coverage in words that a director understands
- Looks for the kind of defect, and not only for this one
- Makes few promises, with dates and a way to check them, and blames nobody

## Stage 6: Your questions (5 minutes)

I would ask four things. Who decides that a version can go out when a test is red? What do you expect to be different in the suite one year after I arrive, and how will you see it? How much of the time of the team goes into repairing tests? And which part of the system does nobody want to change? The last answer tells me where the risk is, and whether people can talk about it openly. If the first answer is "it depends on the client", I would ask for the last example.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Asks who decides, and how success will be measured
- Looks for the risks and the costs of the present suite
- Uses the answers to decide, and asks for a concrete example

**Lesson:** [Checking a Suite with Planted Defects](../../../../modules/m07/planted-defects/README.md), [Order-Dependent Tests](../../../../modules/m07/order-dependence/README.md), [What Coverage Does Not Prove](../../../../modules/m07/what-coverage-misses/README.md), [Testing Legacy Code](../../../../modules/m08/legacy-code/README.md), [Reviewing Tests](../../../../modules/m08/reviewing-tests/README.md), [A Risk-Based Test Strategy](../../../../modules/m08/risk-based-strategy/README.md)

## Navigation

[Guide](../../../../README.md) · [Back to the questions](../README.md)
