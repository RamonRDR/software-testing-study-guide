# Software Testing Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Estude. Entenda. Pratique.**

Um guia gratuito e independente de testes de software com Python e pytest, em inglês, português e espanhol. Você aprende a desenhar casos, escrever e depurar testes, isolar arquivos e bancos, usar dublês com cuidado e provar que a sua suíte encontra defeitos. A prática usa o Stockroom, um estoque fictício pequeno que roda na sua própria máquina.

**Estado:** em desenvolvimento. Todo o conteúdo dos módulos M00 a M11 está publicado. Os próximos passos são a identidade visual e a versão 1.0.0.

## Comece aqui

**M00 · Primeiros passos e ambiente** ([Respostas](../../modules/m00/answers/README.pt-BR.md))

1. [Por que testar software](../../modules/m00/why-test/README.pt-BR.md)
2. [Ambiente virtual e dependências fixadas](../../modules/m00/python-environment/README.pt-BR.md)
3. [O projeto Stockroom](../../modules/m00/the-stockroom-project/README.pt-BR.md)
4. [Seu primeiro teste](../../modules/m00/first-test/README.pt-BR.md)
5. [Ver um teste falhar](../../modules/m00/watching-a-test-fail/README.pt-BR.md)
6. [Arquivos de teste e estrutura do projeto](../../modules/m00/test-layout/README.pt-BR.md)
7. [O ciclo diário de testes](../../modules/m00/daily-test-loop/README.pt-BR.md)

**M01 · Fundamentos do pytest** ([Respostas](../../modules/m01/answers/README.pt-BR.md))

1. [assert e o relatório de falha](../../modules/m01/assert-and-introspection/README.pt-BR.md)
2. [Preparar, agir, verificar](../../modules/m01/arrange-act-assert/README.pt-BR.md)
3. [Nomes que explicam o comportamento](../../modules/m01/test-names/README.pt-BR.md)
4. [Escolher quais testes executar](../../modules/m01/selecting-tests/README.pt-BR.md)
5. [Testar exceções](../../modules/m01/testing-exceptions/README.pt-BR.md)
6. [Comparar números e coleções](../../modules/m01/comparing-values/README.pt-BR.md)
7. [Marcadores, skip e xfail](../../modules/m01/markers-skip-xfail/README.pt-BR.md)
8. [Ler relatórios e códigos de saída](../../modules/m01/reading-reports/README.pt-BR.md)

**M02 · Desenho de casos e casos negativos** ([Respostas](../../modules/m02/answers/README.pt-BR.md))

1. [Da regra aos casos de teste](../../modules/m02/from-rule-to-cases/README.pt-BR.md)
2. [Partições de equivalência](../../modules/m02/equivalence-partitions/README.pt-BR.md)
3. [Valores-limite](../../modules/m02/boundary-values/README.pt-BR.md)
4. [Testes parametrizados](../../modules/m02/parametrization/README.pt-BR.md)
5. [Tabelas de decisão](../../modules/m02/decision-tables/README.pt-BR.md)
6. [Entradas inválidas e casos negativos](../../modules/m02/negative-cases/README.pt-BR.md)
7. [Estado depois de uma falha](../../modules/m02/state-after-failure/README.pt-BR.md)
8. [Invariantes e raciocínio por propriedades](../../modules/m02/invariants-and-properties/README.pt-BR.md)

**M03 · Fixtures e dados de teste** ([Respostas](../../modules/m03/answers/README.pt-BR.md))

1. [Sua primeira fixture](../../modules/m03/first-fixture/README.pt-BR.md)
2. [Preparação e limpeza com yield](../../modules/m03/setup-and-cleanup/README.pt-BR.md)
3. [Escopo de fixtures](../../modules/m03/fixture-scope/README.pt-BR.md)
4. [Compartilhar fixtures com conftest.py](../../modules/m03/conftest/README.pt-BR.md)
5. [Arquivos temporários com tmp_path](../../modules/m03/tmp-path/README.pt-BR.md)
6. [Fábricas de dados](../../modules/m03/data-factories/README.pt-BR.md)
7. [Fixtures parametrizadas](../../modules/m03/parametrized-fixtures/README.pt-BR.md)
8. [Isolamento e ordem dos testes](../../modules/m03/isolation-and-order/README.pt-BR.md)

