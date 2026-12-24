# Software Testing Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Estudia. Comprende. Practica.**

Una guía gratuita e independiente de pruebas de software con Python y pytest, en inglés, portugués y español. Aprendes a diseñar casos, escribir y depurar pruebas, aislar archivos y bases de datos, usar dobles de prueba con cuidado y demostrar que tu suite encuentra defectos. La práctica usa Stockroom, un inventario ficticio pequeño que se ejecuta en tu propia máquina.

**Estado:** en desarrollo. Todo el contenido de los módulos M00 a M11 está publicado. Los próximos pasos son la identidad visual y la versión 1.0.0.

## Empieza aquí

**M00 · Primeros pasos y entorno** ([Respuestas](../../modules/m00/answers/README.es.md))

1. [Por qué probar software](../../modules/m00/why-test/README.es.md)
2. [Entorno virtual y dependencias fijadas](../../modules/m00/python-environment/README.es.md)
3. [El proyecto Stockroom](../../modules/m00/the-stockroom-project/README.es.md)
4. [Tu primera prueba](../../modules/m00/first-test/README.es.md)
5. [Ver fallar una prueba](../../modules/m00/watching-a-test-fail/README.es.md)
6. [Archivos de prueba y estructura del proyecto](../../modules/m00/test-layout/README.es.md)
7. [El ciclo diario de pruebas](../../modules/m00/daily-test-loop/README.es.md)

**M01 · Fundamentos de pytest** ([Respuestas](../../modules/m01/answers/README.es.md))

1. [assert y su informe de fallo](../../modules/m01/assert-and-introspection/README.es.md)
2. [Preparar, actuar, verificar](../../modules/m01/arrange-act-assert/README.es.md)
3. [Nombres que explican el comportamiento](../../modules/m01/test-names/README.es.md)
4. [Elegir qué pruebas ejecutar](../../modules/m01/selecting-tests/README.es.md)
5. [Probar excepciones](../../modules/m01/testing-exceptions/README.es.md)
6. [Comparar números y colecciones](../../modules/m01/comparing-values/README.es.md)
7. [Marcadores, skip y xfail](../../modules/m01/markers-skip-xfail/README.es.md)
8. [Leer informes y códigos de salida](../../modules/m01/reading-reports/README.es.md)

**M02 · Diseño de casos y casos negativos** ([Respuestas](../../modules/m02/answers/README.es.md))

1. [De la regla a los casos de prueba](../../modules/m02/from-rule-to-cases/README.es.md)
2. [Particiones de equivalencia](../../modules/m02/equivalence-partitions/README.es.md)
3. [Valores límite](../../modules/m02/boundary-values/README.es.md)
4. [Pruebas parametrizadas](../../modules/m02/parametrization/README.es.md)
5. [Tablas de decisión](../../modules/m02/decision-tables/README.es.md)
6. [Entradas inválidas y casos negativos](../../modules/m02/negative-cases/README.es.md)
7. [Estado después de un fallo](../../modules/m02/state-after-failure/README.es.md)
8. [Invariantes y razonamiento por propiedades](../../modules/m02/invariants-and-properties/README.es.md)

**M03 · Fixtures y datos de prueba** ([Respuestas](../../modules/m03/answers/README.es.md))

1. [Tu primera fixture](../../modules/m03/first-fixture/README.es.md)
2. [Preparación y limpieza con yield](../../modules/m03/setup-and-cleanup/README.es.md)
3. [Alcance de las fixtures](../../modules/m03/fixture-scope/README.es.md)
4. [Compartir fixtures con conftest.py](../../modules/m03/conftest/README.es.md)
5. [Archivos temporales con tmp_path](../../modules/m03/tmp-path/README.es.md)
6. [Fábricas de datos](../../modules/m03/data-factories/README.es.md)
7. [Fixtures parametrizadas](../../modules/m03/parametrized-fixtures/README.es.md)
8. [Aislamiento y orden de las pruebas](../../modules/m03/isolation-and-order/README.es.md)

**M04 · Dobles de prueba y mocks** ([Respuestas](../../modules/m04/answers/README.es.md))

1. [Tipos de dobles](../../modules/m04/kinds-of-doubles/README.es.md)
2. [Dependencias como parámetros](../../modules/m04/dependencies-as-parameters/README.es.md)
3. [Fakes escritos a mano](../../modules/m04/hand-written-fakes/README.es.md)
4. [Reemplazar valores con monkeypatch](../../modules/m04/monkeypatch/README.es.md)
5. [Objetos mock y verificación de llamadas](../../modules/m04/mock-objects/README.es.md)
6. [Dónde aplicar el patch y autospec](../../modules/m04/where-to-patch/README.es.md)
7. [Controlar el tiempo y la aleatoriedad](../../modules/m04/controlling-time/README.es.md)
8. [Cuando hay demasiados mocks](../../modules/m04/too-many-mocks/README.es.md)

**M05 · Pruebas de integración** ([Respuestas](../../modules/m05/answers/README.es.md))

1. [Elegir el nivel de la prueba](../../modules/m05/choosing-the-level/README.es.md)
2. [Archivos e importación de CSV](../../modules/m05/files-and-csv/README.es.md)
3. [Una base SQLite aislada](../../modules/m05/sqlite-isolation/README.es.md)
4. [Transacciones y restricciones](../../modules/m05/transactions-and-constraints/README.es.md)
5. [Probar una línea de comandos](../../modules/m05/command-line-tests/README.es.md)
6. [Probar una API pequeña](../../modules/m05/api-tests/README.es.md)
7. [Contratos entre capas](../../modules/m05/contract-between-layers/README.es.md)
8. [Pruebas de integración rápidas y fiables](../../modules/m05/reliable-integration/README.es.md)

