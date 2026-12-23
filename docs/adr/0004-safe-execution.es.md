# Ejecución segura

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

**Estado:** propuesta en el PR de fundación y aceptada solo con su squash autorizado.

La práctica se ejecuta localmente, sin permisos de administrador, acceso a la red ni servicios reales. Los archivos y bases SQLite viven en carpetas temporales, y los datos son ficticios. CI ejecuta solo el código fijo versionado en este repositorio, nunca código de estudiantes. Las pruebas que fallan a propósito quedan fuera de las carpetas recolectadas y las ejecuta un verificador que espera exactamente ese fallo.

Los cambios pasan por un ADR revisado, y las versiones anteriores se conservan.
