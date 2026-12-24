# Testar uma API pequena

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Testar status, corpo e erros de uma aplicação FastAPI pequena no mesmo processo

## Pré-requisitos

[Testar uma linha de comando](../command-line-tests/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Uma API web recebe uma requisição e devolve uma resposta. A resposta tem duas partes das quais um cliente depende: o status, um número que diz como foi, e o corpo, aqui em JSON.

FastAPI é uma biblioteca Python para escrever APIs assim. A API do Stockroom é pequena: `create_app(stock)` devolve uma aplicação que lê e muda o estoque que recebe. O `TestClient`, que vem com o FastAPI, envia requisições à aplicação dentro do mesmo processo. Nenhum servidor é iniciado, e nada passa pela rede.

As regras já têm os próprios testes. Neste nível, o risco está na tradução: cada erro das regras vira a resposta certa? O Stockroom promete três:

- 404: o produto não existe.
- 409: a requisição está bem formada, mas o estoque não permite.
- 422: os dados enviados não são válidos, como uma quantidade 0. O FastAPI responde isso antes de o nosso código ser executado.

Um programa que chama a API decide o que fazer pelo status, então "algum erro" não basta.

## Exemplos

Cada teste recebe um cliente com o próprio estoque. Para retirar unidades, o cliente envia uma requisição POST com a quantidade em JSON:

```python
# practice/m05/api-tests/example/test_products.py
import pytest
from fastapi.testclient import TestClient

from stockroom.api import create_app
from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def client():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    return TestClient(create_app(stock))


def test_removed_units_leave_the_stock(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 3})
    assert response.status_code == 200
    assert response.json() == {
        "sku": "CAB-001", "name": "USB cable", "quantity": 7, "reorder_point": 4}
    assert client.get("/products/CAB-001").json()["quantity"] == 7


def test_unknown_product(client):
    response = client.get("/products/KEY-001")
    assert response.status_code == 404
    assert response.json() == {"detail": "KEY-001 is not in the stock"}
```

```bash
python -m pytest -q practice/m05/api-tests/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m05/api-tests/example
..                                                                       [100%]
2 passed in 0.27s
```

O primeiro teste confere a resposta e depois pede o produto de novo. Uma API que calculasse 7 sem guardar passaria só na primeira parte.

## Erros comuns

Conferir só o status: o corpo pode ter o produto errado ou a mensagem errada. Aceitar qualquer status que não seja 200: um cliente não consegue distinguir "tente uma quantidade menor" de "este produto não existe". Repetir pela API todos os casos das regras: um caso para cada tipo de resposta basta. Estranhar uma exceção Python no teste em vez de um status: o `TestClient` repassa um erro que a aplicação não tratou. Para um cliente real seria um 500, e é um defeito a corrigir.

## Segurança

Nunca aponte estes testes para um endereço publicado. Com o `TestClient`, as requisições ficam no processo e os dados são inventados.

## Atividade guiada

A pasta start tem o mesmo cliente do exemplo e um teste:

```python
# from practice/m05/api-tests/start/test_refusals.py
def test_removal_above_the_stock_is_refused(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 11})
    assert response.status_code != 200
```

Execute o verificador:

```bash
python practice/check.py m05/api-tests
```

Faça este teste encontrar os dois primeiros defeitos: o status errado e uma resposta que não diz quantas unidades há. Depois acrescente um teste para uma requisição com quantidade 0. Compare com a [resposta](../answers/README.pt-BR.md#testar-uma-api-pequena).

Mais uma pergunta: com o terceiro defeito plantado, seu novo teste não falha por causa de um status errado. Como ele falha, e por quê? Este comando mostra o relatório:

```bash
python practice/check.py m05/api-tests --show api-accepts-zero
```

## Resumo

Teste uma API no mesmo processo com um cliente, e confira o status exato e o corpo. Escreva um caso para cada tipo de resposta e deixe os muitos casos para os testes das regras.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Testar uma linha de comando](../command-line-tests/README.pt-BR.md) · [Próxima: Contratos entre camadas](../contract-between-layers/README.pt-BR.md)
