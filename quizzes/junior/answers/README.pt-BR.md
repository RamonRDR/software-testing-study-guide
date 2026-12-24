# Quiz Junior: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Questão 1

**Resposta:** b) A função dá o resultado esperado nos seis casos que foram executados

Um teste só prova algo sobre o caso que ele executa. Outros valores ainda podem revelar um defeito, então seis testes verdes não provam que `remove` está livre de defeitos. Eles também não dizem quanto do código foi executado, porque o resumo mostra só quais testes passaram.

**Aula:** [Por que testar software](../../../modules/m00/why-test/README.pt-BR.md)

## Questão 2

**Resposta:** d) Ele ainda passaria se `remove` devolvesse o produto sem mudança

`remove` devolve um `Product`, e qualquer `Product` conta como verdadeiro em um `assert`. O teste nunca olha a quantidade, então também aceita 6 unidades, 0 unidades ou nenhuma mudança. Falta o valor esperado: `assert remove(cable, 3).quantity == 7`.

**Aula:** [Ver um teste falhar](../../../modules/m00/watching-a-test-fail/README.pt-BR.md), [assert e o relatório de falha](../../../modules/m01/assert-and-introspection/README.pt-BR.md)

## Questão 3

**Resposta:** `10`

`remove` e `receive` são funções puras das regras: devolvem um produto novo e nunca mudam o que recebem. Ninguém guardou os dois resultados, então `cable` continua com 10 unidades. A resposta 12 estaria certa para um `Stock`, que muda no próprio lugar.

**Aula:** [O projeto Stockroom](../../../modules/m00/the-stockroom-project/README.pt-BR.md)

## Questão 4

**Resposta:** a) Criar o produto gera `ValueError`, e `remove` nunca é executada

O SKU `CAB-1` tem só um dígito, então criar o produto gera `ValueError`, e o bloco termina ali. A regra de zero unidades nunca é conferida, embora o nome do teste diga que é. Crie o produto antes do `with`, deixe só `remove` dentro dele e acrescente `match`.

**Aula:** [Testar exceções](../../../modules/m01/testing-exceptions/README.pt-BR.md)

## Questão 5

**Resposta:** `2`

Três nomes contêm `restock`, em qualquer posição: o primeiro, o segundo e o terceiro. A parte `not above` tira o segundo. É fácil esquecer o terceiro, porque nele a palavra está no fim.

**Aula:** [Escolher quais testes executar](../../../modules/m01/selecting-tests/README.pt-BR.md)

## Questão 6

**Resposta:** c) 1, porque um sucesso que ninguém esperava conta como falha

Com `xfail_strict = true`, um teste que deveria falhar e passa conta como falha, e uma falha dá código de saída 1. Isso é útil: lembra a equipe de remover o marcador. Sem essa configuração, a execução mostraria `X` e terminaria com 0.

**Aula:** [Marcadores, skip e xfail](../../../modules/m01/markers-skip-xfail/README.pt-BR.md), [Ler relatórios e códigos de saída](../../../modules/m01/reading-reports/README.pt-BR.md)

## Questão 7

**Resposta:** Falso

Nenhum nome contém `recieve`, então nenhum teste é executado, e o pytest termina com 5. O código 0 significa que os testes executados passaram. A diferença importa em um sistema automático: com 0, uma seleção com erro de grafia pareceria um sucesso.

**Aula:** [Ler relatórios e códigos de saída](../../../modules/m01/reading-reports/README.pt-BR.md), [Escolher quais testes executar](../../../modules/m01/selecting-tests/README.pt-BR.md)

## Questão 8

**Resposta:** c) 24

Com a meta 24, faltam exatamente 20 unidades. Quatro caixas bastam, e o defeito pede cinco. Com as outras metas, a última caixa não fica cheia, e as duas linhas dão o mesmo número. O limite é o ponto em que as unidades enchem as caixas exatamente. Um valor ao lado, como 22, não basta.

**Aula:** [Valores-limite](../../../modules/m02/boundary-values/README.pt-BR.md)

## Questão 9

**Resposta:** `reject`

O pedido quer 6 unidades e há 5. Nas linhas sem estoque suficiente, o pagamento não importa: só `backorder_allowed` decide, e aqui é `False`. Ler `paid=True` primeiro leva a `ship`, que exige estoque suficiente.

**Aula:** [Tabelas de decisão](../../../modules/m02/decision-tables/README.pt-BR.md)

## Questão 10

**Resposta:** d) `Product("CAB-001", "   ", 10, 4)`

Só o nome pode ser inválido. Nas linhas com SKU em minúsculas ou com a quantidade -1, outra regra também gera `ValueError`, então o teste continua verde sem a verificação do nome. `None` não é texto, por isso gera `TypeError`, e o teste já falha hoje.

**Aula:** [Entradas inválidas e casos negativos](../../../modules/m02/negative-cases/README.pt-BR.md)

## Questão 11

**Resposta:** b) O primeiro teste passa, e o segundo falha porque encontra 12 unidades

Com `scope="module"`, os dois testes dividem um `Stock`, e um `Stock` muda no próprio lugar. O primeiro teste deixa 15 unidades, então o segundo encontra 12 onde espera 7. O pytest não percebe que um valor compartilhado mudou. Com o escopo padrão, cada teste recebe um estoque novo, e os dois passam.

**Aula:** [Escopo de fixtures](../../../modules/m03/fixture-scope/README.pt-BR.md), [Isolamento e ordem dos testes](../../../modules/m03/isolation-and-order/README.pt-BR.md)

## Questão 12

**Resposta:** Verdadeiro

O pytest executa as linhas depois do `yield` quando o teste termina, tenha ele passado ou falhado. Por isso a caixa é fechada antes de o segundo teste começar. A falha só pularia a limpeza se ela fosse a última linha do primeiro teste. A lista compartilhada está aqui só para mostrar a ordem. Em uma suíte real, ela faria um teste depender do outro.

**Aula:** [Preparação e limpeza com yield](../../../modules/m03/setup-and-cleanup/README.pt-BR.md)

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
