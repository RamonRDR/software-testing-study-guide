# Agent instructions

[English](AGENTS.md) · [Português](docs/localized/AGENTS.pt-BR.md) · [Español](docs/localized/AGENTS.es.md)

Each PR follows the same gates: approved scope, verified baseline, focused branch, implementation with tests, Actions logs read on the exact HEAD, Codex Review on the exact HEAD, findings fixed and revalidated, a separate final audit, explicit squash authorization and a check of `main` after the merge. No direct push to `main`, auto-merge, bypass, force push or unresolved review thread. A green check is not permission, and checks are never disabled to merge. Commits use Conventional Commits in English and the maintainer's noreply address.

A PR may bring together the modules of one sprint, with at least one commit per module. Contributors may write in parallel, each in a separate folder; one integrator changes the shared files, reviews the whole and answers for the PR.

- Read the [constitution](docs/specs/project-foundation/constitution.md), the [specification](docs/specs/project-foundation/specification.md) and the [overlap map](docs/specs/project-foundation/overlap-map.md) before writing content.
- Validators and their tests use only the Python standard library. pytest and its plugins come only from the hashed lock.
- Keep the three languages equal in objectives, sequence, code and results.
- Every activity is published with its answer or commented solution, in the three languages.
- Use fictional data. No real credentials, personal data, third-party services or private links.
- Learner code never runs in CI. Tests that fail on purpose stay outside the collected folders.
- Report what was not verified. Do not invent results.
