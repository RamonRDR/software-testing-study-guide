# Software Testing Study Guide

[English](README.md) · [Português](docs/localized/README.pt-BR.md) · [Español](docs/localized/README.es.md)

**Study. Understand. Practice.**

A free, independent guide to software testing with Python and pytest, in English, Portuguese and Spanish. You learn to design cases, write and debug tests, isolate files and databases, use test doubles with care, and prove that your suite finds defects. Practice uses Stockroom, a small fictional inventory that runs on your own machine.

**Status:** in development. All the content of modules M00 to M11 is published. The visual identity and version 1.0.0 come next.

## Start here

**M00 · Getting Started & Environment** ([Answers](modules/m00/answers/README.md))

1. [Why Test Software](modules/m00/why-test/README.md)
2. [Virtual Environment and Pinned Dependencies](modules/m00/python-environment/README.md)
3. [The Stockroom Project](modules/m00/the-stockroom-project/README.md)
4. [Your First Test](modules/m00/first-test/README.md)
5. [Watching a Test Fail](modules/m00/watching-a-test-fail/README.md)
6. [Test Files and Project Layout](modules/m00/test-layout/README.md)
7. [The Daily Test Loop](modules/m00/daily-test-loop/README.md)

**M01 · pytest Fundamentals** ([Answers](modules/m01/answers/README.md))

1. [assert and Its Failure Report](modules/m01/assert-and-introspection/README.md)
2. [Arrange, Act, Assert](modules/m01/arrange-act-assert/README.md)
3. [Names That Explain Behavior](modules/m01/test-names/README.md)
4. [Selecting Which Tests to Run](modules/m01/selecting-tests/README.md)
5. [Testing Exceptions](modules/m01/testing-exceptions/README.md)
6. [Comparing Numbers and Collections](modules/m01/comparing-values/README.md)
7. [Markers, skip and xfail](modules/m01/markers-skip-xfail/README.md)
8. [Reading Reports and Exit Codes](modules/m01/reading-reports/README.md)

**M02 · Test Case Design & Negative Cases** ([Answers](modules/m02/answers/README.md))

1. [From a Rule to Test Cases](modules/m02/from-rule-to-cases/README.md)
2. [Equivalence Partitions](modules/m02/equivalence-partitions/README.md)
3. [Boundary Values](modules/m02/boundary-values/README.md)
4. [Parametrized Tests](modules/m02/parametrization/README.md)
5. [Decision Tables](modules/m02/decision-tables/README.md)
6. [Invalid Input and Negative Cases](modules/m02/negative-cases/README.md)
7. [State After a Failure](modules/m02/state-after-failure/README.md)
8. [Invariants and Property Thinking](modules/m02/invariants-and-properties/README.md)

**M03 · Fixtures & Test Data** ([Answers](modules/m03/answers/README.md))

1. [Your First Fixture](modules/m03/first-fixture/README.md)
2. [Setup and Cleanup with yield](modules/m03/setup-and-cleanup/README.md)
3. [Fixture Scope](modules/m03/fixture-scope/README.md)
4. [Sharing Fixtures with conftest.py](modules/m03/conftest/README.md)
5. [Temporary Files with tmp_path](modules/m03/tmp-path/README.md)
6. [Data Factories](modules/m03/data-factories/README.md)
7. [Parametrized Fixtures](modules/m03/parametrized-fixtures/README.md)
8. [Isolation and Test Order](modules/m03/isolation-and-order/README.md)

**M04 · Test Doubles & Mocks** ([Answers](modules/m04/answers/README.md))

1. [Kinds of Test Doubles](modules/m04/kinds-of-doubles/README.md)
2. [Dependencies as Parameters](modules/m04/dependencies-as-parameters/README.md)
3. [Hand-Written Fakes](modules/m04/hand-written-fakes/README.md)
4. [Replacing Values with monkeypatch](modules/m04/monkeypatch/README.md)
5. [Mock Objects and Call Checks](modules/m04/mock-objects/README.md)
6. [Where to Patch and autospec](modules/m04/where-to-patch/README.md)
7. [Controlling Time and Randomness](modules/m04/controlling-time/README.md)
8. [When There Are Too Many Mocks](modules/m04/too-many-mocks/README.md)

**M05 · Integration Tests** ([Answers](modules/m05/answers/README.md))

1. [Choosing the Test Level](modules/m05/choosing-the-level/README.md)
2. [Files and CSV Import](modules/m05/files-and-csv/README.md)
3. [An Isolated SQLite Database](modules/m05/sqlite-isolation/README.md)
4. [Transactions and Constraints](modules/m05/transactions-and-constraints/README.md)
5. [Testing a Command Line](modules/m05/command-line-tests/README.md)
6. [Testing a Small API](modules/m05/api-tests/README.md)
7. [Contracts Between Layers](modules/m05/contract-between-layers/README.md)
8. [Fast and Reliable Integration Tests](modules/m05/reliable-integration/README.md)

