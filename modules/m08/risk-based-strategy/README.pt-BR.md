# Uma estratégia de testes por risco

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decidir o que testar primeiro pelo impacto e pela probabilidade de falha

## Pré-requisitos

[Testar código legado](../legacy-code/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Nunca há tempo para testar tudo, então alguém sempre escolhe. Uma estratégia deixa essa escolha visível: o que testar primeiro, em que nível e o que fica de fora por enquanto.

Escolha pelo risco. Para cada coisa que pode dar errado, faça duas perguntas:

- **Impacto.** Se acontecer, o que se perde, e alguém percebe? Um resultado errado que ninguém vê é pior do que um programa que para.
- **Probabilidade.** Há algo que torne isso provável? Procure fatos: o código muda muito, depende de algo de fora, tem muitas condições ou já falhou.

Alto, médio e baixo bastam. Um número como 7,5 pareceria exato, mas continuaria sendo uma opinião.

Comece pelo que é alto nos dois. Quando os dois discordam, olhe primeiro para o impacto: uma perda rara de dados merece um teste antes de um engano frequente e inofensivo. O que fica de fora também precisa de um motivo, escrito ao lado.

## Exemplos

Uma pequena loja fictícia vai começar a usar o Stockroom na semana que vem, e há dois dias para testá-lo. Isto é o que a equipe sabe, em uma tabela de riscos:

| O que pode dar errado | Impacto | Probabilidade | Decisão |
|---|---|---|---|
| Um pedido recusado de vários produtos tira as unidades de alguns deles | Alto: o estoque fica errado e ninguém percebe | Média: a operação muda vários produtos e pode falhar no meio | Primeiro, teste unitário |
| Um alerta que falhou conta como enviado | Alto: o comprador nunca fica sabendo | Alta: o servidor de e-mail parou duas vezes no mês passado | Primeiro, teste unitário com uma função fake de e-mail |
| Um nome longo na etiqueta é cortado uma letra antes | Baixo: as pessoas ainda entendem | Média: os nomes vêm de várias pessoas | Depois |
| O texto de ajuda de um comando tem um erro de digitação | Baixo | Baixa | Sem teste. Alguém lê uma vez antes do primeiro dia |

Antes de escrever um teste para a primeira linha, pergunte se a suíte já a protege. Um defeito plantado responde:

## Resultados esperados

```text
$ python practice/check.py tests/test_stock.py --show remove-all-changes-before-failing
.......FFF.                                                              [100%]
=================================== FAILURES ===================================
______ test_failed_remove_all_changes_nothing[amounts0-InsufficientStock] ______
suite/test_stock.py:60: in test_failed_remove_all_changes_nothing
    assert quantities(stock) == {"CAB-001": 10, "MOU-001": 3}
E   AssertionError: assert {'CAB-001': 9, 'MOU-001': 3} == {'CAB-001': 10, 'MOU-001': 3}
E     
E     Omitting 1 identical items, use -vv to show
E     Differing items:
E     {'CAB-001': 9} != {'CAB-001': 10}
E     Use -v to get more diff
_______ test_failed_remove_all_changes_nothing[amounts1-UnknownProduct] ________
suite/test_stock.py:60: in test_failed_remove_all_changes_nothing
    assert quantities(stock) == {"CAB-001": 10, "MOU-001": 3}
E   AssertionError: assert {'CAB-001': 9, 'MOU-001': 3} == {'CAB-001': 10, 'MOU-001': 3}
E     
E     Omitting 1 identical items, use -vv to show
E     Differing items:
E     {'CAB-001': 9} != {'CAB-001': 10}
E     Use -v to get more diff
_________ test_failed_remove_all_changes_nothing[amounts2-ValueError] __________
suite/test_stock.py:60: in test_failed_remove_all_changes_nothing
    assert quantities(stock) == {"CAB-001": 10, "MOU-001": 3}
E   AssertionError: assert {'CAB-001': 9, 'MOU-001': 3} == {'CAB-001': 10, 'MOU-001': 3}
E     
E     Omitting 1 identical items, use -vv to show
E     Differing items:
E     {'CAB-001': 9} != {'CAB-001': 10}
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED suite/test_stock.py::test_failed_remove_all_changes_nothing[amounts0-InsufficientStock]
FAILED suite/test_stock.py::test_failed_remove_all_changes_nothing[amounts1-UnknownProduct]
FAILED suite/test_stock.py::test_failed_remove_all_changes_nothing[amounts2-ValueError]
3 failed, 8 passed in 0.03s
```

`Stock` está protegido: três casos percebem o defeito. Os dois dias rendem mais em outra linha. Mas a resposta vale só para `Stock`. `SqliteStock` faz a mesma operação com outro código, então precisa da mesma pergunta.

A tabela não é uma prova. É uma decisão que outras pessoas podem ler e corrigir. Se alguém sabe que uma etiqueta errada fez sair um produto errado no mês passado, a terceira linha sobe.

## Erros comuns

Testar primeiro o que é fácil de testar. Dar "alto" a todas as linhas: aí a tabela não escolhe nada. Decidir a probabilidade por impressão quando o histórico do projeto tem os fatos. Fazer a tabela uma vez e nunca mais abri-la: um fornecedor novo ou um defeito novo a mudam.

## Segurança

Uma lista de riscos mostra onde um sistema é fraco. Guarde-a onde a equipe possa ler, e não a publique quando o sistema for real. Em um exemplo público, use dados fictícios.

## Atividade guiada

A loja também contou estes fatos:

1. **Importação de CSV.** O fornecedor mudou o arquivo três vezes neste ano. Uma linha lida do jeito errado muda a quantidade de um produto, e ninguém confere depois.
2. **Etiquetas.** O código não muda há anos. Quando uma etiqueta está errada, quem está na prateleira vê.
3. **Retiradas pela API.** Outro programa a chama. Se ela aceitasse mais unidades do que o estoque tem, seriam confirmados pedidos que não podem ser enviados. O código é curto e raramente muda.
4. **Alerta diário.** Quando ele falha, só o log avisa. O servidor de e-mail parou duas vezes no mês passado.
5. **Ordem da lista.** Os produtos vêm em ordem de SKU. Se a ordem mudasse, as pessoas levariam mais tempo para achar um.

Faça uma tabela com impacto, probabilidade e decisão para os cinco. Você tem tempo para testar dois deles. Diga quais dois, em que nível, e por que cada um dos outros pode esperar.

Depois pergunte se o projeto já protege uma parte do alerta:

```bash
python practice/check.py tests/test_alerts.py --show alert-recorded-before-sending
```

O resultado muda o seu plano? Compare com a [resposta](../answers/README.pt-BR.md#uma-estratégia-de-testes-por-risco).

## Resumo

Pergunte o que se perde e o que torna isso provável. Teste primeiro onde os dois são altos, confira o que já está protegido e escreva por que o resto pode esperar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Testar código legado](../legacy-code/README.pt-BR.md) · [Próxima: Revisar testes](../reviewing-tests/README.pt-BR.md)