**M04 · Dublês e mocks** ([Respostas](../../modules/m04/answers/README.pt-BR.md))

1. [Tipos de dublês](../../modules/m04/kinds-of-doubles/README.pt-BR.md)
2. [Dependências como parâmetros](../../modules/m04/dependencies-as-parameters/README.pt-BR.md)
3. [Fakes escritos à mão](../../modules/m04/hand-written-fakes/README.pt-BR.md)
4. [Substituir valores com monkeypatch](../../modules/m04/monkeypatch/README.pt-BR.md)
5. [Objetos mock e verificação de chamadas](../../modules/m04/mock-objects/README.pt-BR.md)
6. [Onde aplicar o patch e autospec](../../modules/m04/where-to-patch/README.pt-BR.md)
7. [Controlar tempo e aleatoriedade](../../modules/m04/controlling-time/README.pt-BR.md)
8. [Quando há mocks demais](../../modules/m04/too-many-mocks/README.pt-BR.md)

**M05 · Testes de integração** ([Respostas](../../modules/m05/answers/README.pt-BR.md))

1. [Escolher o nível do teste](../../modules/m05/choosing-the-level/README.pt-BR.md)
2. [Arquivos e importação de CSV](../../modules/m05/files-and-csv/README.pt-BR.md)
3. [Um banco SQLite isolado](../../modules/m05/sqlite-isolation/README.pt-BR.md)
4. [Transações e restrições](../../modules/m05/transactions-and-constraints/README.pt-BR.md)
5. [Testar uma linha de comando](../../modules/m05/command-line-tests/README.pt-BR.md)
6. [Testar uma API pequena](../../modules/m05/api-tests/README.pt-BR.md)
7. [Contratos entre camadas](../../modules/m05/contract-between-layers/README.pt-BR.md)
8. [Testes de integração rápidos e confiáveis](../../modules/m05/reliable-integration/README.pt-BR.md)

**M06 · Debugging e regressão** ([Respostas](../../modules/m06/answers/README.pt-BR.md))

1. [Ler um traceback](../../modules/m06/reading-tracebacks/README.pt-BR.md)
2. [Depurar com pdb](../../modules/m06/debugging-with-pdb/README.pt-BR.md)
3. [Logs e saída capturada](../../modules/m06/logs-and-captured-output/README.pt-BR.md)
4. [Reproduzir um defeito](../../modules/m06/reproducing-a-defect/README.pt-BR.md)
5. [Reduzir o caso que falha](../../modules/m06/reducing-the-case/README.pt-BR.md)
6. [Testes de regressão](../../modules/m06/regression-tests/README.pt-BR.md)
7. [Encontrar o commit com git bisect](../../modules/m06/bisecting-history/README.pt-BR.md)

**M07 · Cobertura e qualidade da suíte** ([Respostas](../../modules/m07/answers/README.pt-BR.md))

1. [Cobertura de linhas e desvios](../../modules/m07/line-and-branch-coverage/README.pt-BR.md)
2. [O que a cobertura não prova](../../modules/m07/what-coverage-misses/README.pt-BR.md)
3. [Avaliar a suíte com defeitos plantados](../../modules/m07/planted-defects/README.pt-BR.md)
4. [Testes instáveis](../../modules/m07/flaky-tests/README.pt-BR.md)
5. [Testes que dependem da ordem](../../modules/m07/order-dependence/README.pt-BR.md)
6. [Suítes lentas](../../modules/m07/slow-suites/README.pt-BR.md)
7. [Avaliar a saúde de uma suíte](../../modules/m07/suite-health/README.pt-BR.md)

**M08 · TDD, manutenção e estratégia** ([Respostas](../../modules/m08/answers/README.pt-BR.md))