**M06 · Depuración y regresión** ([Respuestas](../../modules/m06/answers/README.es.md))

1. [Leer un traceback](../../modules/m06/reading-tracebacks/README.es.md)
2. [Depurar con pdb](../../modules/m06/debugging-with-pdb/README.es.md)
3. [Logs y salida capturada](../../modules/m06/logs-and-captured-output/README.es.md)
4. [Reproducir un defecto](../../modules/m06/reproducing-a-defect/README.es.md)
5. [Reducir el caso que falla](../../modules/m06/reducing-the-case/README.es.md)
6. [Pruebas de regresión](../../modules/m06/regression-tests/README.es.md)
7. [Encontrar el commit con git bisect](../../modules/m06/bisecting-history/README.es.md)

**M07 · Cobertura y calidad de la suite** ([Respuestas](../../modules/m07/answers/README.es.md))

1. [Cobertura de líneas y ramas](../../modules/m07/line-and-branch-coverage/README.es.md)
2. [Lo que la cobertura no demuestra](../../modules/m07/what-coverage-misses/README.es.md)
3. [Evaluar la suite con defectos plantados](../../modules/m07/planted-defects/README.es.md)
4. [Pruebas inestables](../../modules/m07/flaky-tests/README.es.md)
5. [Pruebas que dependen del orden](../../modules/m07/order-dependence/README.es.md)
6. [Suites lentas](../../modules/m07/slow-suites/README.es.md)
7. [Evaluar la salud de una suite](../../modules/m07/suite-health/README.es.md)

**M08 · TDD, mantenimiento y estrategia** ([Respuestas](../../modules/m08/answers/README.es.md))

1. [El ciclo de TDD](../../modules/m08/tdd-cycle/README.es.md)
2. [Refactorizar con pruebas](../../modules/m08/refactoring-with-tests/README.es.md)
3. [Probar código heredado](../../modules/m08/legacy-code/README.es.md)
4. [Una estrategia de pruebas por riesgo](../../modules/m08/risk-based-strategy/README.es.md)
5. [Revisar pruebas](../../modules/m08/reviewing-tests/README.es.md)
6. [La suite en la CI](../../modules/m08/suite-in-ci/README.es.md)
7. [Mantener y eliminar pruebas](../../modules/m08/test-maintenance/README.es.md)

**M09 · Proyectos prácticos**

1. [Stock Rules Suite](../../projects/stock-rules-suite/README.es.md)
2. [Validation & Negative Cases](../../projects/validation-negative-cases/README.es.md)
3. [Tested CSV Importer](../../projects/tested-csv-importer/README.es.md)
4. [Isolated SQLite Persistence](../../projects/isolated-sqlite-persistence/README.es.md)
5. [Restock Alerts with Test Doubles](../../projects/restock-alerts-doubles/README.es.md)
6. [Defect Hunt & Regression](../../projects/defect-hunt-regression/README.es.md)
7. [Flaky Suite Rescue](../../projects/flaky-suite-rescue/README.es.md)
8. [Risk-Based Suite Review](../../projects/risk-based-suite-review/README.es.md)

**M10 · Referencia de pruebas**

1. [Opciones de línea de comandos](../../reference/command-line-options/README.es.md)
2. [Opciones de configuración](../../reference/configuration-options/README.es.md)
3. [Aserciones y excepciones](../../reference/assertions-and-exceptions/README.es.md)
4. [Marcadores integrados](../../reference/built-in-markers/README.es.md)
5. [Opciones de parametrización](../../reference/parametrization-options/README.es.md)
6. [Opciones de fixtures](../../reference/fixture-options/README.es.md)
7. [Fixtures integradas](../../reference/built-in-fixtures/README.es.md)
8. [Objetos mock y verificaciones](../../reference/mock-objects-and-checks/README.es.md)
9. [Herramientas de patch](../../reference/patching-tools/README.es.md)
10. [Patrones de integración](../../reference/integration-patterns/README.es.md)
11. [Herramientas de depuración](../../reference/debugging-tools/README.es.md)
12. [Opciones de cobertura](../../reference/coverage-options/README.es.md)

**M11 · Práctica y entrevistas técnicas**

1. [Quiz Junior](../../quizzes/junior/README.es.md)
2. [Quiz Mid-level](../../quizzes/mid/README.es.md)
3. [Quiz Senior](../../quizzes/senior/README.es.md)
4. [Desafíos](../../challenges/README.es.md)
5. [Preguntas de entrevista técnica](../../interviews/questions/README.es.md)
6. [Simulacro de entrevista Junior](../../interviews/mocks/junior/README.es.md)
7. [Simulacro de entrevista Mid-level](../../interviews/mocks/mid/README.es.md)
8. [Simulacro de entrevista Senior](../../interviews/mocks/senior/README.es.md)

Cada lección termina con una actividad, y las respuestas están en un archivo separado para cada módulo. Necesitas funciones, excepciones y clases simples en Python y, para M05, también SQL y HTTP básicos. Antes de ejecutar los ejemplos, [prepara el entorno](../../modules/m00/python-environment/README.es.md).

## Más sobre la guía

- [Roadmap](../roadmap.es.md)
- [Entrega para Learning Hub](../learning-hub/handoff.es.md)
- [Especificación](../specs/project-foundation/specification.es.md)
- [Lo que ya enseñan las otras guías](../specs/project-foundation/overlap-map.es.md)
- [Cómo contribuir](CONTRIBUTING.es.md)
- [Licencia MIT](../../LICENSE)
