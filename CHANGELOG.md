# Changelog

[English](CHANGELOG.md) · [Português](docs/localized/CHANGELOG.pt-BR.md) · [Español](docs/localized/CHANGELOG.es.md)

## Unreleased

- Learning Hub integration: the guide is registered in the Learning Hub. The README links to a new [related guides register](docs/specs/project-foundation/related-guides.md), which maps its topics to the other six guides. Lessons, assessments, the tag and the release are unchanged.

## 1.0.0

[Release notes](docs/releases/v1.0.0.md)

The first version has the complete curriculum in three languages, Stockroom and its practice folders, the projects, the reference, the assessments, the integration contract and the V1 visual identity.

### Development history

- Sprint 9: release notes in three languages, with their numbers compared with the curriculum, and the version in the README. The content did not change.
- Sprint 8: the visual identity V1, with a red bug as the mark, the README with banner, badges and a table of the modules, and a page with the full curriculum. Each quiz run now reads only its own folder, which removes an intermittent failure on Windows.
- Sprint 7: final review of every page, with corrections in the three languages, and the integration contract: the handoff page, a lock with the hash of each file, and a reference consumer that refuses anything that was not approved.
- Sprint 6: module M09 with eight projects, each with a rubric and a separate solution, and module M11 with 36 quizzes, 12 challenges, 24 technical questions and three mock interviews, all with answers on separate pages. The checker can also check code changed by the learner and suites that depend on the order of sets. The project suite has six more tests.
- Sprint 5: modules M07 (coverage and suite quality) and M08 (TDD, maintenance and strategy) with 14 lessons and their answers, the M10 reference with 100 entries, and Stockroom 0.4.0 with whole-box orders and the labels of an older system. The list of lessons in the README no longer repeats M01 to M03.
- Sprint 4: modules M04 (test doubles), M05 (integration tests) and M06 (debugging and regression) with 23 lessons and their answers, and Stockroom 0.3.0 with CSV import, SQLite, alerts, a command line and a small API. The lock gains FastAPI and its test client.
- Sprint 3: modules M01 (pytest fundamentals), M02 (case design) and M03 (fixtures) with 24 lessons and their answers, and Stockroom 0.2.0 with a stock of several products, orders, a forecast and JSON files.
- Sprint 2: module M00 with seven lessons and their answers, the planted-defect checker for the exercises, and automatic checks that compare the code, commands and output shown in the lessons with the real files and results.
- Sprint 1: foundation documents, ten ADRs, the planned curriculum (12 modules, 96 entries) with its schema and validator, the overlap map, Stockroom 0.1.0 with its first suite, the hashed dependency lock and CI on Ubuntu and Windows.
