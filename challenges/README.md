# Challenges

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**How to use.** In each challenge you write tests. The checker requires that they pass on the correct code and fail on each planted defect. To catch all of them does not prove that the suite is complete.

## Junior

### 1. The list to restock

`challenge-junior-01` · Difficulty: easy

About 20 minutes. `Stock.to_restock` answers the first question of each morning: what must be ordered? The start test only counts the elements of the answer.

Test these rules:

- The list has the SKU of each product that is at or below its reorder point.
- A product above its reorder point is not in the list.
- The SKUs come in order, whatever the order in which the products were added.

Choose one product for each situation that can change the answer. Write a small factory, so that each test shows only the values that matter to it.

Your work goes in [`practice/m11/restock-list/start`](../stockroom/practice/m11/restock-list/start). Check it from the `stockroom` folder:

```bash
python practice/check.py m11/restock-list
```

### 2. The text of a label

`challenge-junior-02` · Difficulty: medium

About 25 minutes. The function `label` has no documentation, so these are its rules, given by the people who use the labels:

- Every label has the number of the SKU and the name in capital letters.
- A box label also has the units, always in the form `x4`. It never has a mark.
- A shelf label has the mark `OUT` when the product has no units.
- A shelf label has a star when the product has units and is at or below its reorder point.
- Otherwise, a shelf label has no mark.

Two conditions decide the text: the kind of label and the state of the stock. Write the table of combinations first, and then one test that runs all of them. `make_label` already chooses the kind for you.

Your work goes in [`practice/m11/label-table/start`](../stockroom/practice/m11/label-table/start). Check it from the `stockroom` folder:

```bash
python practice/check.py m11/label-table
```

### 3. Orders that make no sense

`challenge-junior-03` · Difficulty: medium

About 25 minutes. `boxes_to_order` says how many boxes to ask from the supplier. Before the calculation, it refuses requests that make no sense:

- The target must be above the reorder point. If not, the error is `ValueError`, with the message `target must be above the reorder point`.
- A box has at least 1 unit. If not, the error is `ValueError`, with the message `box must be at least 1`.
- The target and the box are whole numbers. If not, the error is `TypeError`, and the message names the field, as in `target must be a whole number`.

The start test uses a target that is far from the limit and accepts any `ValueError`. Test each refusal where it begins. For each limit, also test the nearest value that is accepted.

Your work goes in [`practice/m11/impossible-orders/start`](../stockroom/practice/m11/impossible-orders/start). Check it from the `stockroom` folder:

```bash
python practice/check.py m11/impossible-orders
```

### 4. Files that cannot be loaded

`challenge-junior-04` · Difficulty: hard

About 30 minutes. Each evening the shop saves its stock to a JSON file with the name of the day, and each morning `storage.load` reads one. Sometimes a person edits the file by hand and breaks it.

Test these rules:

- Any file whose content is not a list of complete products gives a `ValueError`.
- The message has the name of the file, because the folder has many: `monday.json is not a valid stock file`.
- An empty list is a valid file. It is a stock without products.

A file can be broken in more than one way. Read `load` and ask which steps can fail: reading the text as JSON, checking that it is a list and creating each product. Write the files in `tmp_path`.

Your work goes in [`practice/m11/broken-stock-files/start`](../stockroom/practice/m11/broken-stock-files/start). Check it from the `stockroom` folder:

```bash
python practice/check.py m11/broken-stock-files
```

## Mid-level

### 5. What the API answers

`challenge-mid-01` · Difficulty: easy

About 25 minutes. Another program uses the Stockroom API and trusts its answers without looking at the stock. The start test only checks the status of one accepted removal.

Test this contract:

- An accepted removal answers 200, and the body has the product as it is after the removal.
- To read a SKU that does not exist answers 404, and the detail says `KEY-001 is not in the stock`.
- The amount is a whole number in the JSON. An amount sent as text, such as `"3"`, answers 422, and the stock does not change.

The fixture `client` calls the application in the same process, without a server.

Your work goes in [`practice/m11/api-answers/start`](../stockroom/practice/m11/api-answers/start). Check it from the `stockroom` folder:

```bash
python practice/check.py m11/api-answers
```

### 6. The second import

`challenge-mid-02` · Difficulty: medium

About 30 minutes. The supplier sends the complete list of products every week, and someone runs the command `import` with it. From the second week on, most of the products are already in the database.

Test what the command does then:

- A product that already exists stays as it is. The units that the shop has now are worth more than the ones in the file.
- The new products are added, also when they come after one that exists.
- The total on the screen counts only the products that were added.
- Each SKU that exists is reported in the error output, and the exit code is 1.

The start test covers only the first import, in an empty database. Think about what must happen between the two imports, so that the test can tell an old value from a new one.

Your work goes in [`practice/m11/second-import/start`](../stockroom/practice/m11/second-import/start). Check it from the `stockroom` folder:

```bash
python practice/check.py m11/second-import
```

### 7. Mail without a server

`challenge-mid-03` · Difficulty: hard

About 40 minutes. `send_mail` is the only function of Stockroom that talks to the network. The start test replaces the function itself, so none of its lines ever runs.

Test these rules without opening any connection:

