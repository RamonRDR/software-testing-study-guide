# Encontrar o commit com git bisect

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar um teste como verificação do git bisect para achar o commit que quebrou uma regra

## Pré-requisitos

[Testes de regressão](../regression-tests/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`. Você também precisa do Git, que usou para baixar o guia.

## Conceitos

Às vezes uma regra funcionava no mês passado e não funciona hoje, e há muitos commits entre os dois momentos. O `git bisect` encontra o commit que a quebrou. Você informa um commit ruim, em que a regra está quebrada, e um commit bom, mais antigo, em que ela ainda funcionava. O Git leva você a um commit no meio e pergunta qual dos dois ele é. Cada resposta elimina metade dos commits que restam, então mil commits precisam de cerca de dez respostas.

Um teste pode responder no seu lugar. Com `git bisect run`, o Git executa um comando em cada commit e lê o código de saída: 0 significa bom, e 1 significa ruim. O pytest termina com 0 quando todos os testes passam e com 1 quando algum teste falha.

A cada passo, o Git troca os arquivos da pasta pelos de outro commit. Por isso o teste deve estar em um arquivo que não está em nenhum commit. O Git não mexe nesse arquivo.

## Exemplos

Você vai praticar em um repositório separado, e não no do guia. Um pequeno script o cria, com 12 commits, ao lado da pasta do guia:

```bash
python practice/m06/bisecting-history/example/make_history.py ../../shop-history
cd ../../shop-history
git log --oneline
```

```text
24aa3fe Correct the opening hours
dc18958 Add the opening hours
8e21fb5 Shorten the cost rule
c458e10 Name the cost
2d2deae Mention the weekend
43c31e8 Simplify the weekend rule
54166a8 Describe the module
b647b52 Explain the delivery cost
d3064c8 Add the delivery cost
f158ab5 Explain the delivery day
f753ef0 Add a README
337e827 Add the delivery day
```

O commit mais novo está em cima. A pasta também tem `test_thursday.py`, que não está em nenhum commit:

```python
from datetime import date

from delivery import delivery_day


def test_order_on_thursday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 14)) == date(2027, 1, 18)
```

Em `HEAD`, o commit atual, este teste falha. `HEAD~11` é o commit 11 passos antes dele, o primeiro, em que a regra estava certa. Comece pelo commit ruim e depois informe o bom:

```bash
git bisect start HEAD HEAD~11
git bisect run python -m pytest -q test_thursday.py
git show refs/bisect/bad
git bisect reset
```

## Resultados esperados

O Git e o pytest escrevem mais do que isto. Estas são as linhas que importam:

```text
Bisecting: 5 revisions left to test after this (roughly 3 steps)
[54166a8df84ece5b01fc51f6bd7dd27043f03381] Describe the module
1 passed in 0.01s
Bisecting: 2 revisions left to test after this (roughly 2 steps)
[c458e10f5eaa7f7e7057d6950dabd71379ba46fa] Name the cost
1 failed in 0.02s
Bisecting: 0 revisions left to test after this (roughly 1 step)
[2d2deaec4203f32eafcb6355867eb89b5e2ca2a6] Mention the weekend
1 failed in 0.02s
Bisecting: 0 revisions left to test after this (roughly 0 steps)
[43c31e895955ccf804bb077747577e1669474441] Simplify the weekend rule
1 failed in 0.01s
43c31e895955ccf804bb077747577e1669474441 is the first bad commit
    Simplify the weekend rule
```

Bastaram quatro execuções do teste. O commit encontrado não é um dos últimos, e a mensagem dele só fala de uma simplificação. `git show refs/bisect/bad` mostra a mudança, porque `refs/bisect/bad` é o nome que o Git dá ao commit encontrado:

```diff
-    while day.weekday() >= 5:
+    if day.weekday() > 5:
```

Agora você tem a causa, e não só o sintoma: com `>`, o sábado, que é o número 5, deixou de fazer parte do fim de semana. O último comando, `git bisect reset`, leva a pasta de volta ao commit mais novo.

## Erros comuns

Trocar os dois commits: o ruim vem primeiro. Usar como bom um commit em que o teste não consegue ser executado, por exemplo porque a função ainda não existia: o pytest termina com 2, e o Git entende como ruim qualquer código de 1 a 127, exceto 125, que significa "pule este commit". Usar um teste que falha só às vezes: uma resposta errada leva ao commit errado. Esquecer `git bisect reset` e trabalhar em um commit antigo.

## Segurança

O bisect troca os arquivos da pasta muitas vezes. Antes de usá-lo no seu próprio projeto, salve as suas mudanças em um commit. O script desta aula recusa uma pasta que já existe e uma que fica dentro de outro repositório. Quando terminar a atividade, você pode apagar `shop-history`.

## Atividade guiada

No mesmo repositório há outro defeito. A regra é "pedidos de 10 unidades ou mais têm entrega grátis", mas hoje um pedido de 10 unidades paga.

1. Na pasta `shop-history`, escreva `test_cost.py` com um teste para essa regra. A função é `delivery_cost(units)`, em `delivery.py`. Veja o teste falhar.
2. Com `git log --oneline`, escolha um commit bom em que essa função já existia.
3. Execute o bisect com o seu teste. Que commit quebrou a regra, e o que mudou nele?
4. Volte ao commit mais novo com `git bisect reset`.

Compare com a [resposta](../answers/README.pt-BR.md#encontrar-o-commit-com-git-bisect).

## Resumo

Dê ao Git um commit ruim, um bom e um teste que responda sem dúvida. Em poucos passos, ele mostra a mudança que quebrou a regra.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Testes de regressão](../regression-tests/README.pt-BR.md)
