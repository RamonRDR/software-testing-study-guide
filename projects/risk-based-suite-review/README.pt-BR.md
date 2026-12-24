# Risk-Based Suite Review

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar uma suíte e defender uma estratégia de testes baseada em risco e custo

## Nível

Senior. Reserve de três a quatro horas, e pelo menos uma delas para a escrita.

## Pré-requisitos

[Uma estratégia de testes por risco](../../modules/m08/risk-based-strategy/README.pt-BR.md), [Revisar testes](../../modules/m08/reviewing-tests/README.pt-BR.md) e [Manter e remover testes](../../modules/m08/test-maintenance/README.pt-BR.md). Você também usa [Valores-limite](../../modules/m02/boundary-values/README.pt-BR.md), [Quando há mocks demais](../../modules/m04/too-many-mocks/README.pt-BR.md), [Contratos entre camadas](../../modules/m05/contract-between-layers/README.pt-BR.md) e [Refatorar com testes](../../modules/m08/refactoring-with-tests/README.pt-BR.md). Tenha o ambiente ativo e o terminal na pasta `stockroom`.

## Cenário

Uma loja virtual fictícia pede que você revise a suíte abaixo antes de um período de muito movimento. Ela tem 16 casos, todos verdes, e a equipe se sente segura. A pessoa responsável pela loja quer um texto curto que diga o que está protegido, o que não está e por que o tempo foi usado onde foi.

```python
# practice/m09/risk-based-suite-review/start/test_labels.py
import pytest

from stockroom.labels import label
from stockroom.rules import Product


@pytest.mark.parametrize(("name", "text"), [
    ("USB cable", "001 USB CABLE"),
    ("Mouse", "001 MOUSE"),
    ("Keyboard", "001 KEYBOARD"),
    ("USB hub", "001 USB HUB"),
])
def test_shelf_label(name, text):
    assert label(Product("CAB-001", name, quantity=10, reorder_point=4)) == text


def test_box_label():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert label(cable, f=1) == "001 USB CABLE x10"
```

```python
# practice/m09/risk-based-suite-review/start/test_orders.py
import pytest

from stockroom.orders import decide_order
from stockroom.rules import Product

CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.parametrize("amount", [1, 2, 3, 4, 5, 6])
def test_paid_order_ships(amount):
    assert decide_order(CABLE, amount, paid=True, backorder_allowed=False) == "ship"


def test_unpaid_order_is_held():
    assert decide_order(CABLE, 3, paid=False, backorder_allowed=False) == "hold"


def test_large_order_is_rejected():
    assert decide_order(CABLE, 500, paid=True, backorder_allowed=False) == "reject"
```

```python
# practice/m09/risk-based-suite-review/start/test_stock.py
from unittest import mock

import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_remove(stock):
    stock.remove("CAB-001", 3)
    assert stock._products["CAB-001"].quantity == 7


def test_remove_calls_the_rule(stock):
    with mock.patch("stockroom.rules.remove") as remove:
        stock.remove("CAB-001", 3)
    remove.assert_called_once()


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10
```

Isto é o que você descobriu ao conversar com a equipe:

1. **Pedidos com vários produtos.** O programa de vendas os envia ao banco de dados, `SqliteStock`. No mês passado, dois pedidos recusados deixaram o estoque errado, e ninguém soube até a contagem, três semanas depois.
2. **Caixas para o fornecedor.** `boxes_to_order` foi reescrita neste mês. Uma caixa a menos interrompe a embalagem por dias. Uma caixa a mais só ocupa espaço.
3. **Decisão sobre um pedido.** `decide_order` não muda há dois anos. Um pedido sem pagamento que é enviado é dinheiro perdido. Em uma promoção, a loja costuma vender as últimas unidades, e um pedido recusado por engano é uma venda que ninguém sabe que se perdeu.
4. **Etiquetas.** O código é antigo e não muda. Quem está na prateleira vê na hora uma etiqueta errada.
5. **Estoque em memória.** O tablet do depósito usa `Stock`. Um colega está mudando a estrutura de `stock.py` nesta semana, sem mudar o que ele faz. A nova versão está pronta, e dois testes da suíte falham com ela.
6. **Previsão.** `days_left` aparece em uma tela. Ninguém decide nada com ela.

