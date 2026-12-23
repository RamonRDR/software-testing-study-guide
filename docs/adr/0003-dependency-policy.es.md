# Dependencias y versiones fijadas

[English](0003-dependency-policy.md) · [Português](0003-dependency-policy.pt-BR.md) · [Español](0003-dependency-policy.es.md)

**Estado:** propuesta en el PR de fundación y aceptada solo con su squash autorizado.

Los validadores y sus pruebas usan solo la biblioteca estándar de Python. La práctica usa pytest y pytest-cov, declarados con versiones exactas en `requirements/runtime.in` e instalados solo desde `requirements/runtime.txt`, un lock con hashes SHA-256. FastAPI y su cliente de prueba entran en el lock en el módulo de integración (M05) y se usan solo allí. Hypothesis y las herramientas de pruebas de mutación se mencionan, nunca se exigen.

Los cambios pasan por un ADR revisado, y las versiones anteriores se conservan.
