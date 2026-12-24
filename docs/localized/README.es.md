# Software Testing Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Estudia. Comprende. Practica.**

Una guía gratuita e independiente de pruebas de software con Python y pytest, en inglés, portugués y español. Aprendes a diseñar casos, escribir y depurar pruebas, aislar archivos y bases de datos, usar dobles de prueba con cuidado y demostrar que tu suite encuentra defectos. La práctica usa Stockroom, un inventario ficticio pequeño que se ejecuta en tu propia máquina.

**Estado:** en desarrollo. Los módulos M00 a M03 están publicados, y los módulos M04 a M11 están planificados.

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

Cada lección termina con una actividad, y las respuestas están en un archivo separado para cada módulo. Antes de ejecutar los ejemplos, [prepara el entorno](../../modules/m00/python-environment/README.es.md).

## Más sobre la guía

- [Roadmap](../roadmap.es.md)
- [Especificación](../specs/project-foundation/specification.es.md)
- [Lo que ya enseñan las otras guías](../specs/project-foundation/overlap-map.es.md)
- [Cómo contribuir](CONTRIBUTING.es.md)
- [Licencia MIT](../../LICENSE)
