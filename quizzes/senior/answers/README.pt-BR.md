# Quiz Senior: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Questão 1

**Resposta:** b) Não falta nenhuma linha, e falta um dos dois desvios

A condição é verdadeira, então todas as linhas são executadas, e a cobertura de linhas fica satisfeita. O `if` tem uma segunda saída, em que o código pula o bloco, e ninguém a experimentou. Sem `--cov-branch`, o relatório mostraria 100% e esconderia isso.

**Aula:** [Cobertura de linhas e desvios](../../../modules/m07/line-and-branch-coverage/README.pt-BR.md)

## Questão 2

**Resposta:** c) `return "backorder" if paid else "reject"`

Nos dois casos com 11 unidades, `paid` e `backorder_allowed` têm o mesmo valor, então o código pode olhar para o errado e ainda acertar. Um caso com 11 unidades, `paid=True` e `backorder_allowed=False` separa os dois. A troca por `<` não sobrevive, porque a suíte tem o limite de 10 unidades.

**Aula:** [Avaliar a suíte com defeitos plantados](../../../modules/m07/planted-defects/README.pt-BR.md), [O que a cobertura não prova](../../../modules/m07/what-coverage-misses/README.pt-BR.md), [Tabelas de decisão](../../../modules/m02/decision-tables/README.pt-BR.md)

## Questão 3

**Resposta:** `2`

A recusa passa, porque há 10 unidades, e não muda nada. Depois saem 5 unidades, e o teste encontra 5 onde espera 10. Por fim chegam 5 unidades, e o teste encontra 10 onde espera 15. A recusa passa nas duas ordens, mas também compartilha o estoque. Uma fixture que cria um `Stock` novo para cada teste corrige o arquivo.

**Aula:** [Testes que dependem da ordem](../../../modules/m07/order-dependence/README.pt-BR.md), [Isolamento e ordem dos testes](../../../modules/m03/isolation-and-order/README.pt-BR.md)

## Questão 4

**Resposta:** d) Comparar `sorted(names_to_count(stock))` com a lista ordenada de nomes

Os nomes vêm de um conjunto, e a ordem de um conjunto de textos pode mudar entre execuções. A regra não promete uma ordem, então o teste não deve exigir uma. Um `PYTHONHASHSEED` fixo faz o resultado se repetir, mas o teste continua exigindo uma ordem que ninguém prometeu, e falha em qualquer computador sem essa configuração.

**Aula:** [Testes instáveis](../../../modules/m07/flaky-tests/README.pt-BR.md), [Comparar números e coleções](../../../modules/m01/comparing-values/README.pt-BR.md)

## Questão 5

**Resposta:** a) Testar as quantidades na regra, manter um teste com processo e comparar defeitos plantados

A regra não precisa de um processo, então os casos dela podem ser executados na memória em um instante. O que só existe no processo, o início do programa, precisa de um teste. Defeitos plantados antes e depois dão evidência de que nenhuma proteção se perdeu. Com `slow`, os testes custam o mesmo, e um defeito na regra é encontrado mais tarde.

**Aula:** [Suítes lentas](../../../modules/m07/slow-suites/README.pt-BR.md), [Escolher o nível do teste](../../../modules/m05/choosing-the-level/README.pt-BR.md)

## Questão 6

**Resposta:** Verdadeiro

A condição foi invertida e as duas respostas trocaram de lugar, então o resultado é o mesmo, também no limite: `amount > product.quantity` é falso exatamente quando `amount <= product.quantity` é verdadeiro. Com `>=`, o limite mudaria, e já não seria uma refatoração. Os testes devem continuar sem mudanças e verdes.

**Aula:** [Refatorar com testes](../../../modules/m08/refactoring-with-tests/README.pt-BR.md)

## Questão 7

**Resposta:** `001 USB CAB. x0`

O nome tem 9 letras e espaços e o limite é 8, então restam 7, com um ponto. Com `f=1`, a função escreve as unidades e nunca chega à marca `OUT`, mesmo com 0 unidades. Isso pode surpreender, mas o teste o registra como é. Corrigir é uma decisão separada.

**Aula:** [Testar código legado](../../../modules/m08/legacy-code/README.pt-BR.md)

## Questão 8

**Resposta:** c) Descobrir o motivo: a regra já existe, ou o teste não consegue falhar?

Um teste que nunca falhou não mostrou que consegue detectar alguma coisa. Ou a regra já existe, e o teste pode ficar, ou o teste não confere o que você pensa. Quebrar o código de propósito diz qual das duas. Seguir para o próximo caso deixaria essa dúvida na suíte.

**Aula:** [O ciclo do TDD](../../../modules/m08/tdd-cycle/README.pt-BR.md)

## Questão 9

**Resposta:** b) A importação semanal de arquivos de três fornecedores pode perder uma linha boa sem mensagem

Um produto que some em silêncio tem impacto alto, porque o estoque fica errado e ninguém percebe. Também é provável: os arquivos chegam toda semana, de várias pessoas. O banco bloqueado também é frequente, mas o programa para e avisa, nada se perde, e a pessoa tenta de novo.

**Aula:** [Uma estratégia de testes por risco](../../../modules/m08/risk-based-strategy/README.pt-BR.md)

## Questão 10

**Resposta:** a) `before` é o mesmo objeto que `stock`. Guarde `stock.products()` no lugar dele

`before = stock` dá um segundo nome ao mesmo objeto. Se a retirada mudasse o estoque, os dois nomes mostrariam a mudança, e a última linha ainda passaria. A primeira pergunta de uma revisão é se o teste consegue falhar. Um `match` conferiria melhor a mensagem, mas não consertaria a promessa do nome.

**Aula:** [Revisar testes](../../../modules/m08/reviewing-tests/README.pt-BR.md), [Estado depois de uma falha](../../../modules/m02/state-after-failure/README.pt-BR.md)

## Questão 11

**Resposta:** `'CAB-001\r'`

Com `newline="\r\n"`, cada linha termina com dois caracteres. `read_bytes` os devolve como estão, e a divisão em `\n` deixa o `\r` no fim do SKU, então uma comparação com `CAB-001` falha. `read_text` esconderia a diferença, porque transforma as duas quebras em `\n`.

**Aula:** [A suíte no CI](../../../modules/m08/suite-in-ci/README.pt-BR.md)

## Questão 12

**Resposta:** Falso

É uma boa evidência, mas só para esses oito defeitos. O teste excluído pode ter protegido uma regra que nenhum deles quebra. Por isso, leia também a regra que o teste conferia, diga qual outro teste a confere e escreva esse motivo na mensagem do commit.

**Aula:** [Manter e remover testes](../../../modules/m08/test-maintenance/README.pt-BR.md), [Avaliar a suíte com defeitos plantados](../../../modules/m07/planted-defects/README.pt-BR.md)

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
