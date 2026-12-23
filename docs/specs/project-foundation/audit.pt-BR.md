# Auditoria

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Conferido localmente em 23/12/2026 com Python 3.12.3 no Linux:

- O validador da fundação, o validador do currículo e os testes unitários passam, só com a biblioteca padrão.
- A suíte do Stockroom passa com pytest 9.2.0 e pytest-cov 7.1.0 do lock com hashes, na ordem do arquivo e na ordem inversa, com cobertura total de desvios.
- O smoke acusa um defeito plantado nas regras, um teste que depende da ordem, um teste pulado e uma contagem errada.

Repositório conferido por leitura no mesmo dia: público, MIT, `main` em `b372891`, só squash, exclusão automática de branches mescladas, secret scanning e push protection ligados. O ruleset `main protection` (30372933) está ativo e sem bypass; exige PR, conversas resolvidas e histórico linear, e bloqueia exclusão e force push.

Este registro não verifica: Windows, os checks obrigatórios e o Codex Review. A evidência deles fica no PR.
