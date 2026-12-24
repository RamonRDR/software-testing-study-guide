# Isolated SQLite Persistence

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Testar a persistência em SQLite com banco isolado, restrições e rollback

## Nível

Mid-level. Reserve de 2 a 3 horas.

## Pré-requisitos

[Um banco SQLite isolado](../../modules/m05/sqlite-isolation/README.pt-BR.md) e [Transações e restrições](../../modules/m05/transactions-and-constraints/README.pt-BR.md). A suíte também usa [Compartilhar fixtures com conftest.py](../../modules/m03/conftest/README.pt-BR.md) e [Isolamento e ordem dos testes](../../modules/m03/isolation-and-order/README.pt-BR.md). O ambiente está ativo e o terminal está na pasta `stockroom`.

## Cenário

Até agora, um depósito pequeno guardava o estoque em um arquivo JSON. A partir do mês que vem, dois programas vão usar o mesmo arquivo SQLite: a linha de comando do escritório e um tablet perto das prateleiras. A classe `SqliteStock`, em `stockroom/database.py`, está pronta e promete as mesmas operações e os mesmos erros de `Stock`.

O escritório tem três medos, todos baseados em algo que já aconteceu:

- Alguém recebeu 200 unidades, o programa disse que estava tudo certo, e na manhã seguinte as unidades não estavam lá.
- Um pedido com vários produtos falhou no meio, e os primeiros produtos já tinham saído do estoque.
- Outro programa escreveu direto no arquivo e deixou um produto com quantidade negativa.

Você vai escrever a suíte que responde a esses medos antes da mudança. Já existe um arquivo com quatro testes. Eles passam, e nenhum responde a qualquer um dos três.

## Requisitos

1. Cada teste tem o próprio banco, em um arquivo dentro de `tmp_path`, criado pelo esquema de `SqliteStock`. Nenhuma conexão fica aberta, mesmo quando um teste falha.
2. Os testes passam em qualquer ordem, e cada um também passa sozinho.
3. Para adicionar, receber, retirar e para um pedido com vários produtos, um teste prova que o resultado foi salvo, lendo-o por outra conexão.
4. A mudança de um produto deixa os outros produtos como estavam.
5. Um pedido que falha depois de mudar um produto deixa todas as quantidades como estavam, tanto para a conexão que tentou quanto para as outras.
6. Um SKU repetido e um produto desconhecido são recusados com os mesmos erros de `Stock`, e o produto já salvo não muda.
7. Cada restrição da tabela `products` tem um teste em que o valor ruim chega à tabela: `PRIMARY KEY`, o `NOT NULL` do nome e os dois `CHECK`.
8. A suíte passa no código original, nas duas ordens, e encontra os sete defeitos plantados.
9. Você muda apenas os arquivos de `practice/m09/isolated-sqlite-persistence/start`.

## Como começar

O arquivo que você recebeu:

```python
# practice/m09/isolated-sqlite-persistence/start/test_sqlite_stock.py
import sqlite3

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product

connection = sqlite3.connect(":memory:")
stock = SqliteStock(connection)


def test_add_and_read():
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    assert stock.get("CAB-001").quantity == 10


def test_receive():
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_refused_order():
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 99})
    assert stock.get("CAB-001").quantity == 15


def test_negative_quantity():
    with pytest.raises(ValueError):
        stock.add(Product("KEY-001", "Keyboard", quantity=-1, reorder_point=2))
```

1. Execute o verificador, como na próxima seção. Antes de procurar qualquer defeito, ele recusa a suíte. Leia o motivo.
2. Para cada um dos quatro testes, anote do que ele precisa dos anteriores. Depois anote a qual dos três medos o nome dele parece responder, e por que não responde.
3. Leia `SCHEMA` e os métodos de `SqliteStock`. Marque cada `with self._connection:`. Cada um é uma promessa de salvar tudo ou nada.
4. Crie as fixtures do caminho, da conexão e do estoque. Quando os quatro testes passarem nas duas ordens, execute o verificador de novo: agora ele mostra os defeitos.
5. Cuide de um medo por vez. Para o primeiro, decida como um teste pode ver o que o tablet veria.

Dois arquivos de testes são mais fáceis de ler do que um: o que é salvo e o que é recusado. Um `conftest.py` na mesma pasta compartilha as fixtures.

## Confira seu trabalho

```bash
python practice/check.py m09/isolated-sqlite-persistence
```

O verificador executa a suíte do primeiro teste ao último, depois do último ao primeiro, e só então planta os defeitos. Um defeito que continua `MISSED` aqui costuma significar uma de duas coisas: o teste lê pela conexão que fez a mudança, ou a operação falha antes de mudar qualquer coisa.

O verificador não consegue ver se:

- a restrição do ponto de reposição e a do nome são testadas. Nenhum defeito plantado as remove;
- uma conexão fica aberta. No Windows isso aparece mais cedo, porque um arquivo aberto não pode ser apagado;
- o pedido recusado é conferido dos dois lados, como pede o requisito 5.

No fim, compare com a [solução](solution/README.pt-BR.md).

## Rubrica

| Critério | Precisa melhorar | Bom | Excelente |
|---|---|---|---|
| Isolamento | Os testes compartilham uma conexão ou precisam de uma ordem | Um arquivo e uma conexão para cada teste, fechada pela fixture | Cada fixture tem uma tarefa, e os testes pedem só o que usam |
| Prova de que os dados foram salvos | O resultado é lido pela mesma conexão | Outra conexão lê o arquivo | Um teste fecha a primeira conexão antes de abrir a segunda, como no uso real |
| Rollback | A operação falha no primeiro passo | Um produto muda antes do erro, e a quantidade dele é verificada | O teste olha a conexão que falhou e uma outra, e sabe dizer o que cada uma vê |
| Restrições | O valor ruim para em `Product` | O valor chega à tabela por SQL, e a mensagem é verificada | Cada caso quebra uma só restrição |
| Nível dos testes | A suíte repete com um banco todos os casos de `tests/test_rules.py` | Só é testado aqui o que o banco pode quebrar | Quem escreveu sabe dizer, para cada teste, que risco precisa de um arquivo de verdade |

## Extensões

1. Um pedido também pode falhar porque um SKU não existe, ou porque uma quantidade é inválida. O rollback é o mesmo? Teste isso sem escrever o mesmo teste três vezes.
2. `SqliteHistory` registra os alertas no mesmo arquivo. Nenhum dos testes do projeto verifica se um alerta continua lá depois que a conexão fecha. Escreva esse teste. Como você sabe que ele pode falhar?
3. O que o escritório vê se receber unidades exatamente enquanto o tablet está salvando? Escreva um teste que não espere e não dependa de sorte.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
