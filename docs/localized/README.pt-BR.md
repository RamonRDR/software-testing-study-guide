# Software Testing Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

<div align="center">

### Estude. Entenda. Pratique.

<img src="../assets/learning-hub/banner.png" alt="Ramon Rodriguez Learning Hub, Software Testing Study Guide. Inseto vermelho dentro de chaves de código e hexágono ciano, com um livro aberto. Estude. Entenda. Pratique." width="100%" />

<p align="center"><strong>Escolha seu idioma</strong><br/><sub>Disponível em 3 idiomas</sub></p>
<p align="center">
  <a href="../../README.md"><img src="../assets/language-badges/language-en-v2.svg" alt="English (EN)" width="207" height="34" /></a>
  <a href="README.pt-BR.md"><img src="../assets/language-badges/language-pt-br-v2.svg" alt="Português do Brasil (PT-BR)" width="207" height="34" /></a>
  <a href="README.es.md"><img src="../assets/language-badges/language-es-v2.svg" alt="Español (ES)" width="207" height="34" /></a>
</p>

<!-- learning-hub:start -->
<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>Estude. Entenda. Pratique.</sub></p>
<p align="center">
  <a href="https://github.com/RamonRDR/learning-hub/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/badge-pt-br.svg" alt="Explore o Learning Hub" width="207" height="34" /></a>
</p>
<p align="center">
  <a href="https://github.com/RamonRDR/python-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-python-pt-br.svg" alt="Estude Python" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/git-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-git-pt-br.svg" alt="Estude Git" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-sql-pt-br.svg" alt="Estude SQL" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-terminal-pt-br.svg" alt="Estude Terminal" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-http-api-pt-br.svg" alt="Estude HTTP &amp; API" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-fastapi-pt-br.svg" alt="Estude FastAPI" width="207" height="34" /></a>
  <a href="README.pt-BR.md" title="Guia atual"><img src="../assets/learning-hub/study-software-testing-pt-br.svg" alt="Estude Software Testing (Guia atual)" width="207" height="34" /></a>
  <br/><sub>Guia atual: Software Testing</sub>
</p>
<p align="center">
  <a href="../specs/project-foundation/overlap-map.pt-BR.md">O que os outros guias já ensinam sobre testes</a>
</p>
<!-- learning-hub:end -->

<p align="center"><sub>Criado e mantido por Ramon Rodriguez</sub></p>
<p align="center">
  <a href="https://www.linkedin.com/in/ramon-e-rodriguez/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2" /></a>
  <a href="https://ramonrodriguez.com.br/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-334155" /></a>
  <a href="https://rdrlabs.com.br/"><img alt="RDR Labs" src="https://img.shields.io/badge/RDR%20Labs-0F766E" /></a>
  <a href="https://github.com/RamonRDR"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-24292F" /></a>
</p>

<hr />

<!-- technical-badges:start -->
<p align="center"><strong>Tecnologia e integração contínua</strong></p>
<p align="center">
  <a href="../../requirements/runtime.txt"><img alt="pytest 9.2.0" src="https://img.shields.io/badge/pytest-9.2.0-BE123C" /></a>
  <a href="../../.github/workflows/quality.yml"><img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB" /></a>
  <a href="../adr/0010-platform-compatibility.pt-BR.md"><img alt="Platforms Ubuntu · Windows" src="https://img.shields.io/badge/Platforms-Ubuntu%20%C2%B7%20Windows-334155" /></a>
  <a href="../../LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/workflows/quality.yml"><img alt="GitHub Actions Quality" src="https://github.com/RamonRDR/software-testing-study-guide/actions/workflows/quality.yml/badge.svg?branch=main" /></a>
</p>

<hr />

<p align="center"><strong>Ferramentas e dependências</strong></p>
<p align="center">
  <a href="../../requirements/runtime.txt"><img alt="pytest-cov 7.1.0" src="https://img.shields.io/badge/pytest--cov-7.1.0-176B87" /></a>
  <a href="../../requirements/runtime.txt"><img alt="FastAPI in M05 0.168.4" src="https://img.shields.io/badge/FastAPI%20in%20M05-0.168.4-176B87" /></a>
  <a href="../../requirements/runtime.txt"><img alt="Dependencies exact versions and hashes" src="https://img.shields.io/badge/Dependencies-exact%20versions%20and%20hashes-176B87" /></a>
