# Arquivos temporários com tmp_path

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Testar código que lê e grava arquivos sem tocar em dados reais

## Pré-requisitos

[Compartilhar fixtures com conftest.py](../conftest/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um teste que grava em um lugar fixo, como `stock.json` na pasta atual, pode substituir um arquivo real. Além disso, ele deixa o arquivo para trás, e a próxima execução já não começa do zero.

O pytest já oferece uma fixture para isso: `tmp_path`. Ela dá a cada teste uma pasta nova e vazia, como um objeto `Path` da biblioteca padrão do Python. Com `tmp_path / "stock.json"` você obtém o caminho de um arquivo dentro dela.

Para isso funcionar, o código precisa aceitar o caminho como argumento. No Stockroom, `save(stock, path)` grava um estoque em um arquivo JSON, e `load(path)` o lê de volta.

## Exemplos

```python
# practice/m03/tmp-path/example/test_files.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save


def test_save_replaces_the_file(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("old content", encoding="utf-8")
    save(Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)]), path)
    assert load(path).get("CAB-001").quantity == 10


def test_load_refuses_a_broken_file(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("not json", encoding="utf-8")
    with pytest.raises(ValueError, match="stock.json is not a valid stock file"):
        load(path)


def test_each_test_starts_with_an_empty_folder(tmp_path):
    assert list(tmp_path.iterdir()) == []
```

Os dois primeiros testes usam o mesmo nome de arquivo, e nenhum vê o arquivo do outro. Para testar um arquivo inválido, escreva você mesmo o texto dele: assim o teste mostra o que há de errado.

```bash
python -m pytest -q practice/m03/tmp-path/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m03/tmp-path/example
...                                                                      [100%]
3 passed in 0.02s
```

O terceiro teste confirma que a pasta dele está vazia, embora dois testes já tenham gravado arquivos.

## Erros comuns

Conferir só que o arquivo existe: um arquivo vazio também passaria. Comparar só o que `load` devolve: se `save` e `load` cometem o mesmo erro, ou se um desfaz o que o outro fez, o arquivo pode estar errado e o teste continua passando. Deixar de fora `encoding="utf-8"` ao ler ou gravar texto: o resultado pode depender do sistema. Montar o caminho com texto e barras: `tmp_path / "name"` funciona em qualquer sistema.

## Segurança

Por padrão, o pytest guarda as pastas temporárias das três últimas execuções, para você poder olhar um arquivo depois de uma falha. É mais um motivo para não colocar dados reais em um teste. Não aponte a opção `--basetemp` para uma pasta com arquivos seus: o pytest apaga essa pasta antes de começar.

## Atividade guiada

Este teste compara só a quantidade:

```python
# practice/m03/tmp-path/start/test_storage.py
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save

MOUSE = Product("MOU-001", "Ratón óptico", quantity=8, reorder_point=5)


def test_load_returns_what_was_saved(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([MOUSE]), path)
    assert load(path).get("MOU-001").quantity == 8
```

O verificador mostra dois defeitos que ele não encontra. Em um, `save` sempre grava 0 como ponto de reposição. No outro, grava as letras com acento como códigos, e o arquivo fica difícil de ler para uma pessoa:

```bash
python practice/check.py m03/tmp-path
```

Mude o teste para comparar o produto inteiro e acrescente um segundo teste para os acentos. Por que `load` não ajuda a encontrar o segundo defeito? Compare com a [resposta](../answers/README.pt-BR.md#arquivos-temporários-com-tmp_path).

## Resumo

`tmp_path` dá a cada teste a própria pasta vazia. Passe o caminho para o código, compare todos os dados e leia o próprio arquivo quando o conteúdo dele faz parte da regra.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Compartilhar fixtures com conftest.py](../conftest/README.pt-BR.md) · [Próxima: Fábricas de dados](../data-factories/README.pt-BR.md)
