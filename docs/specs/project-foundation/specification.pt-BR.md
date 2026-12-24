# Especificação

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Meta: v1.0.0, ID do guia `software-testing-study-guide`, público sob a licença MIT. Ao concluir o guia, o aluno projeta, escreve, depura e mantém testes em Python com pytest e mostra que a suíte encontra defeitos.

## Escopo

- **Incluído:** pytest, desenho de casos, fixtures, dublês, integração com arquivos, SQLite, linha de comando e uma API pequena, debugging, regressão, cobertura, testes instáveis, TDD, código legado e estratégia.
- **Fora:** testes de navegador, celular, carga e segurança ofensiva, PostgreSQL ou Docker obrigatórios, montagem de pipeline, outras linguagens e APIs de terceiros.

## Pré-requisitos

- **Necessário:** funções, módulos, exceções, classes simples e ambientes virtuais em Python; executar comandos em um terminal.
- **Para o M05:** noções de SQL e HTTP.
- **Recomendado:** noções de Git e FastAPI.

## Metas por senioridade

São metas de estudo, sem promessa de cargo ou certificação.

- **Junior:** escreve testes claros, cobre limites e erros, usa fixtures simples, lê uma falha e escreve um teste de regressão.
- **Mid-level:** escolhe o nível do teste, isola bancos e arquivos, usa dublês sem excesso, lê a cobertura e corrige testes instáveis.
- **Senior:** define uma estratégia por risco, revisa suítes, testa código legado, equilibra custo e confiança e explica o que a suíte não cobre.

## Currículo planejado

| ID | Módulo | Entradas |
|---|---|---:|
| M00 | Primeiros passos e ambiente | 7 |
| M01 | Fundamentos do pytest | 8 |
| M02 | Desenho de casos e casos negativos | 8 |
| M03 | Fixtures e dados de teste | 8 |
| M04 | Dublês e mocks | 8 |
| M05 | Testes de integração | 8 |
| M06 | Debugging e regressão | 7 |
| M07 | Cobertura e qualidade da suíte | 7 |
| M08 | TDD, manutenção e estratégia | 7 |
| M09 | Projetos práticos | 8 |
| M10 | Referência de testes | 12 |
| M11 | Prática e entrevistas técnicas | 8 |

Total: 96 entradas planejadas (68 aulas, 8 projetos, 12 categorias de referência, 8 capítulos de avaliação). Os módulos M00 a M08 e M10 estão publicados (68 aulas e 12 categorias de referência).

## Projetos

- Junior: Stock Rules Suite. Escrever a suíte de testes das regras de estoque e encontrar todos os defeitos plantados.
- Junior: Validation & Negative Cases. Cobrir a validação de produtos com partições, limites e casos negativos.
- Junior: Tested CSV Importer. Testar e completar um importador de CSV que informa cada linha recusada.
- Mid-level: Isolated SQLite Persistence. Testar a persistência em SQLite com banco isolado, restrições e rollback.
- Mid-level: Restock Alerts with Test Doubles. Testar o serviço de avisos de reposição com dublês e sem excesso de mocks.
- Mid-level: Defect Hunt & Regression. Reproduzir, reduzir e corrigir defeitos relatados, cada um com um teste de regressão.
- Senior: Flaky Suite Rescue. Tornar uma suíte instável repetível em qualquer ordem e explicar cada causa.
- Senior: Risk-Based Suite Review. Revisar uma suíte e defender uma estratégia de testes baseada em risco e custo.

Perfil Standard: 36 quizzes (12/12/12), 12 desafios (4/4/4), 24 perguntas técnicas (8/8/8), 8 projetos (3/3/2) e 3 simulados de entrevista (1/1/1; 30/45/60 minutos), na ordem Junior/Mid-level/Senior. São 75 registros de avaliação mais 8 projetos. Idiomas não multiplicam as contagens, e a dificuldade é registrada separadamente da senioridade recomendada.
