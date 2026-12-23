# Execução segura

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

**Estado:** proposta no PR de fundação e aceita só com o squash autorizado.

A prática roda localmente, sem direitos de administrador, acesso à rede ou serviços reais. Arquivos e bancos SQLite ficam em pastas temporárias, e os dados são fictícios. O CI executa só o código fixo versionado neste repositório, nunca código de aluno. Testes que falham de propósito ficam fora das pastas coletadas e são executados por um verificador que espera exatamente aquela falha.

Mudanças passam por um ADR revisado, e as versões anteriores são mantidas.
