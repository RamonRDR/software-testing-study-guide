# Instrucciones para agentes

[English](../../AGENTS.md) · [Português](AGENTS.pt-BR.md) · [Español](AGENTS.es.md)

Todo PR pasa por los mismos gates: alcance aprobado, base verificada, rama enfocada, implementación con pruebas, logs de Actions leídos en el HEAD exacto, Codex Review en el HEAD exacto, hallazgos corregidos y revalidados, auditoría final separada, autorización explícita del squash y verificación de `main` después del merge. Sin push directo a `main`, auto-merge, bypass, force push ni conversaciones de revisión sin resolver. Una señal verde no es autorización, y ningún check se desactiva para hacer merge. Los commits usan Conventional Commits en inglés y el correo noreply del mantenedor.

Un PR puede reunir los módulos de un mismo sprint, con al menos un commit por módulo. Quienes colaboran pueden escribir en paralelo, cada uno en su carpeta; un solo integrador cambia los archivos comunes, revisa el conjunto y responde por el PR.

- Lee la [constitución](../specs/project-foundation/constitution.es.md), la [especificación](../specs/project-foundation/specification.es.md) y el [mapa de superposición](../specs/project-foundation/overlap-map.es.md) antes de escribir contenido.
- Los validadores y sus pruebas usan solo la biblioteca estándar de Python. pytest y sus plugins vienen solo del lock con hashes.
- Mantén los tres idiomas iguales en objetivos, secuencia, código y resultados.
- Toda actividad se publica con su respuesta o solución comentada, en los tres idiomas.
- Usa datos ficticios. Nada de credenciales reales, datos personales, servicios de terceros ni enlaces privados.
- El código de estudiantes nunca se ejecuta en CI. Las pruebas que fallan a propósito quedan fuera de las carpetas recolectadas.
- Informa lo que no se verificó. No inventes resultados.
