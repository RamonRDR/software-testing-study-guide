# Dependencies and pinned versions

[English](0003-dependency-policy.md) · [Português](0003-dependency-policy.pt-BR.md) · [Español](0003-dependency-policy.es.md)

**Status:** proposed in the foundation PR, and accepted only with its authorized squash.

The validators and their tests use only the Python standard library. Practice uses pytest and pytest-cov, declared with exact versions in `requirements/runtime.in` and installed only from `requirements/runtime.txt`, a lock with SHA-256 hashes. FastAPI and its test client join the lock in the integration module (M05) and are used only there. Hypothesis and mutation testing tools are mentioned, never required.

Changes go through a reviewed ADR, and earlier versions are kept.
