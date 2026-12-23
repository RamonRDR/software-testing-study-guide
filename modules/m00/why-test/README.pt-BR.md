# Por que testar software

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar o que um teste automatizado prova, o que ele não prova e quando vale a pena escrevê-lo

## Pré-requisitos

Nenhum para ler esta aula. Os exemplos supõem que você consegue ler uma função em Python.

## Conceitos

Um teste automatizado é um código que executa outro código com entradas que você escolheu e compara o resultado com o que você espera. Se forem diferentes, o teste falha e diz onde.

Um teste que passa prova algo pequeno e útil: com estas entradas, neste ambiente, o código deu o resultado esperado agora. Ele não prova que outras entradas funcionam, que o resultado esperado é o que o negócio precisa, nem que não existem defeitos.

Vale a pena escrever um teste quando um erro custaria mais do que ele:

- o código toma uma decisão, como um limite ou uma condição;
- o código muda com frequência, ou várias pessoas mexem nele;
- um defeito já apareceu ali e não pode voltar.

Raramente vale a pena para um script que você executa uma vez, ou para conferir o que o próprio Python já garante.

## Exemplos

O Stockroom é o estoque fictício deste guia. Uma das regras dele diz que um produto precisa de reposição quando a quantidade está no ponto de reposição ou abaixo dele. No código, isso é `product.quantity <= product.reorder_point`. Dois testes para essa regra:

```python
# practice/m00/why-test/example/test_restock.py
from stockroom.rules import Product, needs_restock


def test_below_the_reorder_point():
    cable = Product("CAB-001", "USB cable", quantity=3, reorder_point=4)
    assert needs_restock(cable) is True


def test_at_the_reorder_point():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True
```

Agora suponha que alguém escreva `<` em vez de `<=`. Com 3 unidades, as duas versões respondem que o produto precisa de reposição, então o primeiro teste continua passando. Com 4 unidades, só a versão correta responde isso, então o segundo teste falha. Uma regra, dois testes, e só um deles encontra esse defeito.

## Resultados esperados

Com a regra correta, os dois testes passam. Você vai executar este comando depois de preparar o ambiente na próxima aula:

```text
$ python -m pytest -q practice/m00/why-test/example
..                                                                       [100%]
2 passed in 0.01s
```

Dois testes que passam dizem que a regra vale para 3 e para 4 unidades. Não dizem nada sobre 5 unidades: uma regra que sempre pedisse reposição também passaria aqui.

## Erros comuns

Contar testes em vez de perguntar qual defeito cada um encontraria. Ler uma suíte que passa como prova de que não há defeitos. Copiar para o teste o resultado do código: se o código está errado, o teste só confirma o erro. Tire o resultado esperado da regra.

## Segurança

Um teste executa código de verdade. Um teste que apaga arquivos ou chama um serviço faz isso mesmo. Aqui as regras só calculam, e os dados são fictícios.

## Atividade guiada

Para cada caso, decida se você escreveria um teste automatizado e qual defeito ele encontraria:

1. Uma função que aplica desconto só a pedidos acima de certo valor.
2. Um script que renomeia doze fotos e será apagado hoje.
3. Um relatório que mostrou o total errado no mês passado e foi corrigido.
4. Conferir que `len([1, 2])` retorna 2.

Depois compare com a [resposta](../answers/README.pt-BR.md#por-que-testar-software).

## Resumo

Um teste mostra que as entradas escolhidas dão o resultado esperado. Escreva-o onde um erro é provável ou caro, e saiba sempre qual defeito ele encontraria.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Ambiente virtual e dependências fixadas](../python-environment/README.pt-BR.md)