**M06 · Debugging & Regression** ([Answers](modules/m06/answers/README.md))

1. [Reading a Traceback](modules/m06/reading-tracebacks/README.md)
2. [Debugging with pdb](modules/m06/debugging-with-pdb/README.md)
3. [Logs and Captured Output](modules/m06/logs-and-captured-output/README.md)
4. [Reproducing a Defect](modules/m06/reproducing-a-defect/README.md)
5. [Reducing the Failing Case](modules/m06/reducing-the-case/README.md)
6. [Regression Tests](modules/m06/regression-tests/README.md)
7. [Finding the Commit with git bisect](modules/m06/bisecting-history/README.md)

**M07 · Coverage & Suite Quality** ([Answers](modules/m07/answers/README.md))

1. [Line and Branch Coverage](modules/m07/line-and-branch-coverage/README.md)
2. [What Coverage Does Not Prove](modules/m07/what-coverage-misses/README.md)
3. [Checking a Suite with Planted Defects](modules/m07/planted-defects/README.md)
4. [Flaky Tests](modules/m07/flaky-tests/README.md)
5. [Order-Dependent Tests](modules/m07/order-dependence/README.md)
6. [Slow Suites](modules/m07/slow-suites/README.md)
7. [Judging the Health of a Suite](modules/m07/suite-health/README.md)

**M08 · TDD, Maintenance & Strategy** ([Answers](modules/m08/answers/README.md))

1. [The TDD Cycle](modules/m08/tdd-cycle/README.md)
2. [Refactoring with Tests](modules/m08/refactoring-with-tests/README.md)
3. [Testing Legacy Code](modules/m08/legacy-code/README.md)
4. [A Risk-Based Test Strategy](modules/m08/risk-based-strategy/README.md)
5. [Reviewing Tests](modules/m08/reviewing-tests/README.md)
6. [The Suite in CI](modules/m08/suite-in-ci/README.md)
7. [Maintaining and Removing Tests](modules/m08/test-maintenance/README.md)

**M09 · Practical Projects**

1. [Stock Rules Suite](projects/stock-rules-suite/README.md)
2. [Validation & Negative Cases](projects/validation-negative-cases/README.md)
3. [Tested CSV Importer](projects/tested-csv-importer/README.md)
4. [Isolated SQLite Persistence](projects/isolated-sqlite-persistence/README.md)
5. [Restock Alerts with Test Doubles](projects/restock-alerts-doubles/README.md)
6. [Defect Hunt & Regression](projects/defect-hunt-regression/README.md)
7. [Flaky Suite Rescue](projects/flaky-suite-rescue/README.md)
8. [Risk-Based Suite Review](projects/risk-based-suite-review/README.md)

**M10 · Testing Reference**

1. [Command-Line Options](reference/command-line-options/README.md)
2. [Configuration Options](reference/configuration-options/README.md)
3. [Assertions and Exceptions](reference/assertions-and-exceptions/README.md)
4. [Built-in Markers](reference/built-in-markers/README.md)
5. [Parametrization Options](reference/parametrization-options/README.md)
6. [Fixture Options](reference/fixture-options/README.md)
7. [Built-in Fixtures](reference/built-in-fixtures/README.md)
8. [Mock Objects and Checks](reference/mock-objects-and-checks/README.md)
9. [Patching Tools](reference/patching-tools/README.md)
10. [Integration Patterns](reference/integration-patterns/README.md)
11. [Debugging Tools](reference/debugging-tools/README.md)
12. [Coverage Options](reference/coverage-options/README.md)

**M11 · Practice & Technical Interviews**

1. [Junior Quiz](quizzes/junior/README.md)
2. [Mid-level Quiz](quizzes/mid/README.md)
3. [Senior Quiz](quizzes/senior/README.md)
4. [Challenges](challenges/README.md)
5. [Technical Interview Questions](interviews/questions/README.md)
6. [Junior Mock Interview](interviews/mocks/junior/README.md)
7. [Mid-level Mock Interview](interviews/mocks/mid/README.md)
8. [Senior Mock Interview](interviews/mocks/senior/README.md)

Each lesson ends with an activity, and the answers are in a separate file for each module. You need functions, exceptions and simple classes in Python, and for M05 also basic SQL and HTTP. Before you run the examples, [prepare the environment](modules/m00/python-environment/README.md).

## More about the guide

- [Roadmap](docs/roadmap.md)
- [Handoff to Learning Hub](docs/learning-hub/handoff.md)
- [Specification](docs/specs/project-foundation/specification.md)
- [What the other guides already teach](docs/specs/project-foundation/overlap-map.md)
- [Contributing](CONTRIBUTING.md)
- [MIT License](LICENSE)
