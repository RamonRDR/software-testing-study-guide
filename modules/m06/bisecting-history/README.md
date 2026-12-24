# Finding the Commit with git bisect

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use a test as the check of git bisect to find the commit that broke a rule

## Prerequisites

[Regression Tests](../regression-tests/README.md), with the environment active and the terminal in the `stockroom` folder. You also need Git, which you used to download the guide.

## Concepts

Sometimes a rule worked last month and does not work today, and there are many commits between the two moments. `git bisect` finds the commit that broke it. You give one bad commit, where the rule is broken, and one good commit, older, where it still worked. Git takes you to a commit in the middle and asks which of the two it is. Each answer removes half of the commits that remain, so a thousand commits need about ten answers.

A test can answer in your place. With `git bisect run`, Git runs a command at each commit and reads its exit code: 0 means good, and 1 means bad. pytest ends with 0 when all the tests pass and with 1 when some test fails.

At each step, Git changes the files of the folder to those of another commit. So the test must be in a file that is not in any commit. Git leaves that file alone.

## Examples

You will practise in a separate repository, not in the guide's. A small script creates it, with 12 commits, next to the folder of the guide:

```bash
python practice/m06/bisecting-history/example/make_history.py ../../shop-history
cd ../../shop-history
git log --oneline
```

```text
24aa3fe Correct the opening hours
dc18958 Add the opening hours
8e21fb5 Shorten the cost rule
c458e10 Name the cost
2d2deae Mention the weekend
43c31e8 Simplify the weekend rule
54166a8 Describe the module
b647b52 Explain the delivery cost
d3064c8 Add the delivery cost
f158ab5 Explain the delivery day
f753ef0 Add a README
337e827 Add the delivery day
```

The newest commit is at the top. The folder also has `test_thursday.py`, which is not in any commit:

```python
from datetime import date

from delivery import delivery_day


def test_order_on_thursday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 14)) == date(2027, 1, 18)
```

At `HEAD`, the current commit, this test fails. `HEAD~11` is the commit 11 steps before it, the first one, where the rule was right. Start with the bad commit and then the good one:

```bash
git bisect start HEAD HEAD~11
git bisect run python -m pytest -q test_thursday.py
git show refs/bisect/bad
git bisect reset
```

## Expected results

Git and pytest write more than this. These are the lines that matter:

```text
Bisecting: 5 revisions left to test after this (roughly 3 steps)
[54166a8df84ece5b01fc51f6bd7dd27043f03381] Describe the module
1 passed in 0.01s
Bisecting: 2 revisions left to test after this (roughly 2 steps)
[c458e10f5eaa7f7e7057d6950dabd71379ba46fa] Name the cost
1 failed in 0.02s
Bisecting: 0 revisions left to test after this (roughly 1 step)
[2d2deaec4203f32eafcb6355867eb89b5e2ca2a6] Mention the weekend
1 failed in 0.02s
Bisecting: 0 revisions left to test after this (roughly 0 steps)
[43c31e895955ccf804bb077747577e1669474441] Simplify the weekend rule
1 failed in 0.01s
43c31e895955ccf804bb077747577e1669474441 is the first bad commit
    Simplify the weekend rule
```

Four runs of the test were enough. The commit found is not one of the last ones, and its message only speaks of a simplification. `git show refs/bisect/bad` displays the change, because `refs/bisect/bad` is the name that Git gives to the commit that it found:

```diff
-    while day.weekday() >= 5:
+    if day.weekday() > 5:
```

Now you have the cause, and not only the symptom: with `>`, Saturday, which is number 5, is no longer part of the weekend. The last command, `git bisect reset`, takes the folder back to the newest commit.

## Common errors

Exchanging the two commits: the bad one comes first. Using as good a commit in which the test cannot run, for example because the function did not exist yet: pytest ends with 2, and Git understands any code from 1 to 127 as bad, except 125, which means "skip this commit". Using a test that sometimes fails: one wrong answer leads to the wrong commit. Forgetting `git bisect reset` and working on an old commit.

## Safety

Bisect changes the files of the folder many times. Before you use it in your own project, save your changes in a commit. The script of this lesson refuses a folder that already exists and one inside another repository. When you finish the activity, you can delete `shop-history`.

## Guided activity

In the same repository there is another defect. The rule is "orders of 10 units or more have free delivery", but today an order of 10 units pays.

1. In the folder `shop-history`, write `test_cost.py` with one test for this rule. The function is `delivery_cost(units)`, in `delivery.py`. See the test fail.
2. With `git log --oneline`, choose a good commit in which this function already existed.
3. Run bisect with your test. Which commit broke the rule, and what changed in it?
4. Go back to the newest commit with `git bisect reset`.

Compare with the [answer](../answers/README.md#finding-the-commit-with-git-bisect).

## Summary

Give Git a bad commit, a good one and a test that answers without doubt. In a few steps, it shows the change that broke the rule.

## Navigation

[Guide](../../../README.md) · [Previous: Regression Tests](../regression-tests/README.md)
