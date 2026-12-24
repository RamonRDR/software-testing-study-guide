# A suíte no CI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Entender como uma suíte roda no CI e reproduzir localmente uma falha do CI

## Pré-requisitos

[Revisar testes](../reviewing-tests/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

O CI, ou integração contínua, executa as verificações de um projeto em outro computador cada vez que alguém propõe uma mudança. Esse computador é novo a cada execução: só tem o que as instruções puseram nele.

As instruções deste guia estão em [`quality.yml`](../../../.github/workflows/quality.yml), na pasta `.github/workflows` da raiz do repositório. Em palavras, elas dizem:

- **Quando:** em um pull request para a `main`, em cada mudança que chega à `main` e quando alguém as inicia à mão.
- **Onde:** cada job roda em dois sistemas. Um job é uma lista de passos em um computador:

```yaml
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]
```

- **Primeiro job, `quality`:** verificações que só precisam do Python 3.12, como os links e o plano das aulas.
- **Segundo job, `testing-smoke`:** só começa se o primeiro passar. Ele cria um ambiente virtual, instala as versões de `requirements/runtime.txt`, executa os exemplos das aulas e depois executa `python -m scripts.testing_smoke`. Esse script roda os testes do Stockroom do primeiro ao último e do último ao primeiro, e exige cobertura completa de desvios.

Quando um teste passa no seu computador e falha no CI, um dos dois tem algo que o outro não tem. Procure a diferença antes de mudar o código.

## Exemplos

As diferenças mais comuns, e como trazer cada uma para o seu computador:

| Diferença | Sinal no relatório | Como reproduzir |
|---|---|---|
| Ordem | Só falha a execução na ordem inversa | Escreva os node IDs naquela ordem |
| Variável de ambiente | O valor usado não é o seu, ou está faltando | `monkeypatch.setenv` ou `monkeypatch.delenv` |
| Codificação | Só o Windows falha, com letras estranhas ou `UnicodeDecodeError` | Passe `encoding="cp1252"` |
| Fim de linha | Só um sistema falha, e há `\r` nos valores | Escreva o arquivo com `newline="\r\n"` |
| Versões | Um nome não existe, ou uma mensagem é diferente | Instale o lock em um ambiente novo |

Suponha que este teste falhe só no job `windows-latest`:

```python
# practice/m08/suite-in-ci/example/test_accents.py
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import save


def test_the_file_keeps_the_accents(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([Product("CAB-001", "Cabo de força", quantity=10, reorder_point=4)]), path)
    text = path.read_text()
    assert "Cabo de força" in text
```

`read_text` não recebe a codificação, então o Python 3.12 pergunta ao sistema. O Linux responde UTF-8, e muitos computadores com Windows respondem `cp1252`. Se o seu é um deles, o teste já falha para você. Para reproduzir a falha em qualquer lugar, um segundo arquivo escreve essa codificação na chamada:

```python
# from practice/m08/suite-in-ci/example/test_as_on_windows.py
    text = path.read_text(encoding="cp1252")
    assert "Cabo de força" in text
```

Também há um jeito de procurar esse problema antes que o CI o encontre. Com `-X warn_default_encoding`, o Python avisa quando um arquivo de texto é aberto sem codificação. Com `-W error::EncodingWarning`, o pytest trata esse aviso como falha. A opção `--tb=no` esconde os detalhes.

## Resultados esperados

Em um sistema que usa UTF-8:

```text
$ python -m pytest -q practice/m08/suite-in-ci/example/test_accents.py
.                                                                        [100%]
1 passed in 0.02s
```

Com a codificação do outro sistema, a falha aparece:

```text
$ python -m pytest -q --tb=short practice/m08/suite-in-ci/example/test_as_on_windows.py
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________ test_the_file_keeps_the_accents ________________________
practice/m08/suite-in-ci/example/test_as_on_windows.py:11: in test_the_file_keeps_the_accents
    assert "Cabo de força" in text
E   assert 'Cabo de força' in '[\n  {\n    "sku": "CAB-001",\n    "name": "Cabo de forÃ§a",\n    "quantity": 10,\n    "reorder_point": 4\n  }\n]\n'
=========================== short test summary info ============================
FAILED practice/m08/suite-in-ci/example/test_as_on_windows.py::test_the_file_keeps_the_accents
1 failed in 0.02s
```

Os bytes do arquivo estão certos. Eles foram lidos com a tabela errada, e por isso o `ç` virou dois caracteres:

```pycon
>>> "ç".encode("utf-8").decode("cp1252")
'Ã§'
```

O defeito está no teste, e `encoding="utf-8"` o corrige em todos os sistemas.

A busca encontra a mesma linha, em qualquer sistema:

```text
$ python -X warn_default_encoding -m pytest -q --tb=no -W error::EncodingWarning practice/m08/suite-in-ci/example/test_accents.py
F                                                                        [100%]
=========================== short test summary info ============================
FAILED practice/m08/suite-in-ci/example/test_accents.py::test_the_file_keeps_the_accents
1 failed in 0.02s
```

## Erros comuns

Executar o CI de novo até passar: uma diferença de ambiente não vai embora. Marcar o teste para ser pulado no Windows, o que esconde o defeito de quem usa Windows. Corrigir por tentativa, um commit para cada palpite, quando a diferença pode ser reproduzida no seu computador em um minuto. Ler só a última linha do relatório: primeiro veja qual job e qual passo falharam.

## Segurança

Qualquer pessoa pode ler os relatórios de um repositório público. Nunca imprima senhas nem todas as variáveis de ambiente para investigar uma falha.

## Atividade guiada

Parte 1. Abra `.github/workflows/quality.yml` e responda:

1. Se o job `quality` falha no Windows, `testing-smoke` é executado?
2. Você executa `python -m pytest -q tests` e tudo passa. Diga três coisas que o CI confere e esse comando não.

Parte 2. Estes testes passam no Linux, e um deles falha no job do Windows:

```python
# practice/m08/suite-in-ci/start/test_supplier_rows.py
from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


def test_a_good_row_is_imported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(HEADER + "MOU-001,Mouse,3,5\n")
    assert [p.sku for p in read_products(path).products] == ["MOU-001"]


def test_an_accent_is_kept(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(HEADER + "CAB-001,Cabo de força,10,4\n")
    assert [p.name for p in read_products(path).products] == ["Cabo de força"]
```

1. Qual deles, e por que não o outro? Acrescente `encoding="cp1252"` às duas chamadas de `write_text` para reproduzir a falha e depois desfaça a mudança.
2. Procure todas as linhas que dependem do sistema e corrija todas:

```bash
python -X warn_default_encoding -m pytest -q --tb=no -W error::EncodingWarning practice/m08/suite-in-ci/start
```

Compare com a [resposta](../answers/README.pt-BR.md#a-suíte-no-ci).

## Resumo

O CI é outro computador com instruções escritas. Quando só ele falha, ache a diferença, reproduza-a no seu computador e corrija a causa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Revisar testes](../reviewing-tests/README.pt-BR.md) · [Próxima: Manter e remover testes](../test-maintenance/README.pt-BR.md)
