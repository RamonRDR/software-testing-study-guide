# Software Testing Study Guide

[English](README.md) · [Português](docs/localized/README.pt-BR.md) · [Español](docs/localized/README.es.md)

<div align="center">

### Study. Understand. Practice.

<img src="docs/assets/learning-hub/banner.png" alt="Ramon Rodriguez Learning Hub, Software Testing Study Guide. Red bug inside cyan code braces and hexagon, with an open book. Study. Understand. Practice." width="100%" />

<p align="center"><strong>Choose your language</strong><br/><sub>Available in 3 languages</sub></p>
<p align="center">
  <a href="README.md"><img src="docs/assets/language-badges/language-en-v2.svg" alt="English (EN)" width="207" height="34" /></a>
  <a href="docs/localized/README.pt-BR.md"><img src="docs/assets/language-badges/language-pt-br-v2.svg" alt="Português do Brasil (PT-BR)" width="207" height="34" /></a>
  <a href="docs/localized/README.es.md"><img src="docs/assets/language-badges/language-es-v2.svg" alt="Español (ES)" width="207" height="34" /></a>
</p>

<!-- learning-hub:start -->
<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>Study. Understand. Practice.</sub></p>
<p align="center">
  <a href="https://github.com/RamonRDR/learning-hub/blob/main/README.md"><img src="docs/assets/learning-hub/badge-en.svg" alt="Explore Learning Hub" width="207" height="34" /></a>
</p>
<p align="center">
  <a href="https://github.com/RamonRDR/python-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-python-en.svg" alt="Study Python" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/git-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-git-en.svg" alt="Study Git" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-sql-en.svg" alt="Study SQL" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-terminal-en.svg" alt="Study Terminal" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-http-api-en.svg" alt="Study HTTP &amp; API" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/blob/main/README.md"><img src="docs/assets/learning-hub/study-fastapi-en.svg" alt="Study FastAPI" width="207" height="34" /></a>
  <a href="README.md" title="Current guide"><img src="docs/assets/learning-hub/study-software-testing-en.svg" alt="Study Software Testing (Current guide)" width="207" height="34" /></a>
  <br/><sub>Current guide: Software Testing</sub>
</p>
<p align="center">
  <a href="docs/specs/project-foundation/overlap-map.md">What the other guides already teach about testing</a>
</p>
<!-- learning-hub:end -->

<p align="center"><sub>Created and maintained by Ramon Rodriguez</sub></p>
<p align="center">
  <a href="https://www.linkedin.com/in/ramon-e-rodriguez/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2" /></a>
  <a href="https://ramonrodriguez.com.br/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-334155" /></a>
  <a href="https://rdrlabs.com.br/"><img alt="RDR Labs" src="https://img.shields.io/badge/RDR%20Labs-0F766E" /></a>
  <a href="https://github.com/RamonRDR"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-24292F" /></a>
</p>

<hr />

<!-- technical-badges:start -->
<p align="center"><strong>Technology &amp; Continuous Integration</strong></p>
<p align="center">
  <a href="requirements/runtime.txt"><img alt="pytest 9.2.0" src="https://img.shields.io/badge/pytest-9.2.0-BE123C" /></a>
  <a href=".github/workflows/quality.yml"><img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB" /></a>
  <a href="docs/adr/0010-platform-compatibility.md"><img alt="Platforms Ubuntu · Windows" src="https://img.shields.io/badge/Platforms-Ubuntu%20%C2%B7%20Windows-334155" /></a>
  <a href="LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/workflows/quality.yml"><img alt="GitHub Actions Quality" src="https://github.com/RamonRDR/software-testing-study-guide/actions/workflows/quality.yml/badge.svg?branch=main" /></a>
</p>

<hr />

<p align="center"><strong>Tools &amp; Dependencies</strong></p>
<p align="center">
  <a href="requirements/runtime.txt"><img alt="pytest-cov 7.1.0" src="https://img.shields.io/badge/pytest--cov-7.1.0-176B87" /></a>
  <a href="requirements/runtime.txt"><img alt="FastAPI in M05 0.168.4" src="https://img.shields.io/badge/FastAPI%20in%20M05-0.168.4-176B87" /></a>
  <a href="requirements/runtime.txt"><img alt="Dependencies exact versions and hashes" src="https://img.shields.io/badge/Dependencies-exact%20versions%20and%20hashes-176B87" /></a>
</p>

<hr />

<p align="center"><strong>Testing &amp; Execution</strong></p>
<p align="center">
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381"><img alt="Repository tests 89 PASS" src="https://img.shields.io/badge/Repository%20tests-89%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381"><img alt="Runtime tests 29 PASS" src="https://img.shields.io/badge/Runtime%20tests-29%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381"><img alt="Stockroom suite 145 PASS" src="https://img.shields.io/badge/Stockroom%20suite-145%20PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Documentation &amp; Repository Integrity</strong></p>
<p align="center">
  <a href="docs/curriculum.md"><img alt="Documentation EN · PT-BR · ES" src="https://img.shields.io/badge/Documentation-EN%20%C2%B7%20PT--BR%20%C2%B7%20ES-176B87" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381"><img alt="Curriculum PASS" src="https://img.shields.io/badge/Curriculum-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381"><img alt="Integration contract PASS" src="https://img.shields.io/badge/Integration%20contract-PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Engineering &amp; Development</strong></p>
<p align="center">
  <a href="projects/stock-rules-suite/README.md"><img alt="Practical projects 8" src="https://img.shields.io/badge/Practical%20projects-8-BE123C" /></a>
  <a href="reference/command-line-options/README.md"><img alt="Reference entries 100" src="https://img.shields.io/badge/Reference%20entries-100-BE123C" /></a>
  <a href="docs/specs/project-foundation/specification.md"><img alt="SDD Specifications" src="https://img.shields.io/badge/SDD-Specifications-BE123C" /></a>
