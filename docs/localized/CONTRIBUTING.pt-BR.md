# Como contribuir

[English](../../CONTRIBUTING.md) · [Português](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md)

Todo PR passa pelos mesmos gates: escopo aprovado, base conferida, branch focada, implementação com testes, logs do Actions lidos no HEAD exato, Codex Review no HEAD exato, achados corrigidos e revalidados, auditoria final separada, autorização explícita do squash e conferência da `main` depois do merge. Sem push direto na `main`, auto-merge, bypass, force push ou conversa de revisão sem resolver. Sinal verde não é autorização, e nenhum check é desativado para fazer merge. Os commits usam Conventional Commits em inglês e o e-mail noreply do mantenedor.

Um PR pode reunir os módulos de um mesmo sprint, com pelo menos um commit por módulo. Colaboradores podem escrever em paralelo, cada um em sua pasta; um só integrador altera os arquivos comuns, revisa o conjunto e responde pelo PR.

## Verificações

Você precisa do Python 3.12 e do Git. Estas usam só a biblioteca padrão:

```bash
python scripts/validate.py
python -m scripts.validate_curriculum
python -m unittest discover -s tests -v
```

Estas precisam dos pacotes fixados. Execute-as em um ambiente virtual:

```bash
python -m pip install --require-hashes --only-binary :all: -r requirements/runtime.txt
python -m unittest discover -s runtime_tests -v
python -m scripts.testing_smoke
```

## Atualização de dependências

Use um PR focado, com o motivo e a data da verificação. Altere as versões exatas em `requirements/runtime.in` e gere o lock de novo:

```bash
uv pip compile requirements/runtime.in --generate-hashes --universal --no-annotate --python-version 3.12 -o requirements/runtime.txt
```

Quem lê não precisa instalar nada para acompanhar uma aula: o código e os resultados também aparecem como texto.
