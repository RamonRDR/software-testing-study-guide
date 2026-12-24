# Simulado de entrevista Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nível:** Senior

**Como usar.** Reserve 60 minutos, com um relógio e sem outro material. Faça as etapas em ordem e pare cada uma quando o tempo acabar. Se puder, peça a uma pessoa que leia as perguntas. Avalie-se só no fim.

`mock-senior` · Dificuldade: difícil

## Etapa 1: Abertura (5 minutos)

Conte sobre uma decisão a respeito de testes que você tomaria de outra forma hoje. O que aprendeu com ela?

## Etapa 2: Conceitos (10 minutos)

Responda a cada pergunta em cerca de três minutos. Um: um defeito plantado sobrevive à suíte. Você sempre escreve um teste novo? Dois: um teste passa com a suíte inteira e falha quando é executado sozinho. O que isso diz a você, e o que você procura? Três: um teste de caracterização e um teste de regressão parecem iguais no código. Qual é a diferença?

## Etapa 3: Revisão de um pull request (15 minutos)

Uma pessoa que chegou há duas semanas abre este pull request. Os testes passam, e a cobertura de `transfer` é de 100%. `Stock.receive` gera `UnknownProduct` quando o SKU não está no estoque, e `Stock.remove` gera `InsufficientStock` quando não há unidades suficientes. Escreva os comentários que você deixaria. Inclua um teste que mostre o problema mais grave.

```python
def transfer(source, target, sku, amount):
    """Move units of one product to another stock, all of them or none."""
    target.receive(sku, amount)
    source.remove(sku, amount)


def cables(quantity):
    return Stock([Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)])


def test_transfer():
    source, target = cables(10), cables(2)
    transfer(source, target, "CAB-001", 3)
    assert source.get("CAB-001").quantity == 7
    assert target.get("CAB-001").quantity == 5


def test_transfer_too_many():
    source, target = cables(10), cables(2)
    with pytest.raises(InsufficientStock):
        transfer(source, target, "CAB-001", 11)
    assert source.get("CAB-001").quantity == 10
```

## Etapa 4: Testes no papel (15 minutos)

Esta função escreve a lista para a pessoa que separa os produtos. Cada item é um par de SKU e quantidade. Ela não tem testes nem regra escrita, e na semana que vem você precisa mudar o formato da primeira parte. Escreva no papel os testes que quer ter antes de mexer nela e diga o que perguntaria a quem usa a lista.

```python
def pick_text(items, urgent=0):
    t = ""
    n = 0
    for sku, q in items:
        if q <= 0:
            continue
        n = n + 1
        t = t + sku[4:] + ":" + str(q)
        if urgent and q > 10:
            t = t + "!"
        t = t + ";"
    if n > 3:
        return str(n) + " lines|" + t
    return t
```

## Etapa 5: Uma situação no trabalho (10 minutos)

Na segunda-feira, uma loja descobre que 40 produtos da importação de sexta não estão no estoque, e nenhuma mensagem apareceu. A suíte estava verde, com 95% de cobertura. A direção pergunta duas coisas: por que os testes não viram isso, e o que vai mudar? O que você faz primeiro, e o que responde?

## Etapa 6: Suas perguntas (5 minutos)

O que você precisa saber sobre nós para decidir se quer este trabalho?

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Respostas](answers/README.pt-BR.md)
