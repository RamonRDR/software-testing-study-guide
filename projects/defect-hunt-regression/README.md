# Defect Hunt & Regression

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Reproduce, reduce and fix reported defects, each with a regression test

## Level

Mid-level. Reserve two to three hours.

## Prerequisites

[Reproducing a Defect](../../modules/m06/reproducing-a-defect/README.md), [Reducing the Failing Case](../../modules/m06/reducing-the-case/README.md) and [Regression Tests](../../modules/m06/regression-tests/README.md). You also use files from [Files and CSV Import](../../modules/m05/files-and-csv/README.md), a database from [An Isolated SQLite Database](../../modules/m05/sqlite-isolation/README.md) and commands from [Testing a Command Line](../../modules/m05/command-line-tests/README.md). Have the environment active and the terminal in the `stockroom` folder.

## Scenario

A fictional shop uses Stockroom every day, through the command line. Someone changed three modules last week: `importer.py`, `database.py` and `cli.py`. The suite that the shop had then stayed green, but four reports arrived. They were written by people who use the program and do not read its code. Some details in them are irrelevant, and an explanation given by a user may be wrong.

**Report 1, from the person who receives the deliveries.** "I imported this file. I know that line 5 is wrong, because I forgot the number. That is why I wrote the hub again on line 7, and it was refused too. I think the program does not like the word USB, because the cable also took a long time to appear."

```text
sku,name,quantity,reorder_point
CAB-001,USB cable,10,4
KEY-001,Keyboard,1,2
MOU-001,Mouse,5,5
HUB-001,USB hub,,3
PEN-001,USB drive,12,6
HUB-001,USB hub,7,3
SPK-001,Speaker,4,2
```

```text
5 products added
line 5: quantity must be a whole number
line 7: HUB-001 appears more than once
```

**Report 2, from the person at the counter.** "I removed 3 units of the white cable, `CAB-002`. When I counted the shelf at the end of the day, the black one was wrong in the program. It happened on a very busy day, so maybe the program was slow. With the mouse this never happens."

```text
Before:
CAB-001     10  USB cable
CAB-002      8  USB cable
CAB-003      6  Long USB cable
MOU-001      9  Mouse

After:
CAB-001      5  USB cable
CAB-002      5  USB cable
CAB-003      6  Long USB cable
MOU-001      9  Mouse
```

**Report 3, from the person who takes care of the night script.** "The script imports a file and sends me a message when the exit code is not 0. On Monday one line had a letter in the quantity, and I got the message. On Tuesday four products were refused, and I got nothing. I only saw it because I opened the log."

```text
0 products added
CAB-001 is already in the stock
CAB-002 is already in the stock
CAB-003 is already in the stock
MOU-001 is already in the stock
```

**Report 4, from the buyer.** "The mouse has 5 units and its reorder point is 5, but the list says that it needs restock. It should say so only when there are fewer than 5. Please correct it."

```text
MOU-001      5  Mouse  restock
```

## Requirements

1. For each report, find the documented rule that it is about. The rules are in the docstrings of the modules, and also in `rules.py`.
2. Decide whether each report describes a defect. If one does not, do not change the code. Write two or three sentences to answer that person.
3. Reproduce each defect with a test that fails for the reason in the report.
4. Reduce the case. The final test has only the rows, products and steps without which the defect disappears.
5. Fix the cause in `start/code`, with the smallest change that follows the rule.
6. Keep one regression test for each defect, in `start/test_reports.py`, with the name of the rule and not the number of the report.
7. The suite passes on the original Stockroom and on your code, the acceptance tests pass, and every planted defect is caught.

## Getting started

Everything is in `practice/m09/defect-hunt-regression/start`. The folder `code` has the three modules as the shop uses them now, with the defects. Change them there, and leave the folder `stockroom/stockroom` as it is. The test file has two fixtures, `run` and `import_text`, that start each test with an empty database. This one imports a text:

```python
# from practice/m09/defect-hunt-regression/start/test_reports.py
@pytest.fixture
def import_text(run, tmp_path):
    """Write the text to a CSV file and import it."""
    def import_text(text):
        path = tmp_path / "delivery.csv"
        path.write_text(text, encoding="utf-8")
        return run("import", str(path))
    return import_text


def test_a_good_file_is_imported(import_text):
    assert import_text(DELIVERY) == (0, "2 products added\n", "")
```

Begin with Report 1. Write a test with the whole file of the report and run your suite on your version of the code:

```bash
python practice/check.py m09/defect-hunt-regression --run
```

See the test fail with the message of the report. Then remove rows, a few at a time, and run it again after each step. Only when the case is small, open `code/importer.py`.

Do not begin by looking for the defects in the code, or by comparing it with the original modules. At work there is no correct copy to compare with. The reports are what you have.

## Check your work

```bash
python practice/check.py m09/defect-hunt-regression
```

The checker first runs the fixed acceptance tests on your code. While a defect remains, it stops there and says `the acceptance tests fail on your code`. The names of those tests are only the numbers of the reports, so they tell you what still fails and not why.

After that, it runs your suite on your code and on the original Stockroom, and brings each defect back to see whether your tests notice it. To see how your test fails with one of them, use its name:

```bash
python practice/check.py m09/defect-hunt-regression --show m09-import-hides-known-sku
```

The checker does not see whether you reduced the cases, whether your tests failed before the fix, or what you answered to the person whose report is not a defect. Use the rubric for that. Then compare with the [solution](solution/README.md).

## Rubric

| Criterion | Not yet | Good | Very good |
|---|---|---|---|
| Reproduction | The fix came before the test | Each test was seen failing before the fix | The failure message shows the same problem as the report |
| Reduction | The test copies the whole report | Irrelevant rows and products are gone | You can say what happens if any remaining part is removed |
| Fix | It treats only the values of the report | It corrects the cause for every value | It is small, and nothing else changed in the module |
| Report that is not a defect | The code was changed to please the person | The rule stayed, and the answer names it | The answer also says what the person can do, or who can change the rule |
| Test names | They have the numbers of the reports | They say the rule | A person who never saw the reports understands what stopped working |

## Extensions

1. The three defects passed through a green suite. For each one, describe a suite that looks careful and does not notice it.
2. The defect of Report 2 also exists for `receive`. Does it need its own regression test? Decide and give the reason.
3. Imagine that the buyer of Report 4 convinces the team, and the rule changes. List what would have to change, and in what order.

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
