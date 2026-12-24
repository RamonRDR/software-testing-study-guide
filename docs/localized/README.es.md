# Software Testing Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

<div align="center">

### Estudia. Comprende. Practica.

<img src="../assets/learning-hub/banner.png" alt="Ramon Rodriguez Learning Hub, Software Testing Study Guide. Insecto rojo dentro de llaves de código y hexágono cian, con un libro abierto. Estudia. Comprende. Practica." width="100%" />

<p align="center"><strong>Elige tu idioma</strong><br/><sub>Disponible en 3 idiomas</sub></p>
<p align="center">
  <a href="../../README.md"><img src="../assets/language-badges/language-en-v2.svg" alt="English (EN)" width="207" height="34" /></a>
  <a href="README.pt-BR.md"><img src="../assets/language-badges/language-pt-br-v2.svg" alt="Português do Brasil (PT-BR)" width="207" height="34" /></a>
  <a href="README.es.md"><img src="../assets/language-badges/language-es-v2.svg" alt="Español (ES)" width="207" height="34" /></a>
</p>

<!-- learning-hub:start -->
<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>Estudia. Comprende. Practica.</sub></p>
<p align="center">
  <a href="https://github.com/RamonRDR/learning-hub/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/badge-es.svg" alt="Explora Learning Hub" width="207" height="34" /></a>
</p>
<p align="center">
  <a href="https://github.com/RamonRDR/python-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-python-es.svg" alt="Estudia Python" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/git-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-git-es.svg" alt="Estudia Git" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-sql-es.svg" alt="Estudia SQL" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-terminal-es.svg" alt="Estudia Terminal" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-http-api-es.svg" alt="Estudia HTTP &amp; API" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-fastapi-es.svg" alt="Estudia FastAPI" width="207" height="34" /></a>
  <a href="README.es.md" title="Guía actual"><img src="../assets/learning-hub/study-software-testing-es.svg" alt="Estudia Software Testing (Guía actual)" width="207" height="34" /></a>
  <br/><sub>Guía actual: Software Testing</sub>
</p>
<p align="center">
  <a href="../specs/project-foundation/overlap-map.es.md">Lo que ya enseñan las otras guías sobre pruebas</a>
</p>
<!-- learning-hub:end -->

<p align="center"><sub>Creado y mantenido por Ramon Rodriguez</sub></p>
<p align="center">
  <a href="https://www.linkedin.com/in/ramon-e-rodriguez/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2" /></a>
  <a href="https://ramonrodriguez.com.br/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-334155" /></a>
  <a href="https://rdrlabs.com.br/"><img alt="RDR Labs" src="https://img.shields.io/badge/RDR%20Labs-0F766E" /></a>
  <a href="https://github.com/RamonRDR"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-24292F" /></a>
</p>

<hr />

<!-- technical-badges:start -->
<p align="center"><strong>Tecnología e integración continua</strong></p>
<p align="center">
  <a href="../../requirements/runtime.txt"><img alt="pytest 9.2.0" src="https://img.shields.io/badge/pytest-9.2.0-BE123C" /></a>
  <a href="../../.github/workflows/quality.yml"><img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB" /></a>
  <a href="../adr/0010-platform-compatibility.es.md"><img alt="Platforms Ubuntu · Windows" src="https://img.shields.io/badge/Platforms-Ubuntu%20%C2%B7%20Windows-334155" /></a>
  <a href="../../LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/workflows/quality.yml"><img alt="GitHub Actions Quality" src="https://github.com/RamonRDR/software-testing-study-guide/actions/workflows/quality.yml/badge.svg?branch=main" /></a>
</p>

<hr />

<p align="center"><strong>Herramientas y dependencias</strong></p>
<p align="center">
  <a href="../../requirements/runtime.txt"><img alt="pytest-cov 7.1.0" src="https://img.shields.io/badge/pytest--cov-7.1.0-176B87" /></a>
  <a href="../../requirements/runtime.txt"><img alt="FastAPI in M05 0.168.4" src="https://img.shields.io/badge/FastAPI%20in%20M05-0.168.4-176B87" /></a>
  <a href="../../requirements/runtime.txt"><img alt="Dependencies exact versions and hashes" src="https://img.shields.io/badge/Dependencies-exact%20versions%20and%20hashes-176B87" /></a>