- The message goes through the server named in the variable `STOCKROOM_MAIL_HOST`.
- The connection has a time limit, so that the program never waits forever. The exact number is a detail.
- The message has the recipient, the subject and the text, each one in its place.

Read `mail.py` and find the last name of the project before the network. Replace that name with a small fake that keeps what it receives. Look at how the code uses the object: it opens it with `with`.

Your work goes in [`practice/m11/mail-without-server/start`](../stockroom/practice/m11/mail-without-server/start). Check it from the `stockroom` folder:

```bash
python practice/check.py m11/mail-without-server
```

### 8. A fake that tells the truth

`challenge-mid-04` · Difficulty: medium

About 35 minutes. The tests of the alerts use `FakeHistory`, because it is fast. Nobody ever checked that it behaves like `SqliteHistory`, the history that the shop really uses. If the two differ, the tests of the alerts are green about a situation that does not exist.

The contract of a history is:

- An alert counts only for its own SKU.
- An alert counts only for its own day, and not for the days before or after it.
- A new alert does not erase an earlier one.
- To record the same alert twice changes nothing.

Write one set of tests for the contract and run it on both histories. If a test fails with only one of them, find out which one breaks the contract. The fake is in the test file, and you may change it. `SqliteHistory` is correct.

Your work goes in [`practice/m11/trusted-fake/start`](../stockroom/practice/m11/trusted-fake/start). Check it from the `stockroom` folder:

```bash
python practice/check.py m11/trusted-fake
```

## Senior

### 9. Green here, red on a clean machine

`challenge-senior-01` · Difficulty: easy

About 20 minutes. A colleague sends you this message: "The test passes on my computer and fails in CI. I ran CI again and it is still red. Can we skip it?"

Run it both ways and compare the messages:

```bash
python -m pytest -q practice/m11/clean-machine/start
```

The checker behaves like CI here: it copies the suite to a new folder and runs it there. The file `supplier.csv` is next to the test and goes with it.

First, explain the difference in one sentence. Then correct the test, so that it passes in both places without a copy of the file in another folder. Finally, make it check what the importer promises about this file:

- The name of the product arrives with its accents.
- The row with a wrong quantity is reported with its line and the name of the column.

Your work goes in [`practice/m11/clean-machine/start`](../stockroom/practice/m11/clean-machine/start). Check it from the `stockroom` folder:

```bash
python practice/check.py m11/clean-machine
```

### 10. Tests that cannot fail

`challenge-senior-02` · Difficulty: medium

About 30 minutes. This suite came in a pull request. It has three good names and three green tests, and none of the three notices the defect that its name promises to find.

The rules in the names are right:

- Only the products at or below their reorder point need restock.
- A removal above the stock is refused, and the message says how many units there are.
- The products come in SKU order.

For each test, find out why it stays green before you change it. Write the reason in one sentence, as a comment for the author. Then correct the test and keep its name. You can plant each defect yourself, in a copy of the code or with `--show` and its name in the checker.

Your work goes in [`practice/m11/silent-tests/start`](../stockroom/practice/m11/silent-tests/start). Check it from the `stockroom` folder:

```bash
python practice/check.py m11/silent-tests
```

### 11. Two commands, one function

`challenge-senior-03` · Difficulty: medium

About 45 minutes. In `cli.py`, the functions `_receive` and `_remove` are almost the same. The team wants one function for both, because the next change would have to be made twice.

This challenge also checks code. Your version is `start/code/cli.py`, and the folder `stockroom/stockroom` does not change.

1. First write the tests that make the refactoring safe, in `start/test_commands.py`. They describe what each command does today: the exit code, the normal output and the error output, when it works and when the stock refuses it.
2. Then join the two functions in small steps. Run your suite on your version after each one:

```bash
python practice/check.py m11/command-refactor --run
```

The behavior stays the same, and the text `now has` appears only once in the file. The checker says `the acceptance tests fail on your code` until that is true. After that, it plants mistakes that are common in this kind of change.

Your work goes in [`practice/m11/command-refactor/start`](../stockroom/practice/m11/command-refactor/start). Check it from the `stockroom` folder:

```bash
python practice/check.py m11/command-refactor
```

### 12. Many operations, one answer

`challenge-senior-04` · Difficulty: hard

About 45 minutes. `Stock` keeps the products in memory, and `SqliteStock` does the same in a database. Their docstrings promise the same operations and the same errors. The small examples pass, but the shop says that the database is wrong "after a busy day". Nobody knows which situation causes it.

Do not try to guess the situation. Write a test that repeats many operations on the two stocks and compares them after each one:

- The operations are `receive` and `remove_all`, with several products and different amounts.
- After each operation, the two stocks have the same products.
- When one refuses an order, the other refuses it with the same message.
- The operations are chosen at random, but every run uses the same ones.
- When the test fails, the message says which seed, which step and which operation.

Then ask whether your operations are varied enough. Do the stocks become empty? Do they become large? Are there orders with many products?

Your work goes in [`practice/m11/random-operations/start`](../stockroom/practice/m11/random-operations/start). Check it from the `stockroom` folder:

```bash
python practice/check.py m11/random-operations
```

## Navigation

[Guide](../README.md) · [Answers](answers/README.md)