Duas pessoas leem cada mudança na suíte, então a equipe aceita no máximo 12 casos até a próxima revisão, daqui a três meses.

## Requisitos

1. Revise cada teste dos três arquivos. Para cada um, escreva o que ele protege e uma decisão: manter, alterar, unir ou apagar, com o motivo.
2. Escreva uma tabela de riscos para os seis fatos, com impacto, probabilidade e decisão. Cada "alto" precisa de um fato.
3. Escreva uma estratégia de no máximo 200 palavras: o que é testado primeiro, em que nível, o que fica de fora, quanto a suíte vai custar e quando a equipe olha para ela de novo.
4. Altere a suíte para seguir sua estratégia. Ela tem no máximo 12 casos, na contagem do pytest.
5. A suíte passa no Stockroom original e também com a nova versão de `stock.py`. Ela não depende da estrutura interna do código.
6. A suíte encontra os defeitos plantados. Eles só estão no que os fatos mostram ser importante.
7. A estratégia e a suíte concordam. Um teste sem uma linha na tabela, ou uma linha que diz "primeiro" sem um teste, pede uma correção em um dos dois.

## Como começar

A suíte está em `practice/m09/risk-based-suite-review/start`. Este projeto traz a pasta `code` já pronta: `code/stock.py` é a nova versão do seu colega. Não a altere. Execute a suíte como está, com essa versão:

```bash
python practice/check.py m09/risk-based-suite-review --run
```

Dois testes falham. Antes de corrigi-los, decida de quem é o problema. As docstrings de `code/stock.py` prometem o mesmo que antes. O que os dois testes supunham?

Escreva a revisão e a tabela antes de escrever qualquer teste. É tentador começar pelo código, mas assim a estratégia só descreve o que você já fez. Quando a tabela estiver pronta, pergunte em cada linha se algum teste perceberia essa falha hoje. Em uma linha sobre `decide_order`, olhe para os valores, e não para o número de casos.

## Confira seu trabalho

```bash
python practice/check.py m09/risk-based-suite-review
```

O verificador executa testes de aceitação fixos em `code/stock.py`, para mostrar que a nova versão segue as regras, e depois executa sua suíte com ela. Enquanto a suíte depender da estrutura interna, a mensagem é `your suite must also pass on your code`. Aqui, "your code" é a versão do seu colega. Depois disso, ele planta cinco defeitos no Stockroom original.

O verificador mostra o número de casos, mas não recusa mais de 12. Ele não sabe dizer se um teste que você apagou era importante e não lê a estratégia. Se um defeito aparecer como `MISSED`, volte à tabela antes de escrever o teste: o risco estava lá, e tinha uma decisão?

Avalie os textos com a rubrica. Se puder, dê a estratégia a alguém que não programa e pergunte qual risco a equipe aceitou. Depois compare com a [solução](solution/README.pt-BR.md).

## Rubrica

| Critério | Ainda não | Bom | Muito bom |
|---|---|---|---|
| Tabela de riscos | Quase tudo é "alto" | Cada valor tem um fato do cenário | A ordem entre as linhas é clara, e está dito que fato a mudaria |
| Revisão dos testes | Diz que um teste é bom ou ruim | Diz o que cada teste protege e por que ele fica, muda ou sai | Mostra uma proteção que parecia existir e não existia |
| Estratégia | Descreve as ferramentas ou o número de testes | Diz o que vem primeiro, o que fica de fora e por quê | Quem não programa entende o risco aceito |
| Suíte | Tem mais casos do que o limite, ou repete o mesmo tipo de entrada | Até 12 casos, e cada um pode falhar por um motivo próprio | Cada caso tem uma linha na tabela, e a nova estrutura de `stock.py` não muda nenhum teste |
| Honestidade | Diz que agora a loja está segura | Diz o que não foi testado | Diz como a equipe perceberia uma falha no que ficou de fora |

## Extensões

1. A equipe lhe dá mais dois casos. Onde você os usa, e o que faria você mudar de ideia?
2. Um colega propõe uma meta de 95% de cobertura no lugar da estratégia. Execute a suíte inicial com a cobertura de `stockroom/orders.py` e use o resultado na sua resposta.
3. Três meses depois, o fornecedor começa a vender unidades avulsas, e as etiquetas passam a ser lidas por um leitor automático. Que linhas da tabela mudam?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
