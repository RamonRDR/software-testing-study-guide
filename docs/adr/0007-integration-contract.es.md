# Contrato de integración con Learning Hub

[English](0007-integration-contract.md) · [Português](0007-integration-contract.pt-BR.md) · [Español](0007-integration-contract.es.md)

**Estado:** propuesta en el PR de fundación y aceptada solo con su squash autorizado.

Un consumidor independiente valida el pin exacto, el lock y la versión del esquema, rechaza datos inválidos y puede volver al pin anterior. Nunca ejecuta código del snapshot. Esta guía no edita el registro. El contrato es `integration/contract.json`, y la [página de entrega](../learning-hub/handoff.es.md) explica cómo usarlo. El consumidor de referencia y sus pruebas muestran qué debe rechazarse.

Los cambios pasan por un ADR revisado, y las versiones anteriores se conservan.
