# Especificación

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Meta: v1.0.0, ID de la guía `software-testing-study-guide`, pública bajo la licencia MIT. Al terminar la guía, el estudiante diseña, escribe, depura y mantiene pruebas en Python con pytest y muestra que la suite encuentra defectos.

## Alcance

- **Incluido:** pytest, diseño de casos, fixtures, dobles de prueba, integración con archivos, SQLite, una línea de comandos y una API pequeña, depuración, regresión, cobertura, pruebas inestables, TDD, código heredado y estrategia.
- **No incluido:** pruebas de navegador, móviles, de carga y de seguridad ofensiva, PostgreSQL o Docker obligatorios, construcción de pipelines, otros lenguajes y API de terceros.

## Prerrequisitos

- **Necesario:** funciones, módulos, excepciones, clases simples y entornos virtuales en Python; ejecutar comandos en una terminal.
- **Para M05:** nociones de SQL y HTTP.
- **Recomendado:** nociones de Git y FastAPI.

## Metas por seniority

Son metas de estudio, sin promesa de empleo ni certificación.

- **Junior:** escribe pruebas claras, cubre límites y errores, usa fixtures simples, lee un fallo y escribe una prueba de regresión.
- **Mid-level:** elige el nivel de la prueba, aísla bases y archivos, usa dobles sin exceso, lee la cobertura y corrige pruebas inestables.
- **Senior:** define una estrategia por riesgo, revisa suites, prueba código heredado, equilibra coste y confianza y explica lo que la suite no cubre.

## Currículo planificado

| ID | Módulo | Entradas |
|---|---|---:|
| M00 | Primeros pasos y entorno | 7 |
| M01 | Fundamentos de pytest | 8 |
| M02 | Diseño de casos y casos negativos | 8 |
| M03 | Fixtures y datos de prueba | 8 |
| M04 | Dobles de prueba y mocks | 8 |
| M05 | Pruebas de integración | 8 |
| M06 | Depuración y regresión | 7 |
| M07 | Cobertura y calidad de la suite | 7 |
| M08 | TDD, mantenimiento y estrategia | 7 |
| M09 | Proyectos prácticos | 8 |
| M10 | Referencia de pruebas | 12 |
| M11 | Práctica y entrevistas técnicas | 8 |

Total: 96 entradas planificadas (68 lecciones, 8 proyectos, 12 categorías de referencia, 8 capítulos de evaluación). Los módulos M00 a M08 y M10 están publicados (68 lecciones y 12 categorías de referencia).

## Proyectos

- Junior: Stock Rules Suite. Escribir la suite de pruebas de las reglas de inventario y detectar todos los defectos plantados.
- Junior: Validation & Negative Cases. Cubrir la validación de productos con particiones, límites y casos negativos.
- Junior: Tested CSV Importer. Probar y completar un importador de CSV que informa cada línea rechazada.
- Mid-level: Isolated SQLite Persistence. Probar la persistencia en SQLite con una base aislada, restricciones y rollback.
- Mid-level: Restock Alerts with Test Doubles. Probar el servicio de avisos de reposición con dobles y sin exceso de mocks.
- Mid-level: Defect Hunt & Regression. Reproducir, reducir y corregir defectos informados, cada uno con una prueba de regresión.
- Senior: Flaky Suite Rescue. Hacer repetible en cualquier orden una suite inestable y explicar cada causa.
- Senior: Risk-Based Suite Review. Revisar una suite y defender una estrategia de pruebas basada en riesgo y coste.

Perfil Standard: 36 quizzes (12/12/12), 12 desafíos (4/4/4), 24 preguntas técnicas (8/8/8), 8 proyectos (3/3/2) y 3 simulacros de entrevista (1/1/1; 30/45/60 minutos), en el orden Junior/Mid-level/Senior. Son 75 registros de evaluación más 8 proyectos. Los idiomas no multiplican los recuentos, y la dificultad se registra por separado de la seniority recomendada.
