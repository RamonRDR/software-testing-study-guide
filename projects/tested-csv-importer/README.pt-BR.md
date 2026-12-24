# Tested CSV Importer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Testar e completar um importador de CSV que informa cada linha recusada

## Nível

Junior. Reserve de 2 a 4 horas.

## Pré-requisitos

[Arquivos temporários com tmp_path](../../modules/m03/tmp-path/README.pt-BR.md) e [Arquivos e importação de CSV](../../modules/m05/files-and-csv/README.pt-BR.md). Os casos também precisam de [Entradas inválidas e casos negativos](../../modules/m02/negative-cases/README.pt-BR.md) e [Testes parametrizados](../../modules/m02/parametrization/README.pt-BR.md). O ambiente está ativo e o terminal está na pasta `stockroom`.

## Cenário

Uma loja está passando o estoque para o Stockroom e manda os produtos em um arquivo CSV com 800 linhas, digitadas por várias pessoas ao longo dos anos. A primeira versão do importador parava no meio, com um erro que não dizia onde. A pessoa da loja abria o arquivo, corrigia uma linha qualquer e tentava de novo, muitas vezes.

Essa pessoa precisa de uma lista: linha 14, este problema; linha 230, aquele problema. Com ela, uma tarde basta para corrigir o arquivo.

Alguém da equipe começou a versão que faz isso. Ela funciona para alguns problemas e não para outros, e tem um só teste. Você vai completar o importador e deixá-lo com uma suíte que o mantenha funcionando.

Neste projeto você muda código além de testes. O importador do pacote, `stockroom/importer.py`, já está completo, porque as aulas o usam. Não o abra antes de terminar: trabalhe na sua versão, na pasta `start/code`.

## Requisitos

O importador:

1. Recusa o arquivo inteiro, com `ValueError`, quando o cabeçalho não tem exatamente as colunas `sku,name,quantity,reorder_point`. A versão que você recebeu já faz isso.
2. Devolve em `products` todas as linhas boas, na ordem do arquivo, incluindo as que vêm depois de uma linha ruim.
3. Devolve em `problems` um texto para cada linha ruim, no formato `line 3: reason`, com o motivo no lugar de `reason`. O número é o da linha que um editor de texto mostra, então o cabeçalho é a linha 1 e as linhas em branco contam.
4. Dá estes motivos: a mensagem de `Product` quando um valor quebra uma regra, `quantity must be a whole number` ou `reorder_point must be a whole number` quando a célula não é um número inteiro, `expected 4 columns` quando faltam ou sobram células na linha, e `CAB-001 appears more than once` quando uma linha boa com o mesmo SKU veio antes.
5. Continua aceitando a marca invisível, chamada BOM, que algumas planilhas escrevem no começo do arquivo. A codificação `utf-8-sig` cuida disso, então mantenha-a.

A suíte:

6. Tem um arquivo válido, um arquivo recusado e arquivos com uma linha ruim entre duas boas.
7. Compara os produtos e o texto completo dos problemas.
8. Escreve cada arquivo em `tmp_path`, dentro do teste, com `encoding="utf-8"`.
9. Passa no seu importador e no do pacote, e encontra os oito defeitos plantados.

Você muda apenas os arquivos de `practice/m09/tested-csv-importer/start`. Os de `acceptance` ficam como estão.

## Como começar

O importador que você recebeu, em `start/code/importer.py`:

```python
# practice/m09/tested-csv-importer/start/code/importer.py
"""Read products from a CSV file. Good rows are kept, and bad rows are reported."""
import csv
from dataclasses import dataclass

from stockroom.rules import Product

COLUMNS = ["sku", "name", "quantity", "reorder_point"]


@dataclass(frozen=True)
class Import:
    products: list
    problems: list


def read_products(path):
    """Return the valid products of the file and one problem for each bad row."""
    products, problems = [], []
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = csv.DictReader(file)
        if rows.fieldnames != COLUMNS:
            raise ValueError(f"{path.name} must have the columns {', '.join(COLUMNS)}")
        for number, row in enumerate(rows, start=2):
            try:
                products.append(_product(row))
            except ValueError as error:
                problems.append(f"line {number}: {error}")
    return Import(products, problems)


def _product(row):
    # TODO: rows with missing or extra cells, and a repeated SKU.
    return Product(row["sku"], row["name"],
                   int(row["quantity"]), int(row["reorder_point"]))
```

E o único teste dele:

```python
# practice/m09/tested-csv-importer/start/test_importer.py
from stockroom.importer import read_products


def test_import(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(
        "sku,name,quantity,reorder_point\n"
        "CAB-001,USB cable,10,4\n"
        "mouse,Mouse,3,5\n",
        encoding="utf-8")
    result = read_products(path)
    assert len(result.products) == 1
    assert "sku" in result.problems[0]
```

1. Execute a sua suíte com a sua versão do importador. A opção `--run` põe o seu arquivo no lugar do que está no pacote, em uma cópia temporária. Um `python -m pytest` comum testaria o do pacote.

```bash
python practice/check.py m09/tested-csv-importer --run
```

2. Leia os testes fixos em `practice/m09/tested-csv-importer/acceptance`. Eles são o acordo entre você e a equipe sobre o comportamento do importador. Este é um deles:

```python
# from practice/m09/tested-csv-importer/acceptance/test_acceptance.py
@pytest.mark.parametrize(("row", "problem"), [
    ("mouse,Mouse,3,5", "line 3: sku must look like ABC-123"),
    ("MOU-001,Mouse,three,5", "line 3: quantity must be a whole number"),
    ("MOU-001,Mouse,3,", "line 3: reorder_point must be a whole number"),
    ("MOU-001,Mouse,3", "line 3: expected 4 columns"),
    ("MOU-001,Mouse,3,5,9", "line 3: expected 4 columns"),
    ("CAB-001,Other,1,0", "line 3: CAB-001 appears more than once"),
])
def test_bad_row_between_good_ones(read, row, problem):
    result = read(f"{HEADER}CAB-001,Cabo único,10,4\n{row}\nKEY-001,Keyboard,1,2\n")
    assert [product.sku for product in result.products] == ["CAB-001", "KEY-001"]
    assert result.problems == [problem]
```

3. Escolha um motivo do requisito 4. Escreva um teste para ele na sua suíte, execute-o e veja-o falhar. Depois mude o importador até o teste passar, e siga para o próximo.
4. Para descobrir o que `csv.DictReader` devolve para uma linha com células a menos ou a mais, coloque `print(row)` no importador por um momento e escreva um teste que falhe. O pytest mostra o texto impresso junto da falha.
5. Deixe o número da linha para o fim, e procure na documentação de `csv` o atributo `line_num`.

## Confira seu trabalho

```bash
python practice/check.py m09/tested-csv-importer
```

O verificador trabalha em três etapas e para na primeira que falha:

- Executa os testes de aceitação no seu importador.
- Executa a sua suíte no seu importador, e depois no do pacote.
- Planta oito defeitos no importador do pacote, um de cada vez, e executa a sua suíte em cada um.

No começo, a primeira etapa falha, e a mensagem mostra quais testes de aceitação faltam. O verificador não sabe dizer se a sua suíte percebe todos os erros da versão que você recebeu, porque só os testes de aceitação procuram alguns deles. Para cada requisito do importador, confira se você tem um teste seu. O verificador também não consegue ver se os motivos ajudam alguém que não programa. Leia-os como se você fosse a pessoa da loja.

Quando tudo for encontrado, compare com a [solução](solution/README.pt-BR.md).

## Rubrica

| Critério | Precisa melhorar | Bom | Excelente |
|---|---|---|---|
| Ordem do trabalho | O importador ficou pronto primeiro e os testes vieram depois | Cada comportamento novo teve um teste que falhou antes | Os commits ou as anotações mostram cada passo: um teste vermelho, depois a mudança |
| Arquivos nos testes | O conteúdo está em outro arquivo, ou o mesmo arquivo grande serve a todos os testes | Cada teste escreve o arquivo pequeno de que precisa | A linha que importa se destaca do resto |
| Verificações | Só o número de produtos ou de problemas | Produtos e problemas completos | Uma comparação mostra o que entrou, o que ficou de fora e por quê |
| Importador | Várias cópias da mesma verificação, ou um `except Exception` | Cada motivo sai de um só lugar | Quem lê segue uma linha do arquivo até uma das duas listas sem precisar voltar |
| Regras do produto | O importador verifica de novo o formato do SKU ou os limites | Ele usa os erros de `Product` | Ele captura só `ValueError`, e um erro inesperado continua visível |

## Extensões

1. Um nome pode ter uma quebra de linha entre aspas, e então um registro ocupa duas linhas do arquivo. Que número o seu importador dá a um problema nesse registro? Ele é útil para a pessoa?
2. Um SKU aparece duas vezes, mas a primeira linha é recusada por causa da quantidade. A segunda deve ser aceita? Decida e escreva o teste.
3. Uma linha tem texto nas duas células de número. Quantos problemas a lista tem para essa linha? Escreva um teste para o comportamento atual e diga o que mudaria se a loja pedisse todos eles.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
