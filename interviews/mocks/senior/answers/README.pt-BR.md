# Simulado de entrevista Senior: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Outras respostas podem ser tão boas quanto esta. Use a rubrica para avaliar o que a sua tem.

## Etapa 1: Abertura (5 minutos)

Em uma equipe anterior, pedi um teste em cada correção e também que cada classe tivesse o seu arquivo de testes, com mocks para tudo ao redor. A primeira regra era boa. A segunda nos custou um ano. A suíte era rápida e sempre verde, mas as partes não se encaixavam: dois defeitos da importação chegaram a clientes, porque um mock devolvia uma lista onde o código real devolvia um objeto. Cada reorganização quebrava dezenas de testes. Hoje eu pediria testes de comportamento, com objetos reais onde eles são rápidos, e alguns testes da ligação com o banco. Também olharia os defeitos que escaparam a cada trimestre, para que uma regra ruim minha aparecesse em três meses, e não em doze.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Admite uma decisão própria, e não de outros
- Mostra a consequência com fatos
- Diz o que faria diferente hoje, e como o engano apareceria mais cedo

## Etapa 2: Conceitos (10 minutos)

Um: não. Pergunto qual regra o defeito quebra. Se a regra existe, escrevo o teste. Se ninguém prometeu aquele comportamento, ou se o resultado é igual para toda entrada, não há o que proteger. Por exemplo, `<` no lugar de `<=` em um laço que procura o maior valor só muda qual de dois valores iguais fica.

Dois: o teste precisa de algo que outro preparou, como uma linha em um banco compartilhado ou uma variável. Executo-o depois de metade dos testes que vêm antes dele e divido até achar o que ajuda. Aí o teste precisa preparar os próprios dados.

Três: a origem do resultado esperado. Em um teste de regressão, ele vem da regra, então uma falha significa que o defeito voltou. Em um teste de caracterização, ele vem do código de hoje, certo ou errado, então uma falha só significa que algo mudou. Alguém precisa decidir se a mudança é boa.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Dá um caso em que um sobrevivente não precisa de teste
- Lê a falha sozinho como uma preparação que falta e diz como procurar
- Separa os dois tipos de teste pela origem do resultado esperado
- Diz o que significa a falha de cada um

## Etapa 3: Revisão de um pull request (15 minutos)

O mais grave está no código: `receive` é executada antes de `remove`. Quando a origem recusa, o destino já tem 11 unidades a mais, e a promessa "todas ou nenhuma" é quebrada. O segundo teste não vê isso, porque só olha a origem. Meu comentário: "Com 11 unidades, o destino termina com 13. O teste só confere a origem. Você pode conferir os dois estoques?" Os nomes também poderiam dizer a regra. Estes testes mostram as duas falhas que podem impedir uma transferência:

```python
def test_a_refused_transfer_changes_neither_stock():
    source, target = cables(10), cables(2)
    with pytest.raises(InsufficientStock):
        transfer(source, target, "CAB-001", 11)
    assert source.get("CAB-001").quantity == 10
    assert target.get("CAB-001").quantity == 2


def test_an_unknown_product_in_the_target_changes_nothing():
    source, target = cables(10), Stock()
    with pytest.raises(UnknownProduct):
        transfer(source, target, "CAB-001", 3)
    assert source.get("CAB-001").quantity == 10
```

O primeiro falha hoje, com 13 onde espera 2. O segundo passa hoje, mas falharia se alguém só trocasse a ordem das duas linhas: as unidades sairiam da origem e não chegariam a lugar nenhum. Então eu sugeriria:

```python
def transfer(source, target, sku, amount):
    """Move units of one product to another stock, all of them or none."""
    target.get(sku)  # Refuse an unknown product before anything changes.
    source.remove(sku, amount)
    target.receive(sku, amount)
```

Eu também diria o que está bom: o caso da recusa foi lembrado, e os dados são fáceis de ler. E ofereceria olhar junto, porque é uma das primeiras revisões dessa pessoa.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Encontra que uma transferência recusada muda o destino
- Explica por que a cobertura total e os testes verdes não mostraram isso
- Escreve um teste que falha neste código e pensa no produto desconhecido
- Deixa comentários com um fato, a consequência e uma sugestão, em tom respeitoso

## Etapa 4: Testes no papel (15 minutos)

Registro o que ela faz hoje, e cada decisão no código me dá uma pergunta: o que acontece com 0 unidades, com três e quatro linhas, com 10 e 11 unidades, com e sem `urgent`? O caso menos visível junta dois deles: uma linha com 0 unidades não conta para o limite de três.

