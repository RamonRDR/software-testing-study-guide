# Preliminary contracts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Version 0.1.0. No integration is active.

## Curriculum manifest

The [manifest](../../../../curriculum/manifest.json) is the planned inventory, checked against its [schema](../../../../schemas/curriculum-manifest.schema.json).

- Entry IDs follow `mNN.semantic-slug` and do not change with titles or translations.
- Order is the navigation order. Prerequisites only point to earlier modules and entries, so cycles are impossible.
- Titles and objectives exist in `en`, `pt-BR` and `es`, with the same number of objectives.
- A planned path must not exist yet. A published entry needs its three files, and a published lesson also needs the fixed section structure.

## Reference

Twelve categories with 100 entries in total. The fields of each entry are defined in Sprint 5.

## Stockroom

[Stockroom](../../../../stockroom/stockroom/rules.py) 0.1.0 offers `Product`, `receive`, `remove` and `needs_restock`. Invalid types raise `TypeError`, invalid values raise `ValueError`, and removing more than the stock raises `InsufficientStock`. Operations return a new product and never change the original. Later sprints extend this contract by version.

## Learning Hub

The consumer, the lock and the negative cases arrive in Sprint 7.
