# Testes que dependem da ordem

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revelar uma dependência escondida mudando a ordem e executando um teste sozinho

## Pré-requisitos

[Testes instáveis](../flaky-tests/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

O M03 mostrou dois testes que compartilhavam um estoque, e a causa estava à vista no começo do arquivo. Em uma suíte maior, você só vê um teste vermelho, e o que mudou alguma coisa passou. Esta aula mostra como encontrá-lo.

Primeiro, faça a dependência aparecer. Uma suíte executada sempre na mesma ordem pode escondê-la por anos, até alguém acrescentar, remover ou selecionar um teste. Execute-a do último teste para o primeiro, escrevendo os node IDs nessa ordem.

Depois execute sozinho o teste que falhou. O resultado diz o que procurar:

- **Passa sozinho.** Outro teste deixou algo para trás. Procure o que suja.
- **Falha sozinho.** Ele precisa de algo que outro teste preparou. Procure o que ajuda.

Para encontrar o outro teste, execute o vermelho depois de metade dos que vinham antes dele. Fique com a metade que muda o resultado que ele tem sozinho e divida de novo até sobrar um.

## Exemplos

Estes três testes conferem a mensagem que `daily_alert` envia. A fixture `send_alert`, no começo do arquivo, substitui a função de e-mail e devolve o destinatário e o assunto:

```python
# from practice/m07/order-dependence/example/test_buyer.py
def test_default_buyer(send_alert):
    assert send_alert()[0] == "buyer@example.com"


def test_other_buyer(send_alert):
    os.environ["STOCKROOM_BUYER"] = "ana@example.com"
    assert send_alert()[0] == "ana@example.com"


def test_subject(send_alert):
    assert send_alert()[1] == "Products to restock: 1"
```

Execute-os na ordem do arquivo e depois na ordem inversa:

```bash
python -m pytest -q practice/m07/order-dependence/example
python -m pytest -q --tb=short practice/m07/order-dependence/example/test_buyer.py::test_subject practice/m07/order-dependence/example/test_buyer.py::test_other_buyer practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
```

## Resultados esperados

```text
$ python -m pytest -q practice/m07/order-dependence/example
...                                                                      [100%]
3 passed in 0.01s
```

```text
$ python -m pytest -q --tb=short practice/m07/order-dependence/example/test_buyer.py::test_subject practice/m07/order-dependence/example/test_buyer.py::test_other_buyer practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
..F                                                                      [100%]
=================================== FAILURES ===================================
______________________________ test_default_buyer ______________________________
practice/m07/order-dependence/example/test_buyer.py:33: in test_default_buyer
    assert send_alert()[0] == "buyer@example.com"
E   AssertionError: assert 'ana@example.com' == 'buyer@example.com'
E     
E     - buyer@example.com
E     ? ^^^^^
E     + ana@example.com
E     ? ^^^
=========================== short test summary info ============================
FAILED practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
1 failed, 2 passed in 0.03s
```

`test_default_buyer` recebeu um endereço que ele não menciona. Execute-o sozinho e depois logo após um dos outros dois:

```bash
python -m pytest -q practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
python -m pytest -q --tb=no practice/m07/order-dependence/example/test_buyer.py::test_other_buyer practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
```

```text
$ python -m pytest -q practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
.                                                                        [100%]
1 passed in 0.02s
```

```text
$ python -m pytest -q --tb=no practice/m07/order-dependence/example/test_buyer.py::test_other_buyer practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
.F                                                                       [100%]
=========================== short test summary info ============================
FAILED practice/m07/order-dependence/example/test_buyer.py::test_default_buyer
1 failed, 1 passed in 0.02s
```

Ele passa sozinho e falha depois de `test_other_buyer`, então é esse o teste que suja. Ele escreve em `os.environ`, que pertence ao processo inteiro, e nunca restaura o valor. O conserto vai ali, e não no teste vermelho. O `monkeypatch`, do M04, desfaz a mudança no fim:

```python
def test_other_buyer(send_alert, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    assert send_alert()[0] == "ana@example.com"
```

## Erros comuns

Corrigir o teste vermelho: muitas vezes ele é a vítima. Fazer o teste do comprador padrão apagar a variável: resolve para ele, e o próximo teste recebe o mesmo problema. Pôr os testes na ordem que passa, ou dar nomes como `test_1` e `test_2`: a dependência fica. Confiar só na ordem inversa: ela é uma ordem entre muitas, e uma dependência pode passar nas duas.

## Segurança

Estado que sobra no processo é um problema pequeno. Estado que sobra em um banco ou em uma pasta compartilhada pode apagar dados de outras pessoas. Se o teste que suja mexe em algo real, pare e isole-o antes de experimentar outras ordens.

## Atividade guiada

Esta suíte passa na própria ordem:

```python
# practice/m07/order-dependence/start/test_products.py
from stockroom.orders import decide_order
from stockroom.rules import Product, needs_restock

DEFAULTS = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}


def make_product(**changes):
    """Return a product with the default values, except for the changes."""
    DEFAULTS.update(changes)
    return Product(**DEFAULTS)


def test_empty_product_needs_restock():
    assert needs_restock(make_product(quantity=0)) is True


def test_order_without_stock_waits():
    product = make_product()
    assert decide_order(product, 1, paid=False, backorder_allowed=True) == "backorder"


def test_order_for_all_units_ships():
    product = make_product(quantity=10)
    assert decide_order(product, 10, paid=True, backorder_allowed=False) == "ship"


def test_default_product_does_not_need_restock():
    assert needs_restock(make_product()) is False
```

Execute-a e depois rode o verificador, que também usa a ordem inversa:

```bash
python -m pytest -q practice/m07/order-dependence/start
python practice/check.py m07/order-dependence
```

1. Execute o teste vermelho sozinho. Ele precisa de ajuda, ou outro teste sujou alguma coisa?
2. Qual teste o ajuda, e por meio de quê?
3. Encontre dois testes que passam nas duas ordens do arquivo, mas em que o segundo falha quando você executa só esses dois, um logo depois do outro.
4. Conserte a causa e faça cada teste dizer do que precisa. Termine quando o verificador aceitar a suíte.

Compare com a [resposta](../answers/README.pt-BR.md#testes-que-dependem-da-ordem).

## Resumo

Mude a ordem para ver a dependência, execute o teste vermelho sozinho para saber de que tipo ela é e divida os outros ao meio para achar quem compartilha algo com ele. Conserte quem compartilha, e não a ordem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Testes instáveis](../flaky-tests/README.pt-BR.md) · [Próxima: Suítes lentas](../slow-suites/README.pt-BR.md)