</p>

<hr />

<p align="center"><strong>Testes e execução</strong></p>
<p align="center">
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381"><img alt="Repository tests 89 PASS" src="https://img.shields.io/badge/Repository%20tests-89%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381"><img alt="Runtime tests 29 PASS" src="https://img.shields.io/badge/Runtime%20tests-29%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381"><img alt="Stockroom suite 145 PASS" src="https://img.shields.io/badge/Stockroom%20suite-145%20PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Documentação e integridade do repositório</strong></p>
<p align="center">
  <a href="../curriculum.pt-BR.md"><img alt="Documentation EN · PT-BR · ES" src="https://img.shields.io/badge/Documentation-EN%20%C2%B7%20PT--BR%20%C2%B7%20ES-176B87" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381"><img alt="Curriculum PASS" src="https://img.shields.io/badge/Curriculum-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381"><img alt="Integration contract PASS" src="https://img.shields.io/badge/Integration%20contract-PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Engenharia e desenvolvimento</strong></p>
<p align="center">
  <a href="../../projects/stock-rules-suite/README.pt-BR.md"><img alt="Practical projects 8" src="https://img.shields.io/badge/Practical%20projects-8-BE123C" /></a>
  <a href="../../reference/command-line-options/README.pt-BR.md"><img alt="Reference entries 100" src="https://img.shields.io/badge/Reference%20entries-100-BE123C" /></a>
  <a href="../specs/project-foundation/specification.pt-BR.md"><img alt="SDD Specifications" src="https://img.shields.io/badge/SDD-Specifications-BE123C" /></a>
</p>

<sub>Registro verificado: <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381">GitHub Actions run 51609142381</a>, main 45f38f7, árvore 38fa326b, 24/12/2026 UTC. Os números são dessa execução, não ao vivo. Ubuntu e Windows executam os mesmos testes, e as três suítes são diferentes: não some os números.</sub>
<!-- technical-badges:end -->

</div>

Um guia gratuito e independente de testes de software com Python e pytest, em inglês, português e espanhol. Você aprende a desenhar casos, escrever e depurar testes, isolar arquivos e bancos, usar dublês com cuidado e provar que a sua suíte encontra defeitos. A prática usa o Stockroom, um estoque fictício pequeno que roda na sua própria máquina.

**Estado:** todo o conteúdo está publicado, e a próxima etapa é a versão 1.0.0.

## Como estudar

Comece pelo M00 e siga a ordem da tabela abaixo. O [currículo completo](../curriculum.pt-BR.md) lista todas as entradas. Leia a aula, execute os exemplos, faça a atividade na pasta `start` e só depois abra as respostas do módulo. Na maioria dos exercícios, um [verificador](../../stockroom/practice/check.py) planta defeitos conhecidos em uma cópia do código: a sua suíte precisa passar no código certo e falhar em cada defeito.

Depois das aulas, use o M09 para os projetos, o M10 para consulta e o M11 para quizzes, desafios e simulados de entrevista.

## Pré-requisitos

Você precisa de funções, exceções e classes simples em Python e, para o M05, também de SQL e HTTP básicos. Para executar os exemplos, você precisa de Git e Python 3.12: o M00 mostra como [preparar o ambiente](../../modules/m00/python-environment/README.pt-BR.md) com as versões exatas das bibliotecas. Tudo roda na sua própria máquina, com dados fictícios. Depois da instalação, não é preciso serviço pago, conta nem internet.

## Trilha de estudo

