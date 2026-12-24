# Arquivos e importação de CSV

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Testar um importador com arquivos válidos, malformados e parcialmente válidos

## Pré-requisitos

[Escolher o nível do teste](../choosing-the-level/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um arquivo CSV é um arquivo de texto com um registro por linha e vírgulas entre os valores. As pessoas o editam à mão e em planilhas, então um importador recebe arquivos com erros. Há três tipos de arquivo para testar:

- Válido: cada linha vira um produto.
- Malformado: o arquivo inteiro não faz sentido, por exemplo porque falta uma coluna. O importador o recusa com um erro.
- Parcialmente válido: algumas linhas estão boas e outras não. Este tipo é fácil de esquecer nos testes.

Para um arquivo parcialmente válido, o importador precisa de uma decisão. No Stockroom, `read_products(path)` mantém as linhas boas e informa as outras. Ele devolve um objeto com duas listas: `products` e `problems`, esta com a linha e o motivo de cada linha ruim. Um teste precisa olhar as duas. Se uma linha boa sumir sem um problema na lista, ninguém vai saber.

## Exemplos

Cada teste escreve o próprio arquivo, e assim quem lê vê juntos o conteúdo e o resultado esperado:

```python
# practice/m05/files-and-csv/example/test_import.py
import pytest

from stockroom.importer import read_products
from stockroom.rules import Product

HEADER = "sku,name,quantity,reorder_point\n"


@pytest.fixture
def csv_file(tmp_path):
    return tmp_path / "products.csv"


def test_valid_file(csv_file):
    csv_file.write_text(HEADER + "CAB-001,USB cable,10,4\n", encoding="utf-8")
    result = read_products(csv_file)
    assert result.products == [Product("CAB-001", "USB cable", quantity=10, reorder_point=4)]
    assert result.problems == []


def test_file_with_missing_columns_is_refused(csv_file):
    csv_file.write_text("sku,name\nCAB-001,USB cable\n", encoding="utf-8")
    with pytest.raises(ValueError, match="products.csv must have the columns"):
        read_products(csv_file)


def test_row_with_a_bad_quantity_is_reported(csv_file):
    csv_file.write_text(HEADER + "MOU-001,Mouse,three,5\n", encoding="utf-8")
    result = read_products(csv_file)
    assert result.products == []
    assert result.problems == ["line 2: quantity must be a whole number"]
```

```bash
python -m pytest -q practice/m05/files-and-csv/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m05/files-and-csv/example
...                                                                      [100%]
3 passed in 0.02s
```

No último teste, o problema está na linha 2, porque a linha 1 é o cabeçalho. O número faz parte do resultado: uma pessoa o usa para encontrar e corrigir a linha.

## Erros comuns

Guardar o arquivo de teste em uma pasta longe do teste: quem lê precisa abrir dois arquivos para entender um caso. Conferir só quantos produtos entraram: isso não diz quais. Usar uma única linha ruim, no fim do arquivo: o teste não mostra o que acontece com as linhas depois dela. Esquecer o cabeçalho ao escrever o arquivo: o importador recusa o arquivo inteiro, por um motivo que não é o testado.

## Segurança

Nunca use como exemplo um arquivo real de uma empresa ou de clientes. Escreva algumas linhas inventadas que mostrem o mesmo problema.

## Atividade guiada

Este teste já tem um arquivo parcialmente válido:

```python
# practice/m05/files-and-csv/start/test_partial_file.py
from stockroom.importer import read_products

HEADER = "sku,name,quantity,reorder_point\n"


def test_bad_row_is_reported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(
        HEADER
        + "CAB-001,USB cable,10,4\n"
        + "MOU-001,Mouse,three,5\n",
        encoding="utf-8")
    result = read_products(path)
    assert len(result.products) == 1
    assert len(result.problems) == 1
```

Mesmo assim, o verificador planta três defeitos, e o teste não encontra nenhum:

```bash
python practice/check.py m05/files-and-csv
```

Mude o arquivo e o resultado esperado até encontrar os três. Pense em onde a linha ruim deve ficar, no que a pessoa que recebe o problema precisa ler e no que deve acontecer quando um SKU aparece duas vezes no arquivo. Compare com a [resposta](../answers/README.pt-BR.md#arquivos-e-importação-de-csv).

## Resumo

Teste um importador com um arquivo válido, um malformado e um parcialmente válido. No último, coloque as linhas ruins entre linhas boas e compare tanto o que entrou quanto o que foi informado.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Escolher o nível do teste](../choosing-the-level/README.pt-BR.md) · [Próxima: Um banco SQLite isolado](../sqlite-isolation/README.pt-BR.md)
