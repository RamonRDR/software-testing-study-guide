# Ambiente virtual e dependências fixadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Criar um ambiente virtual e instalar o pytest a partir do lock com hashes

## Pré-requisitos

[Por que testar software](../why-test/README.pt-BR.md), Git, Python 3.12 e internet para baixar os pacotes.

## Conceitos

Um ambiente virtual é uma pasta com pacotes próprios do Python. O que você instala nela não muda o sistema nem os seus outros projetos.

Uma dependência fixada tem uma versão exata. Este guia vai um passo além: o arquivo `requirements/runtime.txt` é um lock. Ele lista todos os pacotes, inclusive os de que o pytest precisa, com a versão exata e os hashes dos arquivos. Um hash é uma impressão digital: se o arquivo baixado não for o que foi registrado, o pip se recusa a instalar.

Isso importa para testes porque um resultado deve mudar só quando o seu código muda, não porque uma ferramenta foi atualizada durante a noite.

## Exemplos

Baixe o guia e entre na pasta dele:

```bash
git clone https://github.com/RamonRDR/software-testing-study-guide.git
cd software-testing-study-guide
```

Crie e ative o ambiente no Linux:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

No Windows, no PowerShell:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

Instale o lock, entre na pasta do projeto e execute os testes das regras dele. Daqui em diante, todo comando do guia é executado na pasta `stockroom`, com o ambiente ativo:

```bash
python -m pip install --require-hashes --only-binary :all: -r requirements/runtime.txt
cd stockroom
python -m pytest --version
python -m pytest -q tests/test_rules.py
```

## Resultados esperados

A versão é a do lock, e os 28 testes das regras de estoque passam. O tempo muda a cada execução:

```text
$ python -m pytest --version
pytest 9.2.0
```

```text
$ python -m pytest -q tests/test_rules.py
............................                                             [100%]
28 passed in 0.03s
```

## Erros comuns

"No module named pytest": o ambiente não está ativo, ou a instalação não terminou. Ative-o de novo em cada terminal novo. Usar outra versão do Python: o guia é testado com o Python 3.12. "Activate.ps1 cannot be loaded": o PowerShell bloqueia scripts; execute `Set-ExecutionPolicy -Scope Process RemoteSigned` e tente de novo, o que vale só para aquela janela. Escrever só `pytest` pode iniciar outra instalação; `python -m pytest` sempre usa o ambiente ativo.

## Segurança

Instalar um pacote executa o trabalho de outras pessoas na sua máquina. Os hashes garantem que você recebe os mesmos arquivos que este guia registrou, não que esses arquivos estejam livres de defeitos. Nunca use `sudo` para instalar pacotes.

## Atividade guiada

Peça ao pip para instalar o pytest sem informar o hash. A opção `--dry-run` só simula, então nada muda no seu ambiente:

```bash
python -m pip install --dry-run --force-reinstall --no-deps --require-hashes "pytest==9.2.0"
```

O pip aceitou? O que a mensagem sugere, e por que copiar essa sugestão sem conferir seria um mau hábito? Compare com a [resposta](../answers/README.pt-BR.md#ambiente-virtual-e-dependências-fixadas).

## Resumo

Um ambiente por projeto, versões exatas e hashes: assim o resultado de um teste depende do seu código. Ative o ambiente, entre em `stockroom` e execute `python -m pytest -q`.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Por que testar software](../why-test/README.pt-BR.md) · [Próxima: O projeto Stockroom](../the-stockroom-project/README.pt-BR.md)
