# Learning Hub integration contract

[English](0007-integration-contract.md) · [Português](0007-integration-contract.pt-BR.md) · [Español](0007-integration-contract.es.md)

**Status:** proposed in the foundation PR, and accepted only with its authorized squash.

An independent consumer validates the exact pin, the lock and the schema version, rejects invalid data and can return to the previous pin. It never executes code from the snapshot. This guide does not edit the registry. The contract is `integration/contract.json`, and the [handoff page](../learning-hub/handoff.md) says how to use it. The reference consumer and its tests show what must be refused.

Changes go through a reviewed ADR, and earlier versions are kept.
