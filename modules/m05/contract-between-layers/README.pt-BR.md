# Contratos entre camadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Executar um mesmo conjunto de testes contra um fake e a implementação real

## Pré-requisitos

[Testar uma API pequena](../api-tests/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

No M04, um fake ficou no lugar da dependência real. Isso só funciona enquanto o fake se comporta como a real. Se eles ficarem diferentes, os testes que usam o fake passam, e o programa falha.

Um contrato é o que o código que usa uma parte pode esperar dela: quais métodos existem, o que devolvem e quais erros geram. Um teste de contrato confere só isso. Você o escreve uma vez e o executa contra todas as implementações, o fake e a real. Se ele passa para as duas, o fake merece confiança nos outros testes, em tudo o que o contrato confere.

A ferramenta você já conhece do M03: uma fixture com parâmetros, em que cada parâmetro é uma implementação. Os testes não sabem qual receberam.

## Exemplos

Os alertas do Stockroom precisam de um histórico: `record` guarda que um produto teve um alerta em um dia, e `was_sent` diz se ele teve. `SqliteHistory` é o real. O fake daqui tem um erro de propósito:

```python
# practice/m05/contract-between-layers/example/test_history_contract.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.database import SqliteHistory

FRIDAY = date(2027, 1, 15)
SATURDAY = date(2027, 1, 16)


class FakeHistory:
    # Wrong on purpose: it forgets the day.
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return sku in self.sent

    def record(self, sku, day):
        self.sent.add(sku)


@pytest.fixture(params=["fake", "sqlite"])
def history(request):
    if request.param == "fake":
        yield FakeHistory()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteHistory(connection)


def test_recorded_alert_was_sent(history):
    history.record("CAB-001", FRIDAY)
    sent = history.was_sent("CAB-001", FRIDAY)
    assert sent is True


def test_alert_counts_only_for_its_day(history):
    history.record("CAB-001", FRIDAY)
    sent = history.was_sent("CAB-001", SATURDAY)
    assert sent is False
```

```bash
python -m pytest -q --tb=short practice/m05/contract-between-layers/example
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m05/contract-between-layers/example
..F.                                                                     [100%]
=================================== FAILURES ===================================
___________________ test_alert_counts_only_for_its_day[fake] ___________________
practice/m05/contract-between-layers/example/test_history_contract.py:44: in test_alert_counts_only_for_its_day
    assert sent is False
E   assert True is False
=========================== short test summary info ============================
FAILED practice/m05/contract-between-layers/example/test_history_contract.py::test_alert_counts_only_for_its_day[fake]
1 failed, 3 passed in 0.03s
```

O mesmo teste passa com `[sqlite]` e falha com `[fake]`. O nome da falha diz qual lado está errado: o fake responde que o alerta de sexta também foi enviado no sábado. Com este fake, os alertas não enviam nada no sábado, mas o programa real envia. Um teste que esperasse nenhuma mensagem no sábado passaria aqui e estaria errado.

A correção é no fake: guardar o par `(sku, day)` em vez de só o `sku`.

## Erros comuns

Mudar o teste de contrato para o fake passar: primeiro decida qual comportamento é o certo, e aqui quem decide é o real. Testar detalhes de um lado, como as tabelas ou o atributo `sent`: isso não faz parte do contrato. Escrever `if` no teste para cada implementação: se elas devem se comportar de formas diferentes, não é um só contrato. Confiar em um fake naquilo que o contrato não confere: acrescente antes o caso ao contrato.

## Segurança

Execute o lado real contra algo que o teste cria, como o SQLite na memória. Quando o lado real é um serviço de outra empresa, um teste de contrato pode custar dinheiro ou mudar dados, então use só o ambiente de testes que a empresa oferece.

## Atividade guiada

`Stock` guarda os produtos na memória, e `SqliteStock` promete as mesmas operações e os mesmos erros. Isso faz de `Stock` um bom fake para testes que precisam de um estoque, mas não de um banco. Na pasta start, os testes são executados só contra `Stock`:

```python
# practice/m05/contract-between-layers/start/test_stock_contract.py
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


@pytest.fixture
def stock():
    return Stock()


def test_repeated_sku_is_refused(stock):
    stock.add(CABLE)
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(CABLE)


def test_products_are_in_sku_order(stock):
    stock.add(MOUSE)
    stock.add(CABLE)
    assert stock.products() == [CABLE, MOUSE]


def test_refused_order_changes_nothing(stock):
    stock.add(CABLE)
    stock.add(MOUSE)
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.products() == [CABLE, MOUSE]
```

Execute o verificador e veja quais defeitos passam sem ser encontrados:

```bash
python practice/check.py m05/contract-between-layers
```

Mude só a fixture e os imports, para que os três testes sejam executados contra as duas implementações. Não copie nenhum teste. Depois responda: quais destes itens pertencem ao contrato das duas?

1. Um SKU desconhecido gera `UnknownProduct`.
2. Os produtos continuam lá depois que a conexão fecha.
3. A tabela recusa uma quantidade negativa.

Compare com a [resposta](../answers/README.pt-BR.md#contratos-entre-camadas).

## Resumo

Execute os mesmos testes contra o fake e a implementação real. Uma diferença aparece como uma falha com o nome do lado, antes que o fake possa esconder um defeito.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Testar uma API pequena](../api-tests/README.pt-BR.md) · [Próxima: Testes de integração rápidos e confiáveis](../reliable-integration/README.pt-BR.md)
