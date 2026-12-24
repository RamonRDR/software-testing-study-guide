# Contrato de integração com o Learning Hub

[English](0007-integration-contract.md) · [Português](0007-integration-contract.pt-BR.md) · [Español](0007-integration-contract.es.md)

**Estado:** proposta no PR de fundação e aceita só com o squash autorizado.

Um consumidor independente valida o pin exato, o lock e a versão do schema, recusa dados inválidos e pode voltar ao pin anterior. Ele nunca executa código do snapshot. Este guia não edita o registry. O contrato é `integration/contract.json`, e a [página de entrega](../learning-hub/handoff.pt-BR.md) explica como usá-lo. O consumidor de referência e os testes dele mostram o que deve ser recusado.

Mudanças passam por um ADR revisado, e as versões anteriores são mantidas.