</p>

<sub>Verified snapshot: <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381">GitHub Actions run 51609142381</a>, main 45f38f7, tree 38fa326b, 2026-12-24 UTC. The numbers are from that run, not live. Ubuntu and Windows run the same tests, and the three suites are different: do not add them.</sub>
<!-- technical-badges:end -->

</div>

A free, independent guide to software testing with Python and pytest, in English, Portuguese and Spanish. You learn to design cases, write and debug tests, isolate files and databases, use test doubles with care, and prove that your suite finds defects. Practice uses Stockroom, a small fictional inventory that runs on your own machine.

**Status:** all the content is published, and version 1.0.0 comes next.

## How to study

Start with M00 and follow the order of the table below. The [full curriculum](docs/curriculum.md) lists every entry. Read the lesson, run its examples, do the activity in the `start` folder, and only then open the answers of the module. In most exercises, a [checker](stockroom/practice/check.py) plants known defects in a copy of the code: your suite must pass on the correct code and fail on each defect.

After the lessons, use M09 for the projects, M10 to look things up, and M11 for quizzes, challenges and mock interviews.

## Prerequisites

You need functions, exceptions and simple classes in Python, and for M05 also basic SQL and HTTP. To run the examples, you need Git and Python 3.12: M00 shows how to [prepare the environment](modules/m00/python-environment/README.md) with the exact versions of the libraries. Everything runs on your own machine, with fictional data. No paid service, account or internet access is needed after the installation.

## Learning roadmap

<table align="center">
<thead><tr><th scope="col">ID</th><th scope="col">Module</th><th scope="col">First entry</th><th scope="col">Entries</th></tr></thead>
<tbody>
  <tr><td>M00</td><td>Getting Started &amp; Environment</td><td><a href="modules/m00/why-test/README.md">Why Test Software</a></td><td align="right">7</td></tr>
  <tr><td>M01</td><td>pytest Fundamentals</td><td><a href="modules/m01/assert-and-introspection/README.md">assert and Its Failure Report</a></td><td align="right">8</td></tr>
  <tr><td>M02</td><td>Test Case Design &amp; Negative Cases</td><td><a href="modules/m02/from-rule-to-cases/README.md">From a Rule to Test Cases</a></td><td align="right">8</td></tr>
  <tr><td>M03</td><td>Fixtures &amp; Test Data</td><td><a href="modules/m03/first-fixture/README.md">Your First Fixture</a></td><td align="right">8</td></tr>
  <tr><td>M04</td><td>Test Doubles &amp; Mocks</td><td><a href="modules/m04/kinds-of-doubles/README.md">Kinds of Test Doubles</a></td><td align="right">8</td></tr>
  <tr><td>M05</td><td>Integration Tests</td><td><a href="modules/m05/choosing-the-level/README.md">Choosing the Test Level</a></td><td align="right">8</td></tr>
  <tr><td>M06</td><td>Debugging &amp; Regression</td><td><a href="modules/m06/reading-tracebacks/README.md">Reading a Traceback</a></td><td align="right">7</td></tr>
  <tr><td>M07</td><td>Coverage &amp; Suite Quality</td><td><a href="modules/m07/line-and-branch-coverage/README.md">Line and Branch Coverage</a></td><td align="right">7</td></tr>
  <tr><td>M08</td><td>TDD, Maintenance &amp; Strategy</td><td><a href="modules/m08/tdd-cycle/README.md">The TDD Cycle</a></td><td align="right">7</td></tr>
  <tr><td>M09</td><td>Practical Projects</td><td><a href="projects/stock-rules-suite/README.md">Stock Rules Suite</a></td><td align="right">8</td></tr>
  <tr><td>M10</td><td>Testing Reference</td><td><a href="reference/command-line-options/README.md">Command-Line Options</a></td><td align="right">12</td></tr>
  <tr><td>M11</td><td>Practice &amp; Technical Interviews</td><td><a href="quizzes/junior/README.md">Junior Quiz</a></td><td align="right">8</td></tr>
</tbody>
</table>

Modules: 12 · Entries: 96 · Projects: 8 · Quizzes: 36 · Challenges: 12 · Interview questions: 24 · Mock interviews: 3

## Practice and interviews

- **Projects:** [Stock Rules Suite](projects/stock-rules-suite/README.md) is the first of eight, each with a rubric and a separate solution.
- **Quizzes:** [Junior](quizzes/junior/README.md) · [Mid-level](quizzes/mid/README.md) · [Senior](quizzes/senior/README.md)
- **Challenges:** [twelve suites to write](challenges/README.md), checked with planted defects.
- **Interviews:** [technical questions](interviews/questions/README.md) and mock interviews: [Junior](interviews/mocks/junior/README.md) · [Mid-level](interviews/mocks/mid/README.md) · [Senior](interviews/mocks/senior/README.md)

The levels are study goals, not a promise of a job or a certification.

## Visual identity

The [V1 visual identity](docs/assets/learning-hub/README.md) has the bug mark, the credits and the downloads.

## More about the guide

- [Roadmap](docs/roadmap.md)
- [Handoff to Learning Hub](docs/learning-hub/handoff.md)
- [Specification](docs/specs/project-foundation/specification.md)
- [What the other guides already teach](docs/specs/project-foundation/overlap-map.md)
- [Contributing](CONTRIBUTING.md)
- [MIT License](LICENSE)

Ramon Rodriguez maintains this independent project. It is not affiliated with the authors of pytest, Python or the other tools, and they do not endorse it.
