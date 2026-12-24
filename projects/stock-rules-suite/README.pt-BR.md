# Stock Rules Suite

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever a suíte de testes das regras de estoque e encontrar todos os defeitos plantados

## Nível

Junior. Reserve de 1 a 2 horas.

## Pré-requisitos

[Valores-limite](../../modules/m02/boundary-values/README.pt-BR.md) e as aulas do M01, principalmente [Preparar, agir, verificar](../../modules/m01/arrange-act-assert/README.pt-BR.md), [Nomes que explicam o comportamento](../../modules/m01/test-names/README.pt-BR.md) e [Testar exceções](../../modules/m01/testing-exceptions/README.pt-BR.md). O ambiente está ativo e o terminal está na pasta `stockroom`.

## Cenário

Na semana que vem, uma pessoa da equipe vai mudar `stockroom/rules.py` para aceitar um novo tipo de produto. Todas as telas e comandos do Stockroom usam as funções `receive`, `remove` e `needs_restock` desse arquivo. Se uma delas começar a dar uma resposta errada, o comprador faz o pedido tarde demais, ou um cliente recebe a promessa de unidades que não existem.

A equipe quer uma rede de proteção antes da mudança: uma suíte de testes que falhe quando uma destas regras quebrar, e cujo relatório diga qual delas foi. Alguém a começou com três testes e depois foi para outra tarefa. Você vai terminá-la.

A equipe combinou estas regras:

- `receive` soma unidades a um produto. A quantidade é de pelo menos 1.
- `remove` retira unidades de um produto. A quantidade é de pelo menos 1 e nunca maior que o estoque.
- `needs_restock` diz sim quando o produto está no ponto de reposição ou abaixo dele.
- Uma quantidade abaixo de 1 gera `ValueError`. Uma quantidade acima do estoque gera `InsufficientStock`.
- Tanto `receive` quanto `remove` devolvem um produto em que só a quantidade é diferente.

## Requisitos

1. Antes do código, escreva uma lista de casos. Cada linha tem a regra, a entrada e o resultado esperado.
2. Cada regra tem pelo menos um caso comum, longe dos limites.
3. Cada limite tem os seus dois vizinhos: o último valor de um lado e o primeiro do outro.
4. Cada recusa verifica o tipo do erro e a mensagem.
5. Cada teste chama uma regra e tem um nome que diz a regra e o resultado esperado.
6. Os valores esperados estão escritos por inteiro, sem repetir o cálculo do código.
7. A suíte passa no código original e encontra os dez defeitos plantados.
8. Você muda apenas os arquivos de `practice/m09/stock-rules-suite/start`.

## Como começar

Este é o arquivo que você recebeu:

```python
# practice/m09/stock-rules-suite/start/test_stock_rules.py
from stockroom.rules import Product, needs_restock, receive, remove


def test_receive():
    product = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(product, 5).quantity > 10


def test_remove():
    product = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(product, 5).quantity == 5


def test_restock():
    assert needs_restock(Product("MOU-001", "Mouse", quantity=0, reorder_point=5))
```

1. Execute-o e veja os três testes passarem:

```bash
python practice/check.py m09/stock-rules-suite --run
```

2. Leia os três testes e pergunte que resposta errada cada um aceitaria. Por exemplo, que resultados diferentes de 15 passam no primeiro?
3. Leia as funções em `stockroom/rules.py`, mas tire os resultados esperados das regras acima. O código mostra onde estão as comparações. Ele não pode dizer se elas estão certas.
4. Escreva a lista de casos no papel ou em um arquivo de texto. Para `remove`, comece pelos dois limites e só depois escolha um caso comum.
5. Escreva um grupo de testes, para uma função. Execute-o e passe para a próxima função.

Você pode dividir os testes em vários arquivos. Os nomes começam com `test_`.

## Confira seu trabalho

```bash
python practice/check.py m09/stock-rules-suite
```

O verificador executa a sua suíte no código correto e depois em dez cópias, cada uma com um defeito plantado. Quando uma linha disser `MISSED`, leia a descrição, encontre a regra que ela quebra e procure esse caso na sua lista. Se o caso não está lá, a lista estava incompleta. Se está, o teste não verifica o que você pensava.

O verificador não consegue ver se:

- os nomes ajudam quem lê apenas o relatório de uma falha;
- um teste verifica duas regras e esconde a segunda quando a primeira falha;
- os outros campos do produto continuam iguais. Nenhum dos dez defeitos mexe neles, mas a última regra fala deles.

Para julgar isso, abra a rubrica. Depois compare com a [solução](solution/README.pt-BR.md).

## Rubrica

| Critério | Precisa melhorar | Bom | Excelente |
|---|---|---|---|
| Escolha dos casos | Valores escolhidos sem motivo, ou vários longe de qualquer limite | Dois vizinhos para cada limite e um caso comum para cada função | A lista de casos explica por que cada valor está ali, e nenhum caso repete outro |
| Nomes | O nome diz só a função, como `test_remove` | O nome diz a regra e o resultado | Os nomes, lidos em ordem, servem como descrição das regras |
| Forma dos testes | Preparação, ação e verificação estão misturadas, ou um teste cobre várias regras | Uma ação em cada teste, com a verificação no fim | A entrada que importa está visível no teste, sem precisar procurar em outro lugar |
| Recusas | Qualquer exceção é aceita | O tipo e a mensagem são verificados | Fica claro no arquivo qual recusa pertence a qual limite |
| Resultados completos | Só parte do resultado é verificada, como em `> 10` | A quantidade exata é verificada | Um teste para cada operação compara o produto inteiro |

## Extensões

1. Depois da aula [Testes parametrizados](../../modules/m02/parametrization/README.pt-BR.md), escreva os casos do ponto de reposição como um só teste parametrizado. Quais outros testes vale a pena juntar, e quais ficam melhor separados?
2. Plante um defeito que o verificador não tem. Copie o projeto, mude na cópia a última linha de `receive` para que ela também coloque o ponto de reposição em 0, e execute a sua suíte ali. Ela percebe?
3. Depois da aula [Invariantes e raciocínio por propriedades](../../modules/m02/invariants-and-properties/README.pt-BR.md), escreva a propriedade "retirar o que acabou de ser recebido devolve o mesmo produto" e verifique-a em muitos casos. Quais dos dez defeitos esta propriedade nunca consegue encontrar?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
