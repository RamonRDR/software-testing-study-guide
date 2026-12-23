# Safe execution

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

**Status:** proposed in the foundation PR, and accepted only with its authorized squash.

Practice runs locally, without administrator rights, network access or real services. Files and SQLite databases live in temporary folders, and data is fictional. CI runs only the fixed code tracked in this repository, never learner code. Tests that fail on purpose stay outside the collected folders and are run by a checker that expects that exact failure.

Changes go through a reviewed ADR, and earlier versions are kept.
