# Revisar testes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar testes quanto à clareza, à relevância e à capacidade de falhar

## Pré-requisitos

[Uma estratégia de testes por risco](../risk-based-strategy/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um teste novo passa por revisão como qualquer outro código, mas a pergunta principal é outra. Um erro no programa faz um teste falhar. Um erro em um teste quase sempre não faz nada acontecer: ele continua verde.

Faça três perguntas, nesta ordem:

1. **Ele consegue falhar?** Ache o `assert` e pergunte se ele sempre é executado, e com quais valores. Depois quebre o código ou a expectativa e veja o teste falhar.
2. **Ele é relevante?** Diga qual regra ele protege e qual defeito encontraria. Se não conseguir, pergunte a quem escreveu.
3. **Ele é claro?** Leia só o nome e a mensagem da falha. Eles contam o que deixou de funcionar?

A ordem importa. Um nome melhor não ajuda um teste que nunca confere nada.

Um comentário útil traz um fato, a consequência dele e uma sugestão. "Não gosto deste laço" não traz nenhum dos três.

## Exemplos

Alguém propõe este teste para a lista de produtos a repor. Ele passa:

```python
# practice/m08/reviewing-tests/example/test_proposed.py
from stockroom.rules import Product, needs_restock
from stockroom.stock import Stock


def test_restock():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    for sku in stock.to_restock():
        assert needs_restock(stock.get(sku))
```

Há um `assert`, mas ele está dentro de um laço. Para responder à primeira pergunta, quem revisa troca a expectativa por algo absurdo:

```python
# from practice/m08/reviewing-tests/example/test_nonsense.py
    for sku in stock.to_restock():
        # Nonsense on purpose: this must fail, if it runs.
        assert sku == "banana"
```

## Resultados esperados

```text
$ python -m pytest -q practice/m08/reviewing-tests/example/test_proposed.py
.                                                                        [100%]
1 passed in 0.01s
```

```text
$ python -m pytest -q practice/m08/reviewing-tests/example/test_nonsense.py
.                                                                        [100%]
1 passed in 0.01s
```

A versão absurda também passa. O único produto tem 10 unidades e ponto de reposição 4, então a lista é vazia e o corpo do laço nunca é executado. O teste não consegue falhar enquanto `to_restock` devolve uma lista vazia, e um defeito que perde todos os produtos faz exatamente isso.

O comentário da revisão: "Com este produto, `to_restock()` devolve uma lista vazia, então o `assert` nunca é executado. Troquei a comparação por `"banana"` e o teste continuou passando. Você pode incluir um produto com estoque baixo e comparar a lista inteira?"

Quem escreveu concorda e dá ao teste o nome da regra:

```python
# from practice/m08/reviewing-tests/example/test_after_review.py
def test_only_the_low_product_is_in_the_restock_list():
    stock = Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])
    assert stock.to_restock() == ["MOU-001"]
```

```text
$ python -m pytest -q practice/m08/reviewing-tests/example/test_after_review.py
.                                                                        [100%]
1 passed in 0.01s
```

## Erros comuns

Aprovar porque os testes estão verdes: para quem escreveu eles também estavam. Discutir nomes e espaços antes de perguntar se o teste consegue falhar. Pedir mais testes sem dizer qual defeito está faltando. Quebrar o código para conferir um teste e esquecer de desfazer.

## Segurança

Executar os testes de outra pessoa é executar o código dela no seu computador. Leia a mudança antes, principalmente quando ela mexe em arquivos, na rede ou em `conftest.py`.

## Atividade guiada

Revise este arquivo como se fosse a proposta de um colega. Todos os testes passam:

```python
# practice/m08/reviewing-tests/start/test_pull_request.py
import pytest

from stockroom.forecast import days_left
from stockroom.rules import InsufficientStock, Product, needs_restock
from stockroom.stock import Stock


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("KEY-001", "Keyboard", quantity=2, reorder_point=2),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_received_units_are_added():
    stock = make_stock()
    stock.receive("CAB-001", 5)
    assert stock.get("CAB-001").quantity == 15


def test_remove_all():
    stock = make_stock()
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
        assert stock.get("CAB-001").quantity == 10


def test_to_restock():
    stock = make_stock()
    expected = [p.sku for p in stock.products() if needs_restock(p)]
    assert stock.to_restock() == expected


def test_days_left():
    assert days_left(make_stock().get("CAB-001"), daily_use=4)
```

1. Para cada teste, responda às três perguntas. Um dos quatro não precisa de mudança. Qual?
2. Para cada um dos outros, escreva um comentário com um fato, a consequência e uma sugestão.
3. Agora seja o autor. Corrija os testes até o verificador mostrar que todos os defeitos foram encontrados:

```bash
python practice/check.py m08/reviewing-tests
```

Compare com a [resposta](../answers/README.pt-BR.md#revisar-testes).

## Resumo

Pergunte primeiro se o teste consegue falhar, depois se ele importa e depois se é claro. Prove a primeira resposta: quebre algo e olhe.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Uma estratégia de testes por risco](../risk-based-strategy/README.pt-BR.md) · [Próxima: A suíte no CI](../suite-in-ci/README.pt-BR.md)
