# Quiz Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nível:** Mid-level

**Como usar.** Responda às 12 questões antes de abrir as respostas. A comparação é exata: a letra, verdadeiro ou falso, ou o mesmo texto. Um resultado não certifica um nível. Ele mostra quais aulas reler.

## Questão 1

`quiz-mid-01` · Dificuldade: difícil

`notify` começa com esta linha: `skus = [sku for sku in stock.to_restock() if not history.was_sent(sku, today)]`. Quando a lista está vazia, ela devolve `[]` e não envia nada. O mouse precisa de reposição. O que este código imprime?

```python
from datetime import date
from unittest.mock import Mock

from stockroom.alerts import notify
from stockroom.rules import Product
from stockroom.stock import Stock

stock = Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])
history = Mock()
send = Mock()
result = notify(stock, send, history, date(2027, 1, 15))
print(len(result), send.call_count)
```

Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.

## Questão 2

`quiz-mid-02` · Dificuldade: fácil

A fixture `connection` abre um banco de dados na memória. Que tipo de dublê é `send` neste teste?

```python
from datetime import date

from stockroom.alerts import notify
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock


def test_the_subject_counts_the_products(connection):
    subjects = []

    def send(subject, text):
        subjects.append(subject)

    stock = Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])
    notify(stock, send, SqliteHistory(connection), date(2027, 1, 15))
    assert subjects == ["Products to restock: 1"]
```

- a) Um spy, porque anota as chamadas e o teste lê as anotações
- b) Um stub, porque dá à função uma resposta fixa
- c) Um fake, porque entrega a mensagem de um jeito mais simples
- d) Um mock, porque o teste pergunta a ele se uma chamada ocorreu

## Questão 3

`quiz-mid-03` · Dificuldade: média

Esta é uma parte de `cli.py`. Um teste do comando `import` quer substituir `read_products`, para que nenhum arquivo seja lido. De qual alvo o `patch` precisa?

```python
# stockroom/cli.py
from stockroom.importer import read_products


def _import(stock, options):
    result = read_products(options.file)
    ...
```

- a) `"stockroom.importer.read_products"`
- b) `"stockroom.cli.importer.read_products"`
- c) `"stockroom.cli._import.read_products"`
- d) `"stockroom.cli.read_products"`

## Questão 4

`quiz-mid-04` · Dificuldade: fácil

`new_reference` devolve um texto como `ORD-20270115-0427`, com a data de `clock` e um número de `rng`. Este teste passa em qualquer dia e em toda execução.

```python
import random
from datetime import date

from stockroom.references import new_reference


def fixed_day():
    return date(2027, 1, 15)


def test_the_same_seed_gives_the_same_reference():
    first = new_reference(clock=fixed_day, rng=random.Random(7))
    second = new_reference(clock=fixed_day, rng=random.Random(7))
    assert first == second
```

Verdadeiro ou falso?

## Questão 5

`quiz-mid-05` · Dificuldade: difícil

As unidades recebidas ontem não estão no banco hoje. O código perdeu o bloco que o comentário cita. Qual teste encontra esse defeito?

```python
class SqliteStock:
    ...

    def receive(self, sku, amount):
        """Add units to one product."""
        # The correct code has "with self._connection:" around this line.
        self._save(rules.receive(self.get(sku), amount))
```

- a) Receber unidades e depois lê-las com a mesma conexão ao arquivo
- b) Receber unidades e depois lê-las com uma segunda conexão ao arquivo
- c) Conferir `rules.receive` na memória com a menor quantidade e outras maiores
- d) Trocar a conexão por um mock e conferir que `execute` foi chamado

## Questão 6

`quiz-mid-06` · Dificuldade: média

`remove_all` trabalha dentro de uma transação, um grupo de mudanças que é salvo por completo ou não é salvo. O que este código imprime?

```python
import sqlite3
from contextlib import closing

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product

with closing(sqlite3.connect(":memory:")) as connection:
    stock = SqliteStock(connection)
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    stock.add(Product("MOU-001", "Mouse", quantity=3, reorder_point=5))
    try:
        stock.remove_all({"CAB-001": 4, "MOU-001": 5})
    except InsufficientStock:
        print(stock.get("CAB-001").quantity)
```

Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.

