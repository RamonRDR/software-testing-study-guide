# Repository governance and CI

[English](0009-repository-governance.md) · [Português](0009-repository-governance.pt-BR.md) · [Español](0009-repository-governance.es.md)

**Status:** proposed in the foundation PR, and accepted only with its authorized squash.

Each PR follows the same gates: approved scope, verified baseline, focused branch, implementation with tests, Actions logs read on the exact HEAD, Codex Review on the exact HEAD, findings fixed and revalidated, a separate final audit, explicit squash authorization and a check of `main` after the merge. No direct push to `main`, auto-merge, bypass, force push or unresolved review thread. A green check is not permission, and checks are never disabled to merge. Commits use Conventional Commits in English and the maintainer's noreply address.

A PR may bring together the modules of one sprint, with at least one commit per module. Contributors may write in parallel, each in a separate folder; one integrator changes the shared files, reviews the whole and answers for the PR.

CI has two jobs, each on Ubuntu and Windows: `Repository Quality`, with the standard library only, and `Testing Smoke`, which installs the hashed lock and runs the fixed suites. Actions are pinned by SHA, with read-only permission and a time limit. The four check names become required only after they appear in a real run.

Changes go through a reviewed ADR, and earlier versions are kept.
