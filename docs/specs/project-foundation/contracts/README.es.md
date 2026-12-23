# Contratos preliminares

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Versión 0.1.0. Ninguna integración está activa.

## Manifiesto del currículo

El [manifiesto](../../../../curriculum/manifest.json) es el inventario planificado, verificado con su [esquema](../../../../schemas/curriculum-manifest.schema.json).

- Los ID de las entradas siguen `mNN.semantic-slug` y no cambian con los títulos ni las traducciones.
- El orden es el de navegación. Los prerrequisitos solo apuntan a módulos y entradas anteriores, así que los ciclos son imposibles.
- Los títulos y objetivos existen en `en`, `pt-BR` y `es`, con el mismo número de objetivos.
- Una ruta planificada todavía no puede existir. Una entrada publicada necesita sus tres archivos, y una lección publicada también necesita la estructura fija de secciones.

## Referencia

Doce categorías, con 100 registros en total. Los campos de cada registro se definen en el Sprint 5.

## Stockroom

[Stockroom](../../../../stockroom/stockroom/rules.py) 0.1.0 ofrece `Product`, `receive`, `remove` y `needs_restock`. Los tipos inválidos generan `TypeError`, los valores inválidos generan `ValueError`, y retirar más que el inventario genera `InsufficientStock`. Las operaciones devuelven un producto nuevo y nunca cambian el original. Los próximos sprints amplían este contrato por versión.

## Learning Hub

El consumidor, el lock y los casos negativos llegan en el Sprint 7.
