# Mapa de superposición

[English](overlap-map.md) · [Português](overlap-map.pt-BR.md) · [Español](overlap-map.es.md)

Otras guías de Learning Hub ya enseñan parte de este tema. Este mapa define qué añade cada módulo, para que las lecciones no las repitan. Los enlaces apuntan a releases publicadas y son lectura opcional.

| Módulo | Ya se enseña en | Qué hay allí | Qué añade esta guía |
|---|---|---|---|
| M00, M01 | [Python: pytest](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/external-libraries/04-pytest/README.es.md) | Descubrimiento, aserciones, excepciones, marcadores, selección e informes | Una regla a la vez, siempre viendo fallar antes la prueba. Sin recorrido por todas las opciones |
| M02 | [Python: pytest](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/external-libraries/04-pytest/README.es.md) | Sintaxis de la parametrización | Cómo elegir los casos: particiones, límites, tablas de decisión, casos negativos e invariantes |
| M03 | [Python: pytest](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/external-libraries/04-pytest/README.es.md), [FastAPI: fixtures](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.0.0/modules/m07/fixtures-and-factories/README.es.md) | Funciones de fixtures y fábricas para pruebas de API | Elegir alcance, limpieza y datos según el aislamiento que necesita cada prueba |
| M04 | [Python: pytest](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/external-libraries/04-pytest/README.es.md), [FastAPI: overrides](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.0.0/modules/m07/dependency-overrides/README.es.md) | `monkeypatch`, un primer contacto con mocks y overrides de FastAPI | Los tipos de dobles, fakes, `autospec` y cuándo un mock empeora la prueba |
| M05 | [FastAPI: TestClient](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.0.0/modules/m07/test-client/README.es.md), [FastAPI: database](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.0.0/modules/m07/database-tests/README.es.md), [SQL: transactions](https://github.com/RamonRDR/sql-study-guide/blob/v1.0.1/modules/m07/transactions/README.es.md), [HTTP: contracts](https://github.com/RamonRDR/http-api-study-guide/blob/v1.0.0/modules/m07/contract-testing/README.es.md) | Pruebas de API y base de datos con FastAPI y SQLAlchemy, transacciones en SQL y contratos HTTP | Archivos, `sqlite3` puro, línea de comandos y una lección corta de API. Sin autenticación ni SQLAlchemy |
| M06 | [Python: debugging](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/manual-programming-practices/01-manual-coding-and-debugging/README.es.md), [Git: bisect](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/advanced-git/01-bisect/README.es.md), [Terminal: logging](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.0.0/modules/m05/logging/README.es.md) | Depuración manual, comandos de `git bisect` y logs en scripts de shell | El camino del informe de defecto a la prueba de regresión. `git bisect` aparece con una prueba como verificación |
| M07 | [Python: pytest](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/external-libraries/04-pytest/README.es.md) | Notas breves sobre cobertura, pruebas inestables y orden | Práctica con cada problema, cobertura de ramas y defectos plantados |
| M08 | [Python: TDD](https://github.com/RamonRDR/python-study-guide/blob/v2.0.0/manual-programming-practices/03-test-driven-development/README.es.md), [Git: TDD](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/professional-workflows/10-test-driven-development/README.es.md), [Git: CI](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/ci-cd/03-github-actions/README.es.md), [FastAPI: strategy](https://github.com/RamonRDR/fastapi-study-guide/blob/v1.0.0/modules/m07/testing-strategy/README.es.md) | El ciclo de TDD, la construcción de pipelines y una estrategia para API | Una lección de TDD y, después, código heredado, riesgo, revisión y mantenimiento de pruebas. CI se lee, no se construye |

## Reglas para autores

- Explica solo el mínimo que necesita la lección, con otras palabras y ejemplos de Stockroom.
- Nunca copies texto, código ni ejercicios de otra guía.
- Enlaza la otra guía como profundización opcional, nunca como paso obligatorio.
- Si una lección no tiene nada que añadir a este mapa, propone un cambio antes de escribirla.
