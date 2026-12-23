# El proyecto Stockroom

[English](0005-stockroom-project.md) · [Português](0005-stockroom-project.pt-BR.md) · [Español](0005-stockroom-project.es.md)

**Estado:** propuesta en el PR de fundación y aceptada solo con su squash autorizado.

Todos los módulos usan Stockroom, un inventario ficticio escrito para esta guía. La versión 0.1.0 tiene las reglas de inventario como funciones puras. Los módulos siguientes añaden un importador de CSV, persistencia en SQLite, una línea de comandos, avisos de reposición y, solo en M05, una API pequeña. No copia el Inventory Service de la guía de FastAPI.

Los cambios pasan por un ADR revisado, y las versiones anteriores se conservan.
