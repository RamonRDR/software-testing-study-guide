# Mapa de sobreposição

[English](overlap-map.md) · [Português](overlap-map.pt-BR.md) · [Español](overlap-map.es.md)

Outros guias do Learning Hub já ensinam parte deste assunto. Este mapa define o que cada módulo acrescenta, para as aulas não os repetirem. Os links apontam para releases publicadas e são leitura opcional.

| Módulo | Já ensinado em | O que há lá | O que este guia acrescenta |
|---|---|---|---|
| M00, M01 | [Python: pytest](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/external-libraries/04-pytest/README.pt-BR.md) | Descoberta, asserções, exceções, marcadores, seleção e relatórios | Uma regra por vez, sempre vendo o teste falhar antes. Sem passeio por todas as opções |
| M02 | [Python: pytest](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/external-libraries/04-pytest/README.pt-BR.md) | Sintaxe da parametrização | Como escolher os casos: partições, limites, tabelas de decisão, casos negativos e invariantes |
| M03 | [Python: pytest](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/external-libraries/04-pytest/README.pt-BR.md), [FastAPI: fixtures](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.0.0/modules/m07/fixtures-and-factories/README.pt-BR.md) | Recursos de fixtures e fábricas para testes de API | Escolher escopo, limpeza e dados pelo isolamento que cada teste precisa |
| M04 | [Python: pytest](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/external-libraries/04-pytest/README.pt-BR.md), [FastAPI: overrides](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.0.0/modules/m07/dependency-overrides/README.pt-BR.md) | `monkeypatch`, um primeiro contato com mocks e overrides do FastAPI | Os tipos de dublês, fakes, `autospec` e quando um mock piora o teste |
| M05 | [FastAPI: TestClient](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.0.0/modules/m07/test-client/README.pt-BR.md), [FastAPI: database](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.0.0/modules/m07/database-tests/README.pt-BR.md), [SQL: transactions](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m07/transactions/README.pt-BR.md), [HTTP: contracts](https://github.com/RamonRDR/http-api-study-guide/blob/v1.0.0/modules/m07/contract-testing/README.pt-BR.md) | Testes de API e banco com FastAPI e SQLAlchemy, transações em SQL e contratos HTTP | Arquivos, `sqlite3` puro, linha de comando e uma aula curta de API. Sem autenticação nem SQLAlchemy |
| M06 | [Python: debugging](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/manual-programming-practices/01-manual-coding-and-debugging/README.pt-BR.md), [Git: bisect](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/advanced-git/01-bisect/README.pt-BR.md), [Terminal: logging](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.0.0/modules/m05/logging/README.pt-BR.md) | Debugging manual, comandos do `git bisect` e logs em scripts de shell | O caminho do relato do defeito ao teste de regressão. O `git bisect` aparece com um teste como verificação |
| M07 | [Python: pytest](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/external-libraries/04-pytest/README.pt-BR.md) | Notas curtas sobre cobertura, testes instáveis e ordem | Prática com cada problema, cobertura de desvios e defeitos plantados |
| M08 | [Python: TDD](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/manual-programming-practices/03-test-driven-development/README.pt-BR.md), [Git: TDD](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/professional-workflows/10-test-driven-development/README.pt-BR.md), [Git: CI](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/ci-cd/03-github-actions/README.pt-BR.md), [FastAPI: strategy](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.0.0/modules/m07/testing-strategy/README.pt-BR.md) | O ciclo do TDD, a montagem de pipelines e uma estratégia para APIs | Uma aula de TDD e, depois, código legado, risco, revisão e manutenção de testes. O CI é lido, não montado |

## Regras para autores

- Explique só o mínimo de que a aula precisa, com outras palavras e exemplos do Stockroom.
- Nunca copie texto, código ou exercícios de outro guia.
- Indique o outro guia como aprofundamento opcional, nunca como passo obrigatório.
- Se uma aula não tiver nada a acrescentar a este mapa, proponha uma mudança antes de escrevê-la.
