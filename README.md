# Software Testing Study Guide

[English](README.md) · [Português](docs/localized/README.pt-BR.md) · [Español](docs/localized/README.es.md)

**Study. Understand. Practice.**

A free, independent guide to software testing with Python and pytest, in English, Portuguese and Spanish. You learn to design cases, write and debug tests, isolate files and databases, use test doubles with care, and prove that your suite finds defects. Practice uses Stockroom, a small fictional inventory that runs on your own machine.

**Status:** in development. Modules M00 to M06 are published, and M07 to M11 are planned.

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

Each lesson ends with an activity, and the answers are in a separate file for each module. Before you run the examples, [prepare the environment](modules/m00/python-environment/README.md).

## More about the guide

- [Roadmap](docs/roadmap.md)
- [Specification](docs/specs/project-foundation/specification.md)
- [What the other guides already teach](docs/specs/project-foundation/overlap-map.md)
- [Contributing](CONTRIBUTING.md)
- [MIT License](LICENSE)
