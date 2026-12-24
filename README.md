# Software Testing Study Guide

[English](README.md) · [Português](docs/localized/README.pt-BR.md) · [Español](docs/localized/README.es.md)

**Study. Understand. Practice.**

A free, independent guide to software testing with Python and pytest, in English, Portuguese and Spanish. You learn to design cases, write and debug tests, isolate files and databases, use test doubles with care, and prove that your suite finds defects. Practice uses Stockroom, a small fictional inventory that runs on your own machine.

**Status:** in development. Modules M00 to M03 are published, and M04 to M11 are planned.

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

Each lesson ends with an activity, and the answers are in a separate file for each module. Before you run the examples, [prepare the environment](modules/m00/python-environment/README.md).

## More about the guide

- [Roadmap](docs/roadmap.md)
- [Specification](docs/specs/project-foundation/specification.md)
- [What the other guides already teach](docs/specs/project-foundation/overlap-map.md)
- [Contributing](CONTRIBUTING.md)
- [MIT License](LICENSE)
