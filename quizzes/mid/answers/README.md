# Mid-level Quiz: Answers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Question 1

**Answer:** `0 0`

Nobody configured `history.was_sent`, so it returns another `Mock`, which counts as true. For the function, the alert was already sent, and nothing goes out. The answer `1 1` needs `history.was_sent.return_value = False`.

**Lesson:** [Mock Objects and Call Checks](../../../modules/m04/mock-objects/README.md)

## Question 2

**Answer:** a) A spy, because it notes the calls and the test reads the notes

`send` writes down how it was called, and the test looks at the notes afterwards: that is a spy. A mock would answer the question itself, with a check such as `assert_called_once_with`. A stub would only give the code a fixed answer, and nobody would look at its calls.

**Lesson:** [Kinds of Test Doubles](../../../modules/m04/kinds-of-doubles/README.md)

## Question 3

**Answer:** d) `"stockroom.cli.read_products"`

The `from ... import` line created a second name in `cli.py`, and `_import` looks the function up there. A patch in `stockroom.importer`, where the function was written, changes only the first name, so the command would still read the file.

**Lesson:** [Where to Patch and autospec](../../../modules/m04/where-to-patch/README.md)

## Question 4

**Answer:** True

The test chooses both things that change: the date and the seed. Two objects `random.Random(7)` start from the same point and give the same first number. With one object for both calls it would be different, because the second call would take the next number.

**Lesson:** [Controlling Time and Randomness](../../../modules/m04/controlling-time/README.md)

## Question 5

**Answer:** b) Receive units, then read them with a second connection to the file

Without the `with` block, nobody saves the change. The connection that made it still sees it, so a test that reads with the same connection passes. Only another connection to the same file sees what was really saved. The rule itself is right, so more cases of `rules.receive` do not help.

**Lesson:** [Choosing the Test Level](../../../modules/m05/choosing-the-level/README.md), [An Isolated SQLite Database](../../../modules/m05/sqlite-isolation/README.md)

## Question 6

**Answer:** `10`

The cable goes from 10 to 6, and then the mouse refuses, because it has only 3 units. The error leaves the `with` block, and the rollback undoes the change of the cable. The answer 6 would be right without the transaction.

**Lesson:** [Transactions and Constraints](../../../modules/m05/transactions-and-constraints/README.md)

## Question 7

**Answer:** a) The return value 1, the message in `err`, and nothing in `out`

`main` catches `InsufficientStock`, prints the message to `sys.stderr` and returns 1. The output stays empty, so a script that saves it does not mix an error with data. Code 2 belongs to `argparse`, for a command with wrong usage, and this command is well written.

**Lesson:** [Testing a Command Line](../../../modules/m05/command-line-tests/README.md)

## Question 8

**Answer:** c) Two products and two problems

The quantity `three` is not a whole number, and the second `CAB-001` is a repeated SKU: two problems. The first cable and the keyboard are good, because 0 units is a valid quantity. The function raises `ValueError` only when the columns of the file are wrong.

**Lesson:** [Files and CSV Import](../../../modules/m05/files-and-csv/README.md)

## Question 9

**Answer:** `422`

The request has two problems: the SKU does not exist, and the amount is not valid. FastAPI checks the data before our function runs, so nobody looks for the SKU, and the answer is not 404. To test 404, send a valid amount: one invalid thing at a time.

**Lesson:** [Testing a Small API](../../../modules/m05/api-tests/README.md)

## Question 10

**Answer:** d) In the first exception: a `TypeError`, because fields are missing

The text is valid JSON and it is a list, so the first lines work. `Product(**item)` fails with `TypeError`, because the name and the two numbers are missing. The code catches it and explains it with `from error`. The last exception says what the program reported, and the origin is above it.

**Lesson:** [Reading a Traceback](../../../modules/m06/reading-tracebacks/README.md)

## Question 11

**Answer:** a) Because Git changes the files at each step, and an older commit would not have the test

Git replaces the files of the folder with those of the commit that it is checking. If the test were in a recent commit, it would not exist in the older ones, and the command would fail there for the wrong reason. Git leaves a file that is in no commit where it is.

**Lesson:** [Finding the Commit with git bisect](../../../modules/m06/bisecting-history/README.md)

## Question 12

**Answer:** False

The mouse comes first and refuses at once, so the old version never touches the cable, and the test passes with the defect. The cable must come first: its units leave, and then the mouse refuses. Seeing the test fail before the correction would have shown the mistake.

**Lesson:** [Regression Tests](../../../modules/m06/regression-tests/README.md), [Reducing the Failing Case](../../../modules/m06/reducing-the-case/README.md)

## Navigation

[Guide](../../../README.md) · [Back to the questions](../README.md)
