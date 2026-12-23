# O projeto Stockroom

[English](0005-stockroom-project.md) · [Português](0005-stockroom-project.pt-BR.md) · [Español](0005-stockroom-project.es.md)

**Estado:** proposta no PR de fundação e aceita só com o squash autorizado.

Todos os módulos usam o Stockroom, um estoque fictício escrito para este guia. A versão 0.1.0 tem as regras de estoque como funções puras. Os módulos seguintes acrescentam um importador de CSV, persistência em SQLite, linha de comando, avisos de reposição e, só no M05, uma API pequena. Ele não copia o Inventory Service do guia de FastAPI.

Mudanças passam por um ADR revisado, e as versões anteriores são mantidas.
