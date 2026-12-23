# Dependências e versões fixadas

[English](0003-dependency-policy.md) · [Português](0003-dependency-policy.pt-BR.md) · [Español](0003-dependency-policy.es.md)

**Estado:** proposta no PR de fundação e aceita só com o squash autorizado.

Os validadores e os testes deles usam só a biblioteca padrão do Python. A prática usa pytest e pytest-cov, declarados com versões exatas em `requirements/runtime.in` e instalados só a partir de `requirements/runtime.txt`, um lock com hashes SHA-256. O FastAPI e seu cliente de teste entram no lock no módulo de integração (M05) e são usados só nele. Hypothesis e ferramentas de teste de mutação são citadas, nunca exigidas.

Mudanças passam por um ADR revisado, e as versões anteriores são mantidas.
