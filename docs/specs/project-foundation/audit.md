# Audit

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Checked locally on 2026-12-23 with Python 3.12.3 on Linux:

- The foundation validator, the curriculum validator and the unit tests pass, with the standard library only.
- The Stockroom suite passes with pytest 9.2.0 and pytest-cov 7.1.0 from the hashed lock, in file order and in reverse order, with full branch coverage.
- The smoke reports a defect planted in the rules, a test that depends on order, a skipped test and a wrong count.

Repository read back on the same day: public, MIT, `main` at `b372891`, squash only, automatic deletion of merged branches, secret scanning and push protection on. The ruleset `main protection` (30372933) is active, without bypass; it requires a PR, resolved conversations and linear history, and blocks deletion and force push.

Not verified by this record: Windows, the required checks and Codex Review. Their evidence belongs to the PR.
