# Escolher o nível do teste

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher entre teste unitário e de integração pelo risco que cada um cobre

## Pré-requisitos

[Quando há mocks demais](../../../modules/m04/too-many-mocks/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`. O ambiente do M00 já tem tudo para este módulo. Ele inclui o FastAPI, que só a aula sobre APIs usa.

## Conceitos

Um teste unitário confere uma regra sozinha, na memória. Um teste de integração confere que duas ou mais partes funcionam juntas: o código e um arquivo, o código e um banco de dados, um comando e as regras por trás dele.

Nenhum é melhor. Cada um cobre um risco diferente. Antes de escrever o teste, complete esta frase: "Tenho medo de que...".

- "...a regra dê a resposta errada para 4 unidades." O risco está em uma regra. Escreva um teste unitário: ele é rápido, e a falha aponta para um só lugar.
- "...as unidades recebidas não estejam no banco amanhã." O risco está na ligação entre o código e o banco. Só um teste de integração consegue vê-lo, porque a regra pode estar certa e o resultado se perder mesmo assim.

Teste os muitos casos de uma regra no nível unitário. No nível de integração, escreva poucos testes, para aquilo que só existe quando as partes se encontram.

## Exemplos

Um teste de cada nível:

```python
# practice/m05/choosing-the-level/example/test_levels.py
import sqlite3
from contextlib import closing

from stockroom.database import SqliteStock
from stockroom.rules import Product, needs_restock


def test_product_at_its_reorder_point_needs_restock():
    assert needs_restock(Product("CAB-001", "USB cable", quantity=4, reorder_point=4))


def test_received_units_are_still_there_after_reopening(tmp_path):
    path = tmp_path / "stock.db"
    with closing(sqlite3.connect(path)) as connection:
        stock = SqliteStock(connection)
        stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
        stock.receive("CAB-001", 5)

    with closing(sqlite3.connect(path)) as connection:
        assert SqliteStock(connection).get("CAB-001").quantity == 15
```

`SqliteStock` tem os mesmos métodos que `Stock`, mas guarda os produtos em um banco SQLite, que é um único arquivo. `closing` fecha a conexão no fim do bloco. A aula sobre SQLite explica os dois em detalhe. Aqui, repare só que o teste abre o arquivo uma segunda vez, como o programa faria no dia seguinte.

Os outros dois comandos plantam um defeito: `SqliteStock.receive` deixa de salvar as unidades. O primeiro executa os testes das regras, e o segundo, os testes da linha de comando, em que cada comando abre o banco de novo:

```bash
python -m pytest -q practice/m05/choosing-the-level/example
python practice/check.py tests/test_rules.py --show database-does-not-save-receive
python practice/check.py tests/test_cli.py --show database-does-not-save-receive
```

## Resultados esperados

```text
$ python -m pytest -q practice/m05/choosing-the-level/example
..                                                                       [100%]
2 passed in 0.03s
```

Os testes das regras não veem o defeito. Eles estão certos: a regra continua funcionando.

```text
$ python practice/check.py tests/test_rules.py --show database-does-not-save-receive
............................                                             [100%]
28 passed in 0.03s
```

Os testes da linha de comando veem. As unidades recebidas se perderam, então o comando que retira 15 unidades é recusado:

```text
$ python practice/check.py tests/test_cli.py --show database-does-not-save-receive
..F......                                                                [100%]
=================================== FAILURES ===================================
___________________________ test_receive_and_remove ____________________________
suite/test_cli.py:44: in test_receive_and_remove
    assert run("remove", "CAB-001", "15") == (0, "CAB-001 now has 0 units\n", "")
E   AssertionError: assert (1, '', 'erro... remove 15\n') == (0, 'CAB-001 ... units\n', '')
E     
E     At index 0 diff: 1 != 0
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED suite/test_cli.py::test_receive_and_remove - AssertionError: assert (1...
1 failed, 8 passed in 0.09s
```

Repare também no custo. A primeira suíte diz que a culpa não é de uma regra. A segunda diz que algo está errado, mas a mensagem fala do código de saída de `remove`, e a causa está em `receive`.

## Erros comuns

Repetir todos os casos de uma regra passando pelo banco: a suíte fica lenta e não encontra nada de novo. Trocar o banco por um dublê em um teste sobre salvar: o dublê elimina exatamente o risco que você queria cobrir. Escolher o nível pela pasta ou pelo costume: escolha pela frase sobre o risco.

## Segurança

Um teste de integração toca em algo real. Use só arquivos e bancos que o próprio teste criou, nunca uma cópia de dados reais.

## Atividade guiada

Parte 1. Para cada defeito plantado, anote sua previsão antes de executar qualquer coisa: qual suíte o encontra, `tests/test_rules.py`, `tests/test_database.py` ou as duas?

1. `restock-ignores-reorder-point`: um produto no ponto de reposição não precisa de reposição.
2. `remove-rejects-last-unit`: `remove` se recusa a esvaziar o estoque.
3. `database-products-unordered`: o banco devolve os produtos na ordem em que foram acrescentados.

Depois confira. Estes são os comandos para o primeiro defeito; troque o nome para os outros:

```bash
python practice/check.py tests/test_rules.py --show restock-ignores-reorder-point
python practice/check.py tests/test_database.py --show restock-ignores-reorder-point
```

No defeito que as duas suítes encontram, qual relatório leva você mais depressa à causa?

Parte 2. Escolha o nível para cada risco e diga o motivo:

1. Um preço com desconto é arredondado do jeito errado.
2. Um nome de produto com acento volta diferente do arquivo.
3. O programa lê uma coluna do arquivo CSV como se fosse outra.

Compare com a [resposta](../answers/README.pt-BR.md#escolher-o-nível-do-teste).

## Resumo

Primeiro dê nome ao risco. Se ele está dentro de uma regra, escreva um teste unitário. Se só existe quando duas partes se encontram, escreva um teste de integração, e mantenha poucos deles.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Arquivos e importação de CSV](../files-and-csv/README.pt-BR.md)