1. [O ciclo do TDD](../../modules/m08/tdd-cycle/README.pt-BR.md)
2. [Refatorar com testes](../../modules/m08/refactoring-with-tests/README.pt-BR.md)
3. [Testar código legado](../../modules/m08/legacy-code/README.pt-BR.md)
4. [Uma estratégia de testes por risco](../../modules/m08/risk-based-strategy/README.pt-BR.md)
5. [Revisar testes](../../modules/m08/reviewing-tests/README.pt-BR.md)
6. [A suíte no CI](../../modules/m08/suite-in-ci/README.pt-BR.md)
7. [Manter e remover testes](../../modules/m08/test-maintenance/README.pt-BR.md)

**M09 · Projetos práticos**

1. [Stock Rules Suite](../../projects/stock-rules-suite/README.pt-BR.md)
2. [Validation & Negative Cases](../../projects/validation-negative-cases/README.pt-BR.md)
3. [Tested CSV Importer](../../projects/tested-csv-importer/README.pt-BR.md)
4. [Isolated SQLite Persistence](../../projects/isolated-sqlite-persistence/README.pt-BR.md)
5. [Restock Alerts with Test Doubles](../../projects/restock-alerts-doubles/README.pt-BR.md)
6. [Defect Hunt & Regression](../../projects/defect-hunt-regression/README.pt-BR.md)
7. [Flaky Suite Rescue](../../projects/flaky-suite-rescue/README.pt-BR.md)
8. [Risk-Based Suite Review](../../projects/risk-based-suite-review/README.pt-BR.md)

**M10 · Referência de testes**

1. [Opções de linha de comando](../../reference/command-line-options/README.pt-BR.md)
2. [Opções de configuração](../../reference/configuration-options/README.pt-BR.md)
3. [Asserções e exceções](../../reference/assertions-and-exceptions/README.pt-BR.md)
4. [Marcadores nativos](../../reference/built-in-markers/README.pt-BR.md)
5. [Opções de parametrização](../../reference/parametrization-options/README.pt-BR.md)
6. [Opções de fixtures](../../reference/fixture-options/README.pt-BR.md)
7. [Fixtures nativas](../../reference/built-in-fixtures/README.pt-BR.md)
8. [Objetos mock e verificações](../../reference/mock-objects-and-checks/README.pt-BR.md)
9. [Ferramentas de patch](../../reference/patching-tools/README.pt-BR.md)
10. [Padrões de integração](../../reference/integration-patterns/README.pt-BR.md)
11. [Ferramentas de depuração](../../reference/debugging-tools/README.pt-BR.md)
12. [Opções de cobertura](../../reference/coverage-options/README.pt-BR.md)

**M11 · Prática e entrevistas técnicas**

1. [Quiz Junior](../../quizzes/junior/README.pt-BR.md)
2. [Quiz Mid-level](../../quizzes/mid/README.pt-BR.md)
3. [Quiz Senior](../../quizzes/senior/README.pt-BR.md)
4. [Desafios](../../challenges/README.pt-BR.md)
5. [Perguntas de entrevista técnica](../../interviews/questions/README.pt-BR.md)
6. [Simulado de entrevista Junior](../../interviews/mocks/junior/README.pt-BR.md)
7. [Simulado de entrevista Mid-level](../../interviews/mocks/mid/README.pt-BR.md)
8. [Simulado de entrevista Senior](../../interviews/mocks/senior/README.pt-BR.md)

Cada aula termina com uma atividade, e as respostas ficam em um arquivo separado para cada módulo. Você precisa de funções, exceções e classes simples em Python e, para o M05, também de SQL e HTTP básicos. Antes de executar os exemplos, [prepare o ambiente](../../modules/m00/python-environment/README.pt-BR.md).

## Mais sobre o guia

- [Roadmap](../roadmap.pt-BR.md)
- [Entrega para o Learning Hub](../learning-hub/handoff.pt-BR.md)
- [Especificação](../specs/project-foundation/specification.pt-BR.md)
- [O que os outros guias já ensinam](../specs/project-foundation/overlap-map.pt-BR.md)
- [Como contribuir](CONTRIBUTING.pt-BR.md)
- [Licença MIT](../../LICENSE)
