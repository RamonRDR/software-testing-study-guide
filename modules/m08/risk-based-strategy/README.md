# A Risk-Based Test Strategy

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Decide what to test first by the impact and the likelihood of failure

## Prerequisites

[Testing Legacy Code](../legacy-code/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

There is never time to test everything, so somebody always chooses. A strategy makes that choice visible: what to test first, at which level, and what to leave out for now.

Choose by risk. For each thing that may go wrong, ask two questions:

- **Impact.** If it happens, what is lost, and does anybody notice? A wrong result that nobody sees is worse than a program that stops.
- **Likelihood.** Does something make it probable? Look for facts: the code changes often, it depends on something outside, it has many conditions, or it already failed.

High, medium and low are enough. A number such as 7.5 would look exact, but it would still be an opinion.

Begin with what is high in both. When the two disagree, look first at the impact: a rare loss of data deserves a test before a frequent and harmless mistake. What stays out also needs a reason, written next to it.

## Examples

A small fictional shop will begin to use Stockroom next week, and there are two days to test it. This is what the team knows, as a table of risks:

| What may go wrong | Impact | Likelihood | Decision |
|---|---|---|---|
| A refused order for several products takes the units of some of them | High: the stock is wrong and nobody notices | Medium: the operation changes several products, and it can fail in the middle | First, unit test |
| An alert that failed counts as sent | High: the buyer never knows | High: the mail server stopped twice last month | First, unit test with a fake mail function |
| A long name on a label is cut one letter early | Low: people still understand it | Medium: the names come from several people | Later |
| The help text of a command has a typing error | Low | Low | No test. Somebody reads it once before the first day |

Before writing a test for the first line, ask whether the suite already protects it. A planted defect answers:

## Expected results

```text
$ python practice/check.py tests/test_stock.py --show remove-all-changes-before-failing
.......FFF.                                                              [100%]
=================================== FAILURES ===================================
______ test_failed_remove_all_changes_nothing[amounts0-InsufficientStock] ______
suite/test_stock.py:60: in test_failed_remove_all_changes_nothing
    assert quantities(stock) == {"CAB-001": 10, "MOU-001": 3}
E   AssertionError: assert {'CAB-001': 9, 'MOU-001': 3} == {'CAB-001': 10, 'MOU-001': 3}
E     
E     Omitting 1 identical items, use -vv to show
E     Differing items:
E     {'CAB-001': 9} != {'CAB-001': 10}
E     Use -v to get more diff
_______ test_failed_remove_all_changes_nothing[amounts1-UnknownProduct] ________
suite/test_stock.py:60: in test_failed_remove_all_changes_nothing
    assert quantities(stock) == {"CAB-001": 10, "MOU-001": 3}
E   AssertionError: assert {'CAB-001': 9, 'MOU-001': 3} == {'CAB-001': 10, 'MOU-001': 3}
E     
E     Omitting 1 identical items, use -vv to show
E     Differing items:
E     {'CAB-001': 9} != {'CAB-001': 10}
E     Use -v to get more diff
_________ test_failed_remove_all_changes_nothing[amounts2-ValueError] __________
suite/test_stock.py:60: in test_failed_remove_all_changes_nothing
    assert quantities(stock) == {"CAB-001": 10, "MOU-001": 3}
E   AssertionError: assert {'CAB-001': 9, 'MOU-001': 3} == {'CAB-001': 10, 'MOU-001': 3}
E     
E     Omitting 1 identical items, use -vv to show
E     Differing items:
E     {'CAB-001': 9} != {'CAB-001': 10}
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED suite/test_stock.py::test_failed_remove_all_changes_nothing[amounts0-InsufficientStock]
FAILED suite/test_stock.py::test_failed_remove_all_changes_nothing[amounts1-UnknownProduct]
FAILED suite/test_stock.py::test_failed_remove_all_changes_nothing[amounts2-ValueError]
3 failed, 8 passed in 0.03s
```

`Stock` is protected: three cases notice the defect. The two days are better used on another line. But the answer is only about `Stock`. `SqliteStock` does the same operation with other code, so it needs the same question.

The table is not a proof. It is a decision that others can read and correct. If somebody knows that a wrong label sent a wrong product last month, the third line goes up.

## Common errors

Testing first what is easy to test. Giving "high" to every line: then the table does not choose anything. Deciding the likelihood with a feeling when the history of the project has the facts. Making the table once and never opening it again: a new supplier or a new defect changes it.

## Safety

A list of risks shows where a system is weak. Keep it where the team can read it, and do not publish it for a real system. In a public example, use fictional data.

## Guided activity

The shop also gave you these facts:

1. **CSV import.** The supplier changed the file three times this year. A row read in the wrong way changes the quantity of a product, and nobody checks it later.
2. **Labels.** The code has not changed in years. When a label is wrong, the person at the shelf sees it.
3. **API removals.** Another program calls it. If it accepted more units than the stock has, orders that cannot be sent would be confirmed. The code is short and rarely changes.
4. **Daily alert.** When it fails, only the log says so. The mail server stopped twice last month.
5. **Order of the list.** The products come in SKU order. If the order changed, people would take longer to find one.

Make a table with impact, likelihood and decision for the five. You have time for tests of two of them. Say which two, at which level, and why each of the others can wait.

Then ask whether the project already protects one part of the alert:

```bash
python practice/check.py tests/test_alerts.py --show alert-recorded-before-sending
```

Does the result change your plan? Compare with the [answer](../answers/README.md#a-risk-based-test-strategy).

## Summary

Ask what is lost and what makes it likely. Test first where both are high, check what is already protected, and write down why the rest can wait.

## Navigation

[Guide](../../../README.md) · [Previous: Testing Legacy Code](../legacy-code/README.md) · [Next: Reviewing Tests](../reviewing-tests/README.md)
