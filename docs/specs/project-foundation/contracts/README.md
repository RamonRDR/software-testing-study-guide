# Contracts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

No integration is active.

## Curriculum manifest

The [manifest](../../../../curriculum/manifest.json) is the planned inventory, checked against its [schema](../../../../schemas/curriculum-manifest.schema.json).

- Entry IDs follow `mNN.semantic-slug` and do not change with titles or translations.
- Order is the navigation order. Prerequisites only point to earlier modules and entries, so cycles are impossible.
- Titles and objectives exist in `en`, `pt-BR` and `es`, with the same number of objectives.
- A planned path must not exist yet. A published entry needs its three files, and a published lesson also needs the fixed section structure.

## Reference

Twelve categories with 100 entries in total. The [validator](../../../../scripts/reference.py) checks each published page:

- The entries have the same four fields, in this order: purpose, signature, example and lesson.
- The heading of an entry is the name to look up. Code in a heading is the same in the three languages.
- Every example is a passage of a file in the `stockroom` folder, or a command with its real output. The last sections run the examples and link to the guide.
- The lesson is a published lesson of this guide, in the same language.

## Stockroom

[Stockroom](../../../../stockroom/stockroom/rules.py) 0.4.0 has these modules:

- `rules`: `Product`, `receive`, `remove` and `needs_restock`. They return a new product and never change the original.
- `stock`: `Stock` keeps several products and changes in place. `remove_all` takes units from all the requested products or from none.
- `orders`: `decide_order` returns `"ship"`, `"hold"`, `"backorder"` or `"reject"`.
- `forecast`: `days_left` returns how many days the stock lasts.
- `storage`: `save` and `load` keep a stock in a JSON file.
- `importer`: `read_products` returns the good rows of a CSV file and one problem for each bad row.
- `database`: `SqliteStock` has the operations and errors of `Stock`, and `SqliteHistory` remembers the alerts. The caller opens and closes the connection.
- `alerts`: `notify` receives everything it needs. `daily_alert` finds the buyer, the mail function and the date on its own.
- `mail`: `send_mail` needs `STOCKROOM_MAIL_HOST`. No lesson or test calls a real server.
- `references`: `new_reference` depends on the date and on chance, and both can be passed in.
- `cli`: `main` returns 0, or 1 when the stock refuses the command. `argparse` ends with 2 for wrong usage.
- `api`: `create_app` answers 404 for an unknown SKU, 409 for not enough stock and 422 for invalid data. It is the only module that needs FastAPI.
- `purchasing`: `boxes_to_order` returns the whole boxes that bring a product to a target.
- `labels`: `label` keeps the odd cases of an older system. Its tests record them.

Invalid types raise `TypeError`, invalid values raise `ValueError`, removing more than the stock raises `InsufficientStock`, and a SKU that is not in the stock raises `UnknownProduct`. Later sprints extend this contract by version.

## Lessons and practice

M00 sets the format for the lessons of the other modules. The [validator](../../../../scripts/lesson_code.py) and the [lesson test](../../../../runtime_tests/test_lessons.py) check it.

- Code blocks are the same in the three languages.
- A block that starts with `# practice/...`, `# tests/...` or `# pyproject.toml` is an exact copy of that file in the `stockroom` folder.
- A block that starts with `# from` and a path shows a passage of that file.
- A text block that starts with `$ python` shows a command and its real output, and a `pycon` block is a real Python session. CI runs both. The comparison ignores run times, the width of the rules and the lines that only underline code with `^`, because they change with the system and the Python 3.12 patch release.
- The commands are run in the `stockroom` folder.
- The answers of a module are in `modules/mNN/answers`, with one heading per lesson.

An exercise lives in `stockroom/practice/mNN/slug`, with `start` and `solution`. Its planted defects come from the [shared catalog](../../../../stockroom/practice/defects.json) or from the `defects.json` of its module: each one replaces a passage that appears exactly once in a file of Stockroom. The exercise with `anyOrder` must also pass from the last test to the first. The [checker](../../../../stockroom/practice/check.py) requires a suite that passes on the correct code, without skipped tests, and that fails on each defect.

## Projects

Each project has a page in `projects/slug` and a separate solution page in `projects/slug/solution`. The [validator](../../../../scripts/projects.py) checks the ten sections of the page, the rubric, the links between statement and solution, and the code, as in the lessons. The practice files are in `stockroom/practice/m09/slug`.

Two options of the checker serve projects:

- `code`: the learner also changes a module of Stockroom, in `start/code`. The fixed tests in `acceptance` and the learner's suite must pass on it. The planted defects always use the original code.
- `hashSeeds`: the suite must also pass once with each of these values of `PYTHONHASHSEED`, which change the order of sets.

## Assessments

The JSON files in [assessments](../../../../assessments/quizzes.json) are the source of the 36 quizzes, 12 challenges, 24 questions and 3 mock interviews. The [script](../../../../scripts/assessments.py) checks counts, levels, IDs, languages and lesson links, and writes the pages in `quizzes`, `challenges` and `interviews`. CI fails when a page differs from the data.

- IDs such as `quiz-junior-01` never change. The seniority, the difficulty and the lessons are separate fields.
- A quiz has a choice by letter, a true or false value, or one line of exact text. A quiz with code also has a check: CI runs it and compares the output.
- The answers are always on a separate page, linked from the statement: the answer with its reason, the solution with its explanation, or the model answer with its rubric.

## Learning Hub

A site uses one approved commit, with a lock that it keeps itself. The [contract](../../../../integration/contract.json) lists the data files and the frozen paths, the [handoff page](../../../learning-hub/handoff.md) has the rules, and the [reference consumer](../../../../scripts/consumer.py) applies them. CI checks that it refuses each invalid case.