</p>

<hr />

<p align="center"><strong>Pruebas y ejecución</strong></p>
<p align="center">
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381"><img alt="Repository tests 89 PASS" src="https://img.shields.io/badge/Repository%20tests-89%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381"><img alt="Runtime tests 29 PASS" src="https://img.shields.io/badge/Runtime%20tests-29%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381"><img alt="Stockroom suite 145 PASS" src="https://img.shields.io/badge/Stockroom%20suite-145%20PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Documentación e integridad del repositorio</strong></p>
<p align="center">
  <a href="../curriculum.es.md"><img alt="Documentation EN · PT-BR · ES" src="https://img.shields.io/badge/Documentation-EN%20%C2%B7%20PT--BR%20%C2%B7%20ES-176B87" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381"><img alt="Curriculum PASS" src="https://img.shields.io/badge/Curriculum-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381"><img alt="Integration contract PASS" src="https://img.shields.io/badge/Integration%20contract-PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Ingeniería y desarrollo</strong></p>
<p align="center">
  <a href="../../projects/stock-rules-suite/README.es.md"><img alt="Practical projects 8" src="https://img.shields.io/badge/Practical%20projects-8-BE123C" /></a>
  <a href="../../reference/command-line-options/README.es.md"><img alt="Reference entries 100" src="https://img.shields.io/badge/Reference%20entries-100-BE123C" /></a>
  <a href="../specs/project-foundation/specification.es.md"><img alt="SDD Specifications" src="https://img.shields.io/badge/SDD-Specifications-BE123C" /></a>
</p>

<sub>Registro verificado: <a href="https://github.com/RamonRDR/software-testing-study-guide/actions/runs/51609142381">GitHub Actions run 51609142381</a>, main 45f38f7, árbol 38fa326b, 24/12/2026 UTC. Los números son de esa ejecución, no en vivo. Ubuntu y Windows ejecutan las mismas pruebas, y las tres suites son diferentes: no sumes los números.</sub>
<!-- technical-badges:end -->

</div>

Una guía gratuita e independiente de pruebas de software con Python y pytest, en inglés, portugués y español. Aprendes a diseñar casos, escribir y depurar pruebas, aislar archivos y bases de datos, usar dobles de prueba con cuidado y demostrar que tu suite encuentra defectos. La práctica usa Stockroom, un inventario ficticio pequeño que se ejecuta en tu propia máquina.

**Estado:** todo el contenido está publicado, y la próxima etapa es la versión 1.0.0.

## Cómo estudiar

Empieza por M00 y sigue el orden de la tabla de abajo. El [currículo completo](../curriculum.es.md) lista todas las entradas. Lee la lección, ejecuta los ejemplos, haz la actividad en la carpeta `start` y solo después abre las respuestas del módulo. En la mayoría de los ejercicios, un [verificador](../../stockroom/practice/check.py) planta defectos conocidos en una copia del código: tu suite debe pasar con el código correcto y fallar con cada defecto.

Después de las lecciones, usa M09 para los proyectos, M10 para consulta y M11 para quizzes, desafíos y simulacros de entrevista.

## Prerrequisitos

Necesitas funciones, excepciones y clases simples en Python y, para M05, también SQL y HTTP básicos. Para ejecutar los ejemplos, necesitas Git y Python 3.12: M00 muestra cómo [preparar el entorno](../../modules/m00/python-environment/README.es.md) con las versiones exactas de las bibliotecas. Todo se ejecuta en tu propia máquina, con datos ficticios. Después de la instalación, no hace falta ningún servicio de pago, cuenta ni internet.

## Ruta de estudio