```python
import pytest

ONE, TWO, THREE, FOUR = ("CAB-001", 1), ("CAB-002", 2), ("CAB-003", 3), ("CAB-004", 4)
EMPTY = ("CAB-009", 0)


@pytest.mark.parametrize(("items", "expected"), [
    pytest.param([], "", id="nothing"),
    pytest.param([ONE], "001:1;", id="one line"),
    pytest.param([EMPTY, TWO], "002:2;", id="zero is left out"),
    pytest.param([ONE, TWO, THREE], "001:1;002:2;003:3;", id="three lines"),
    pytest.param([ONE, TWO, THREE, FOUR], "4 lines|001:1;002:2;003:3;004:4;", id="four lines"),
    pytest.param([ONE, TWO, THREE, EMPTY], "001:1;002:2;003:3;", id="zero is not counted"),
])
def test_text_of_the_list(items, expected):
    assert pick_text(items) == expected


@pytest.mark.parametrize(("quantity", "urgent", "expected"), [
    (10, 1, "001:10;"),
    (11, 1, "001:11!;"),
    (11, 0, "001:11;"),
])
def test_mark_of_large_urgent_lines(quantity, urgent, expected):
    assert pick_text([("CAB-001", quantity)], urgent) == expected


def test_products_with_the_same_number_look_the_same():
    assert pick_text([("CAB-001", 1), ("MOU-001", 1)]) == "001:1;001:1;"
```

O último teste registra algo estranho: a lista não distingue um cabo de um mouse com o mesmo número. Eu não corrigiria agora, porque alguém pode saber lê-la. Eu perguntaria: isso causa enganos? Outro programa lê este texto? Por que o total só aparece a partir de quatro linhas? Na semana que vem, só o caso de quatro linhas deve mudar. Se outro falhar, mudei demais.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Tira os resultados esperados do código de hoje, sem corrigi-los
- Cobre os dois lados dos limites: 0 unidades, três linhas, 10 unidades
- Combina condições, como uma linha com 0 unidades e a contagem
- Percebe algo estranho e pergunta antes de mudar

## Etapa 5: Uma situação no trabalho (10 minutos)

Primeiro a loja, depois a suíte. Guardamos o arquivo de sexta, damos à loja a lista dos 40 produtos e procuramos outras lojas com o mesmo problema. Com o arquivo, repito a falha, reduzo a poucas linhas e vejo um teste falhar antes de corrigirmos o código.

À direção eu diria: "A cobertura nos diz que o código foi executado. Ela não diz que um resultado errado seria visto. Nossos testes conferiam as linhas importadas, e nenhum comparava quantas linhas entraram com quantas saíram." Não cito uma pessoa, porque a revisão e a suíte também deixaram passar.

Depois prometo pouco, com datas. Nesta semana: o teste de regressão e uma verificação de que as linhas boas mais as relatadas são iguais às linhas do arquivo. Neste mês: nas cinco operações que mudam o estoque, plantamos defeitos que perdem dados em silêncio e vemos quais sobrevivem. Eu não prometeria que isso nunca mais acontece, nem pediria 100% de cobertura. Em um mês, volto com a lista dos sobreviventes.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Cuida dos usuários e guarda a evidência antes de mudar o código
- Explica o limite da cobertura em palavras que a direção entende
- Procura o tipo de defeito, e não só este
- Faz poucas promessas, com datas e um modo de conferi-las, e não culpa ninguém

## Etapa 6: Suas perguntas (5 minutos)

Eu perguntaria quatro coisas. Quem decide que uma versão pode sair quando um teste está vermelho? O que vocês esperam que esteja diferente na suíte um ano depois da minha chegada, e como vão perceber? Quanto do tempo da equipe vai para consertar testes? E em qual parte do sistema ninguém quer mexer? A última resposta me diz onde está o risco e se as pessoas podem falar dele abertamente. Se a primeira resposta for "depende do cliente", eu pediria o último exemplo.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Pergunta quem decide e como o sucesso será medido
- Procura os riscos e os custos da suíte atual
- Usa as respostas para decidir e pede um exemplo concreto

**Aula:** [Avaliar a suíte com defeitos plantados](../../../../modules/m07/planted-defects/README.pt-BR.md), [Testes que dependem da ordem](../../../../modules/m07/order-dependence/README.pt-BR.md), [O que a cobertura não prova](../../../../modules/m07/what-coverage-misses/README.pt-BR.md), [Testar código legado](../../../../modules/m08/legacy-code/README.pt-BR.md), [Revisar testes](../../../../modules/m08/reviewing-tests/README.pt-BR.md), [Uma estratégia de testes por risco](../../../../modules/m08/risk-based-strategy/README.pt-BR.md)

## Navegação

[Guia](../../../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