<table align="center">
<thead><tr><th scope="col">ID</th><th scope="col">Módulo</th><th scope="col">Primeira entrada</th><th scope="col">Entradas</th></tr></thead>
<tbody>
  <tr><td>M00</td><td>Primeiros passos e ambiente</td><td><a href="../../modules/m00/why-test/README.pt-BR.md">Por que testar software</a></td><td align="right">7</td></tr>
  <tr><td>M01</td><td>Fundamentos do pytest</td><td><a href="../../modules/m01/assert-and-introspection/README.pt-BR.md">assert e o relatório de falha</a></td><td align="right">8</td></tr>
  <tr><td>M02</td><td>Desenho de casos e casos negativos</td><td><a href="../../modules/m02/from-rule-to-cases/README.pt-BR.md">Da regra aos casos de teste</a></td><td align="right">8</td></tr>
  <tr><td>M03</td><td>Fixtures e dados de teste</td><td><a href="../../modules/m03/first-fixture/README.pt-BR.md">Sua primeira fixture</a></td><td align="right">8</td></tr>
  <tr><td>M04</td><td>Dublês e mocks</td><td><a href="../../modules/m04/kinds-of-doubles/README.pt-BR.md">Tipos de dublês</a></td><td align="right">8</td></tr>
  <tr><td>M05</td><td>Testes de integração</td><td><a href="../../modules/m05/choosing-the-level/README.pt-BR.md">Escolher o nível do teste</a></td><td align="right">8</td></tr>
  <tr><td>M06</td><td>Debugging e regressão</td><td><a href="../../modules/m06/reading-tracebacks/README.pt-BR.md">Ler um traceback</a></td><td align="right">7</td></tr>
  <tr><td>M07</td><td>Cobertura e qualidade da suíte</td><td><a href="../../modules/m07/line-and-branch-coverage/README.pt-BR.md">Cobertura de linhas e desvios</a></td><td align="right">7</td></tr>
  <tr><td>M08</td><td>TDD, manutenção e estratégia</td><td><a href="../../modules/m08/tdd-cycle/README.pt-BR.md">O ciclo do TDD</a></td><td align="right">7</td></tr>
  <tr><td>M09</td><td>Projetos práticos</td><td><a href="../../projects/stock-rules-suite/README.pt-BR.md">Stock Rules Suite</a></td><td align="right">8</td></tr>
  <tr><td>M10</td><td>Referência de testes</td><td><a href="../../reference/command-line-options/README.pt-BR.md">Opções de linha de comando</a></td><td align="right">12</td></tr>
  <tr><td>M11</td><td>Prática e entrevistas técnicas</td><td><a href="../../quizzes/junior/README.pt-BR.md">Quiz Junior</a></td><td align="right">8</td></tr>
</tbody>
</table>

Módulos: 12 · Entradas: 96 · Projetos: 8 · Quizzes: 36 · Desafios: 12 · Perguntas técnicas: 24 · Simulados: 3

## Prática e entrevistas

- **Projetos:** [Stock Rules Suite](../../projects/stock-rules-suite/README.pt-BR.md) é o primeiro de oito, cada um com rubrica e solução separada.
- **Quizzes:** [Junior](../../quizzes/junior/README.pt-BR.md) · [Mid-level](../../quizzes/mid/README.pt-BR.md) · [Senior](../../quizzes/senior/README.pt-BR.md)
- **Desafios:** [doze suítes para escrever](../../challenges/README.pt-BR.md), conferidas com defeitos plantados.
- **Entrevistas:** [perguntas técnicas](../../interviews/questions/README.pt-BR.md) e simulados: [Junior](../../interviews/mocks/junior/README.pt-BR.md) · [Mid-level](../../interviews/mocks/mid/README.pt-BR.md) · [Senior](../../interviews/mocks/senior/README.pt-BR.md)

Os níveis são metas de estudo, sem promessa de emprego nem de certificação.

## Identidade visual

A [identidade visual V1](../assets/learning-hub/README.pt-BR.md) tem a marca do inseto, os créditos e os arquivos para baixar.

## Mais sobre o guia

- [Roadmap](../roadmap.pt-BR.md)
- [Entrega para o Learning Hub](../learning-hub/handoff.pt-BR.md)
- [Especificação](../specs/project-foundation/specification.pt-BR.md)
- [O que os outros guias já ensinam](../specs/project-foundation/overlap-map.pt-BR.md)
- [Como contribuir](CONTRIBUTING.pt-BR.md)
- [Licença MIT](../../LICENSE)

Ramon Rodriguez mantém este projeto independente. Ele não é afiliado aos autores do pytest, do Python ou das outras ferramentas, nem endossado por eles.