<table align="center">
<thead><tr><th scope="col">ID</th><th scope="col">Módulo</th><th scope="col">Primera entrada</th><th scope="col">Entradas</th></tr></thead>
<tbody>
  <tr><td>M00</td><td>Primeros pasos y entorno</td><td><a href="../../modules/m00/why-test/README.es.md">Por qué probar software</a></td><td align="right">7</td></tr>
  <tr><td>M01</td><td>Fundamentos de pytest</td><td><a href="../../modules/m01/assert-and-introspection/README.es.md">assert y su informe de fallo</a></td><td align="right">8</td></tr>
  <tr><td>M02</td><td>Diseño de casos y casos negativos</td><td><a href="../../modules/m02/from-rule-to-cases/README.es.md">De la regla a los casos de prueba</a></td><td align="right">8</td></tr>
  <tr><td>M03</td><td>Fixtures y datos de prueba</td><td><a href="../../modules/m03/first-fixture/README.es.md">Tu primera fixture</a></td><td align="right">8</td></tr>
  <tr><td>M04</td><td>Dobles de prueba y mocks</td><td><a href="../../modules/m04/kinds-of-doubles/README.es.md">Tipos de dobles</a></td><td align="right">8</td></tr>
  <tr><td>M05</td><td>Pruebas de integración</td><td><a href="../../modules/m05/choosing-the-level/README.es.md">Elegir el nivel de la prueba</a></td><td align="right">8</td></tr>
  <tr><td>M06</td><td>Depuración y regresión</td><td><a href="../../modules/m06/reading-tracebacks/README.es.md">Leer un traceback</a></td><td align="right">7</td></tr>
  <tr><td>M07</td><td>Cobertura y calidad de la suite</td><td><a href="../../modules/m07/line-and-branch-coverage/README.es.md">Cobertura de líneas y ramas</a></td><td align="right">7</td></tr>
  <tr><td>M08</td><td>TDD, mantenimiento y estrategia</td><td><a href="../../modules/m08/tdd-cycle/README.es.md">El ciclo de TDD</a></td><td align="right">7</td></tr>
  <tr><td>M09</td><td>Proyectos prácticos</td><td><a href="../../projects/stock-rules-suite/README.es.md">Stock Rules Suite</a></td><td align="right">8</td></tr>
  <tr><td>M10</td><td>Referencia de pruebas</td><td><a href="../../reference/command-line-options/README.es.md">Opciones de línea de comandos</a></td><td align="right">12</td></tr>
  <tr><td>M11</td><td>Práctica y entrevistas técnicas</td><td><a href="../../quizzes/junior/README.es.md">Quiz Junior</a></td><td align="right">8</td></tr>
</tbody>
</table>

Módulos: 12 · Entradas: 96 · Proyectos: 8 · Quizzes: 36 · Desafíos: 12 · Preguntas técnicas: 24 · Simulacros: 3

## Práctica y entrevistas

- **Proyectos:** [Stock Rules Suite](../../projects/stock-rules-suite/README.es.md) es el primero de ocho, cada uno con rúbrica y solución separada.
- **Quizzes:** [Junior](../../quizzes/junior/README.es.md) · [Mid-level](../../quizzes/mid/README.es.md) · [Senior](../../quizzes/senior/README.es.md)
- **Desafíos:** [doce suites para escribir](../../challenges/README.es.md), comprobadas con defectos plantados.
- **Entrevistas:** [preguntas técnicas](../../interviews/questions/README.es.md) y simulacros: [Junior](../../interviews/mocks/junior/README.es.md) · [Mid-level](../../interviews/mocks/mid/README.es.md) · [Senior](../../interviews/mocks/senior/README.es.md)

Los niveles son metas de estudio, sin promesa de empleo ni de certificación.

## Identidad visual

La [identidad visual V1](../assets/learning-hub/README.es.md) tiene la marca del insecto, los créditos y los archivos para descargar.

## Más sobre la guía

- [Roadmap](../roadmap.es.md)
- [Entrega para Learning Hub](../learning-hub/handoff.es.md)
- [Especificación](../specs/project-foundation/specification.es.md)
- [Lo que ya enseñan las otras guías](../specs/project-foundation/overlap-map.es.md)
- [Cómo contribuir](CONTRIBUTING.es.md)
- [Licencia MIT](../../LICENSE)

Ramon Rodriguez mantiene este proyecto independiente. No está afiliado a los autores de pytest, Python o las otras herramientas, ni cuenta con su respaldo.
