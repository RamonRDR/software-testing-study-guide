# Junior Mock Interview: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Other answers can be as good. Use the rubric to judge what yours has.

## Stage 1: Opening (3 minutes)

While I was studying, I worked with a small inventory. One rule says that nobody can take more units than there are. My first test took 25 units from 10 and expected a refusal. It passed, but it would also pass if the code refused to take exactly 10. So I added two cases: 10 units, which must work, and 11, which must be refused. To see that they were useful, I changed `>` to `>=` in the code, and the case of 10 failed. Since then, I look for the boundary first, and I see each new test fail once.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Tells one concrete case, with a rule and values
- Says which mistake the test finds
- Shows something learned, and tells it in less than three minutes

## Stage 2: Concepts (6 minutes)

One: `F` means that the test itself failed, for example in an `assert`. `E` means that something outside it broke, such as a fixture that could not open a file, so I read the fixture and not the test.

Two: `skip` does not run the test, and I use it when the test cannot run here, for example on another operating system. `xfail` runs it and expects a failure, for a known defect that nobody has corrected yet. Both need a reason, and neither is a way to hide a red test.

Three: the function may have changed the data before it refused. The user sees an error and believes that nothing happened, but some units are gone. So I compare the state before and after the refusal.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Separates a failure of the test from an error in its preparation
- Gives a proper use for `skip` and one for `xfail`
- Mentions that the data must stay unchanged after the refusal

## Stage 3: Reading a test (7 minutes)

The name does not say which rule broke. There are three situations in one test, so the first failure hides the others. `"MOU-001" in result` would also pass if the list had the cable, which is not low. And the last step takes 5 cables, which leaves 5 with a reorder point of 4: it never tests the change from normal to low. I would write three tests with a fixture and compare the complete list:

```python
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=5, reorder_point=5),
    ])


def test_only_the_product_at_its_reorder_point_is_listed(stock):
    assert stock.to_restock() == ["MOU-001"]


def test_a_product_above_its_reorder_point_leaves_the_list(stock):
    stock.receive("MOU-001", 1)
    assert stock.to_restock() == []


def test_a_product_that_falls_to_its_reorder_point_is_listed(stock):
    stock.remove("CAB-001", 6)
    assert stock.to_restock() == ["CAB-001", "MOU-001"]
```

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Notices that one test covers several situations and has an empty name
- Explains why `in` accepts a wrong list
- Sees that the last step does not reach the boundary
- Proposes tests with one action and complete results

## Stage 4: Writing tests on paper (9 minutes)

The rule has four groups, so there are three boundaries: between 0 and 1, between 5 and 6, and between 20 and 21. I test both neighbors of each one. A box of 12 kg would add nothing, because 6 and 20 already stand for the middle group. The refused weights go in a test of their own, because the expected result is an error.

```python
import pytest


@pytest.mark.parametrize(("weight", "expected"), [
    pytest.param(1, "top", id="lightest box"),
    pytest.param(5, "top", id="last on the top shelf"),
    pytest.param(6, "middle", id="first in the middle"),
    pytest.param(20, "middle", id="last in the middle"),
    pytest.param(21, "floor", id="first on the floor"),
])
def test_the_weight_decides_the_shelf(weight, expected):
    assert shelf(weight) == expected


@pytest.mark.parametrize("weight", [0, -1])
def test_a_weight_below_one_is_refused(weight):
    with pytest.raises(ValueError):
        shelf(weight)
```

I would also ask what should happen with 5.5 kg or with text, because the rule speaks only of whole kilograms.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Tests both sides of the boundaries at 5 and at 20
- Includes the smallest valid weight and the refused ones
- Writes tests that pytest could run, with clear names or IDs
- Explains the choices and asks about what the rule does not say

## Stage 5: Your questions (5 minutes)

I would ask three things. When did a test last stop a defect before it reached a user? The answer shows whether the suite is useful, better than the number of tests does. What happens here when a test is red and the change is urgent? And who reviews the tests of a person who has just arrived? I want to learn, so I would like to know how I will get comments on my first weeks of work.

**Rubric.** Give each line 0 (missing), 1 (in part) or 2 (clear, with a reason or an example).

- Asks about the daily work, and not only about the tools
- Asks something whose answer would change a decision
- Shows interest in learning and in receiving comments

**Lesson:** [Reading Reports and Exit Codes](../../../../modules/m01/reading-reports/README.md), [Markers, skip and xfail](../../../../modules/m01/markers-skip-xfail/README.md), [Arrange, Act, Assert](../../../../modules/m01/arrange-act-assert/README.md), [Boundary Values](../../../../modules/m02/boundary-values/README.md), [State After a Failure](../../../../modules/m02/state-after-failure/README.md), [Your First Fixture](../../../../modules/m03/first-fixture/README.md)

## Navigation

[Guide](../../../../README.md) · [Back to the questions](../README.md)