## Questão 7

`quiz-mid-07` · Dificuldade: média

O cabo tem 10 unidades. Um teste chama `main` para retirar 99 delas e depois lê `capsys.readouterr()`. O que ele deve esperar?

```python
def main(arguments=None):
    """Run one command. Return 0, or 1 when the stock refuses it."""
    options = _parser().parse_args(arguments)
    with closing(sqlite3.connect(options.db)) as connection:
        try:
            return options.run(SqliteStock(connection), options)
        except (InsufficientStock, UnknownProduct, ValueError, OSError) as error:
            print(f"error: {error}", file=sys.stderr)
            return 1
```

- a) O valor de retorno 1, a mensagem em `err` e nada em `out`
- b) O valor de retorno 1, a mensagem em `out` e nada em `err`
- c) A exceção `InsufficientStock`, capturada com `pytest.raises`
- d) O código de saída 2 do `argparse` e o uso correto em `err`

## Questão 8

`quiz-mid-08` · Dificuldade: média

`read_products` guarda as linhas boas, relata as outras e recusa um SKU que já apareceu no arquivo. O que há em `result`?

```python
def test_a_file_with_good_and_bad_rows(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(
        "sku,name,quantity,reorder_point\n"
        "CAB-001,USB cable,10,4\n"
        "MOU-001,Mouse,three,5\n"
        "CAB-001,Long cable,2,1\n"
        "KEY-001,Keyboard,0,2\n", encoding="utf-8")
    result = read_products(path)
```

- a) Um produto e três problemas
- b) Três produtos e um problema
- c) Dois produtos e dois problemas
- d) Nada, porque a chamada gera `ValueError`

## Questão 9

`quiz-mid-09` · Dificuldade: difícil

Este estoque está vazio. A API responde 404 para um SKU desconhecido, 409 quando não há estoque suficiente e 422 para dados que não são válidos. A menor quantidade válida é 1. O que este código imprime?

```python
from fastapi.testclient import TestClient

from stockroom.api import create_app
from stockroom.stock import Stock

client = TestClient(create_app(Stock()))
response = client.post("/products/CAB-001/removals", json={"amount": 0})
print(response.status_code)
```

Escreva o texto exato, com as mesmas letras maiúsculas e os mesmos espaços.

## Questão 10

`quiz-mid-10` · Dificuldade: difícil

O arquivo contém `[{"sku": "CAB-001"}]`, e `load` falha. O traceback mostra duas exceções. Onde está a origem do problema?

```python
def load(path):
    """Return the stock saved in path."""
    try:
        items = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(items, list):
            raise ValueError("the file must contain a list of products")
        return Stock(Product(**item) for item in items)
    except (ValueError, TypeError) as error:
        raise ValueError(f"{path.name} is not a valid stock file") from error
```

- a) Na primeira exceção: um `ValueError`, porque o texto não é JSON
- b) Na última exceção: um `ValueError`, porque o nome do arquivo está errado
- c) Na última exceção: um segundo defeito, no código que trata a primeira
- d) Na primeira exceção: um `TypeError`, porque faltam campos

## Questão 11

`quiz-mid-11` · Dificuldade: média

Você vai executar `git bisect run` com um teste novo como verificação. Por que o arquivo do teste não pode estar em nenhum commit?

- a) Porque o Git troca os arquivos a cada passo, e um commit antigo não teria o teste
- b) Porque o Git só lê o código de saída do pytest para arquivos que ele não acompanha
- c) Porque o commit com o teste seria o último, e o Git o consideraria ruim
- d) Porque o pytest não encontra testes novos nos arquivos de um commit antigo

## Questão 12

`quiz-mid-12` · Dificuldade: difícil

Uma versão antiga de `remove_all` retirava as unidades de um produto por vez, na ordem do dicionário, e parava na primeira recusa. Este teste de regressão falha nessa versão.

```python
def test_a_refused_order_changes_nothing():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
    with pytest.raises(InsufficientStock):
        stock.remove_all({"MOU-001": 5, "CAB-001": 4})
    assert stock.get("CAB-001").quantity == 10
```

Verdadeiro ou falso?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Respostas](answers/README.pt-BR.md)
