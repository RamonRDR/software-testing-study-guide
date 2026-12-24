# Simulado de entrevista Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nível:** Junior

**Como usar.** Reserve 30 minutos, com um relógio e sem outro material. Faça as etapas em ordem e pare cada uma quando o tempo acabar. Se puder, peça a uma pessoa que leia as perguntas. Avalie-se só no fim.

`mock-junior` · Dificuldade: média

## Etapa 1: Abertura (3 minutos)

Conte sobre um teste que você escreveu, no trabalho ou nos estudos. Qual regra ele conferia, e qual engano ele encontraria?

## Etapa 2: Conceitos (6 minutos)

Responda a cada pergunta em cerca de dois minutos. Um: em um relatório do pytest, qual é a diferença entre `F` e `E`? Dois: qual é a diferença entre `skip` e `xfail`? Três: uma função recusa um pedido inválido com o erro certo. O que mais pode estar errado?

## Etapa 3: Leitura de um teste (7 minutos)

`to_restock` devolve, em ordem, os SKUs dos produtos que estão no ponto de reposição ou abaixo dele. Este teste passa. Encontre pelo menos três problemas e diga ou escreva como o melhoraria.

```python
def test_stock():
    stock = Stock()
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    stock.add(Product("MOU-001", "Mouse", quantity=5, reorder_point=5))
    result = stock.to_restock()
    assert "MOU-001" in result
    stock.receive("MOU-001", 1)
    assert stock.to_restock() == []
    stock.remove("CAB-001", 5)
    assert len(stock.to_restock()) == 0
```

## Etapa 4: Testes no papel (9 minutos)

O corpo desta função está pronto, mas você não pode vê-lo. Escreva os testes dela no papel. Diga em voz alta por que escolheu cada valor.

```python
def shelf(weight):
    """Return the shelf for a box, by its weight in whole kilograms.

    Up to 5 kg: "top". Up to 20 kg: "middle". Heavier: "floor".
    A weight below 1 raises ValueError.
    """
```

## Etapa 5: Suas perguntas (5 minutos)

O que você gostaria de nos perguntar sobre como trabalhamos com testes?

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Respostas](answers/README.pt-BR.md)
