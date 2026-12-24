# Ler um traceback

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Localizar a origem de uma falha em um traceback com várias chamadas e causas

## Pré-requisitos

[Testes de integração rápidos e confiáveis](../../../modules/m05/reliable-integration/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um traceback é a lista das chamadas que estavam abertas quando uma exceção foi lançada. Cada passo mostra um arquivo, o número da linha e o código dela. O primeiro passo é o seu teste, o último é a linha que lançou a exceção, e a linha com `E` diz o que aconteceu.

Às vezes há duas exceções, uma depois da outra. Isso acontece quando o código captura um erro e outro é lançado. Uma frase entre elas diz qual é a relação:

- "The above exception was the direct cause of the following exception": o código escreveu `raise ... from error`, para explicar o primeiro problema com palavras melhores.
- "During handling of the above exception, another exception occurred": o código que tratava o primeiro problema lançou um erro próprio. Muitas vezes é um segundo defeito.

Nos dois casos, a primeira exceção aparece em cima, a partir do `try` que a capturou, e não do seu teste. A última linha conta o que o programa disse no fim. A origem está acima daquela frase.

## Exemplos

A versão anterior de um programa salvava a quantidade como texto, `"10"`. Este teste carrega um arquivo assim com `load`:

```python
# practice/m06/reading-tracebacks/example/test_old_file.py
import json

from stockroom.storage import load


def write_old_file(path):
    """Write the products as the previous version of the program did."""
    product = {"sku": "CAB-001", "name": "USB cable", "quantity": "10", "reorder_point": 4}
    path.write_text(json.dumps([product]), encoding="utf-8")


def test_a_file_of_the_previous_version_loads(tmp_path):
    path = tmp_path / "stock.json"
    write_old_file(path)
    assert load(path).get("CAB-001").quantity == 10
```

```bash
python -m pytest -q --tb=short practice/m06/reading-tracebacks/example
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m06/reading-tracebacks/example
F                                                                        [100%]
=================================== FAILURES ===================================
__________________ test_a_file_of_the_previous_version_loads ___________________
stockroom/storage.py:22: in load
    return Stock(Product(**item) for item in items)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
stockroom/stock.py:12: in __init__
    for product in products:
stockroom/storage.py:22: in <genexpr>
    return Stock(Product(**item) for item in items)
                 ^^^^^^^^^^^^^^^
stockroom/rules.py:26: in __post_init__
    _require_whole_number("quantity", self.quantity, minimum=0)
stockroom/rules.py:38: in _require_whole_number
    raise TypeError(f"{field} must be a whole number")
E   TypeError: quantity must be a whole number

The above exception was the direct cause of the following exception:
practice/m06/reading-tracebacks/example/test_old_file.py:16: in test_a_file_of_the_previous_version_loads
    assert load(path).get("CAB-001").quantity == 10
           ^^^^^^^^^^
stockroom/storage.py:24: in load
    raise ValueError(f"{path.name} is not a valid stock file") from error
E   ValueError: stock.json is not a valid stock file
=========================== short test summary info ============================
FAILED practice/m06/reading-tracebacks/example/test_old_file.py::test_a_file_of_the_previous_version_loads
1 failed in 0.03s
```

Leia em três movimentos:

1. **O fim.** "stock.json is not a valid stock file". É verdade, mas não diz o que há de errado no arquivo.
2. **A frase do meio.** É uma causa direta, então o motivo está acima.
3. **O fim da parte de cima.** "quantity must be a whole number", lançada em `rules.py`, linha 38. O passo anterior mostra qual valor estava sendo conferido: `self.quantity`.

A linha que lançou a exceção nem sempre é a linha com o defeito. Aqui `rules.py` está certo ao recusar um texto. O valor errado veio do arquivo, escrito por `write_old_file`.

## Erros comuns

Ler só a última linha e procurar o problema em `storage.py`. Mudar a linha que lançou a exceção só porque o traceback aponta para ela: primeiro pergunte de onde veio o valor ruim. Esconder o motivo no seu próprio código: uma exceção nova sem `from error` ainda mostra a primeira, mas como um acidente durante o tratamento, e não como a causa.

## Segurança

Um traceback pode mostrar valores e caminhos de pastas. Antes de colar um em lugar público, leia-o e retire dados de pessoas, senhas e nomes das suas pastas.

## Atividade guiada

Este arquivo escreve uma linha para cada SKU de uma lista, e o teste dele falha:

```python
# practice/m06/reading-tracebacks/start/test_stock_lines.py
from stockroom.rules import Product
from stockroom.stock import Stock, UnknownProduct


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def read_skus(text):
    """Return the SKUs of a list separated by commas."""
    return text.split(",")


def stock_lines(stock, skus):
    """Return one line for each SKU, also for the unknown ones."""
    lines = []
    for sku in skus:
        try:
            lines.append(f"{sku}: {stock.get(sku).quantity} units")
        except UnknownProduct as error:
            lines.append("not found: " + error)
    return lines


def test_one_line_for_each_sku():
    skus = read_skus("CAB-001, MOU-001")
    assert stock_lines(make_stock(), skus) == ["CAB-001: 10 units", "MOU-001: 3 units"]
```

```bash
python -m pytest -q --tb=short practice/m06/reading-tracebacks/start
```

Antes de mudar qualquer coisa, responda com o traceback:

1. Qual exceção veio primeiro, e em que arquivo ela foi lançada?
2. O que a frase entre as duas exceções diz a você?
3. Há dois defeitos. Em que função está cada um?

Depois corrija os dois e escreva um teste para um SKU que não está no estoque. Qual defeito continuaria escondido sem esse teste novo? Compare com a [resposta](../answers/README.pt-BR.md#ler-um-traceback).

## Resumo

Comece pelo fim para saber o que aconteceu e suba para achar onde começou. Quando há duas exceções, a origem está na primeira.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Depurar com pdb](../debugging-with-pdb/README.pt-BR.md)
