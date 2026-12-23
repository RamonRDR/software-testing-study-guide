# Overlap map

[English](overlap-map.md) · [Português](overlap-map.pt-BR.md) · [Español](overlap-map.es.md)

Other Learning Hub guides already teach part of this subject. This map sets what each module adds, so that lessons do not repeat them. The links point to published releases and are optional reading.

| Module | Already taught in | What is there | What this guide adds |
|---|---|---|---|
| M00, M01 | [Python: pytest](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/external-libraries/04-pytest/README.md) | Discovery, assertions, exceptions, markers, selection and reports | One rule at a time, always seeing the test fail first. No tour of every option |
| M02 | [Python: pytest](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/external-libraries/04-pytest/README.md) | Parametrization syntax | How to choose the cases: partitions, boundaries, decision tables, negative cases and invariants |
| M03 | [Python: pytest](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/external-libraries/04-pytest/README.md), [FastAPI: fixtures](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.0.0/modules/m07/fixtures-and-factories/README.md) | Fixture features and factories for API tests | Choosing scope, cleanup and data by the isolation each test needs |
| M04 | [Python: pytest](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/external-libraries/04-pytest/README.md), [FastAPI: overrides](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.0.0/modules/m07/dependency-overrides/README.md) | `monkeypatch`, a first look at mocks and FastAPI overrides | The kinds of doubles, fakes, `autospec` and when a mock makes a test worse |
| M05 | [FastAPI: TestClient](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.0.0/modules/m07/test-client/README.md), [FastAPI: database](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.0.0/modules/m07/database-tests/README.md), [SQL: transactions](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m07/transactions/README.md), [HTTP: contracts](https://github.com/RamonRDR/http-api-study-guide/blob/v1.0.0/modules/m07/contract-testing/README.md) | API and database tests with FastAPI and SQLAlchemy, transactions in SQL and HTTP contracts | Files, plain `sqlite3`, command line and one short API lesson. No authentication or SQLAlchemy |
| M06 | [Python: debugging](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/manual-programming-practices/01-manual-coding-and-debugging/README.md), [Git: bisect](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/advanced-git/01-bisect/README.md), [Terminal: logging](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.0.0/modules/m05/logging/README.md) | Manual debugging, `git bisect` commands and logs in shell scripts | The path from a bug report to a regression test. `git bisect` appears with a test as its check |
| M07 | [Python: pytest](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/external-libraries/04-pytest/README.md) | Short notes on coverage, flaky tests and order | Practice with each problem, branch coverage and planted defects |
| M08 | [Python: TDD](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/manual-programming-practices/03-test-driven-development/README.md), [Git: TDD](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/professional-workflows/10-test-driven-development/README.md), [Git: CI](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/ci-cd/03-github-actions/README.md), [FastAPI: strategy](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.0.0/modules/m07/testing-strategy/README.md) | The TDD cycle, building pipelines and a strategy for APIs | One TDD lesson, then legacy code, risk, test review and maintenance. CI is read, not built |

## Rules for authors

- Explain only the minimum that the lesson needs, in new words and with Stockroom examples.
- Never copy text, code or exercises from another guide.
- Link the other guide as optional depth, never as a required step.
- If a lesson has nothing to add to this map, propose a change before writing it.
