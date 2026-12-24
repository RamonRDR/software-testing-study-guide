# Specification

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Target: v1.0.0, guide ID `software-testing-study-guide`, public under the MIT license. After the guide, a learner designs, writes, debugs and maintains tests in Python with pytest, and shows that the suite finds defects.

## Scope

- **Included:** pytest, case design, fixtures, test doubles, integration with files, SQLite, a command line and a small API, debugging, regression, coverage, flaky tests, TDD, legacy code and strategy.
- **Not included:** browser, mobile, load and offensive security tests, required PostgreSQL or Docker, pipeline construction, other languages and third-party APIs.

## Prerequisites

- **Required:** functions, modules, exceptions, simple classes and virtual environments in Python; running commands in a terminal.
- **For M05:** basic SQL and HTTP.
- **Recommended:** basic Git and FastAPI.

## Goals by seniority

These are study goals, not a promise of a job or certification.

- **Junior:** writes clear tests, covers boundaries and errors, uses simple fixtures, reads a failure and writes a regression test.
- **Mid-level:** chooses the test level, isolates databases and files, uses doubles without excess, reads coverage and fixes flaky tests.
- **Senior:** defines a risk-based strategy, reviews suites, tests legacy code, balances cost and confidence, and explains what the suite does not cover.

## Planned curriculum

| ID | Module | Entries |
|---|---|---:|
| M00 | Getting Started & Environment | 7 |
| M01 | pytest Fundamentals | 8 |
| M02 | Test Case Design & Negative Cases | 8 |
| M03 | Fixtures & Test Data | 8 |
| M04 | Test Doubles & Mocks | 8 |
| M05 | Integration Tests | 8 |
| M06 | Debugging & Regression | 7 |
| M07 | Coverage & Suite Quality | 7 |
| M08 | TDD, Maintenance & Strategy | 7 |
| M09 | Practical Projects | 8 |
| M10 | Testing Reference | 12 |
| M11 | Practice & Technical Interviews | 8 |

Total: 96 planned entries (68 lessons, 8 projects, 12 reference categories, 8 assessment chapters). M00 to M08 and M10 are published (68 lessons and 12 reference categories).

## Projects

- Junior: Stock Rules Suite. Write the test suite for the stock rules and catch every planted defect.
- Junior: Validation & Negative Cases. Cover product validation with partitions, boundaries and negative cases.
- Junior: Tested CSV Importer. Test and complete a CSV importer that reports each rejected line.
- Mid-level: Isolated SQLite Persistence. Test the SQLite storage with an isolated database, constraints and rollback.
- Mid-level: Restock Alerts with Test Doubles. Test the restock alert service with doubles and without excessive mocking.
- Mid-level: Defect Hunt & Regression. Reproduce, reduce and fix reported defects, each with a regression test.
- Senior: Flaky Suite Rescue. Make an unstable suite repeatable in any order and explain each cause.
- Senior: Risk-Based Suite Review. Review a suite and defend a test strategy based on risk and cost.

Standard profile: 36 quizzes (12/12/12), 12 challenges (4/4/4), 24 technical questions (8/8/8), 8 projects (3/3/2) and 3 mock interviews (1/1/1; 30/45/60 minutes), ordered Junior/Mid-level/Senior. That is 75 assessment records plus 8 projects. Languages do not multiply counts, and difficulty is recorded separately from recommended seniority.
