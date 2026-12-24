# O projeto Stockroom

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Descrever as regras do projeto Stockroom e localizar cada uma no código

## Pré-requisitos

[Ambiente virtual e dependências fixadas](../python-environment/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Não dá para testar uma regra que você não conhece. Antes de escrever testes, leia o que o código promete.

O Stockroom guarda produtos. As regras dele ficam em um arquivo, `stockroom/rules.py`, com uma classe e três funções. Os outros arquivos do projeto partem dele, e os próximos módulos os apresentam:

| Regra | Onde | Quando a regra é quebrada |
|---|---|---|
| O SKU tem o formato `ABC-123`, e o nome não é vazio | `Product` | `TypeError` ou `ValueError` |
| Quantidade e ponto de reposição são números inteiros, zero ou mais | `Product` | `TypeError` ou `ValueError` |
| Receber soma unidades, pelo menos uma | `receive` | `TypeError` ou `ValueError` |
| Retirar tira unidades, pelo menos uma e nunca mais do que o estoque | `remove` | `InsufficientStock`, ou os mesmos erros de `receive` |
| No ponto de reposição ou abaixo dele, o produto precisa de reposição | `needs_restock` | Não se aplica: a função responde sim ou não |

Essas funções são puras: o resultado depende só dos argumentos, e nada muda fora delas. `receive` e `remove` devolvem um produto novo e deixam o original como estava. Código assim é o mais fácil de testar, por isso o guia começa aqui.

## Exemplos

Abra o prompt do Python na pasta `stockroom`:

```bash
python
```

Digite as linhas que começam com `>>>`, uma por uma:

```pycon
>>> from stockroom.rules import Product, needs_restock, receive, remove
>>> cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
>>> receive(cable, 5)
Product(sku='CAB-001', name='USB cable', quantity=15, reorder_point=4)
>>> remove(cable, 7)
Product(sku='CAB-001', name='USB cable', quantity=3, reorder_point=4)
>>> needs_restock(remove(cable, 7))
True
>>> cable.quantity
10
>>> remove(cable, 11)
Traceback (most recent call last):
  ...
stockroom.rules.InsufficientStock: CAB-001 has 10 units, cannot remove 11
```

Para sair, digite `exit()`.

## Resultados esperados

Cada resultado corresponde a uma linha da tabela. Repare em dois deles. Depois das chamadas, `cable.quantity` continua 10, porque as funções devolvem produtos novos. E retirar 11 de 10 unidades gera um erro com o SKU e os dois números, em vez de deixar um estoque negativo. No seu terminal, o traceback mostra mais linhas no lugar dos três pontos do exemplo.

## Erros comuns

"No module named stockroom.rules": o prompt foi aberto em outra pasta. Esperar que `receive(cable, 5)` mude `cable`: guarde o valor devolvido em uma variável. Adivinhar a regra pelo nome da função: leia o código e o texto dele, e pergunte quando os dois discordarem.

## Segurança

O prompt executa o que você digita. Aqui tudo fica na memória, e os produtos são fictícios.

## Atividade guiada

Sem executar nada, responda lendo `stockroom/rules.py` e anote a linha que decide cada resposta:

1. É possível retirar as 10 unidades de um produto com 10?
2. `cab-001` é um SKU válido?
3. Um produto tem 4 unidades e ponto de reposição 4. Ele precisa de reposição?
4. O que acontece ao receber 0 unidades?
5. O que acontece se a quantidade recebida for `True`?

Depois confira cada resposta no prompt e compare com a [resposta](../answers/README.pt-BR.md#o-projeto-stockroom).

## Resumo

As regras do Stockroom cabem em uma classe e três funções. Cada regra tem uma linha no código, e cada uma vai precisar de um teste capaz de falhar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Ambiente virtual e dependências fixadas](../python-environment/README.pt-BR.md) · [Próxima: Seu primeiro teste](../first-test/README.pt-BR.md)
