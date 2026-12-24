# Simulado de entrevista Junior: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Outras respostas podem ser tão boas quanto esta. Use a rubrica para avaliar o que a sua tem.

## Etapa 1: Abertura (3 minutos)

Nos estudos, trabalhei com um pequeno estoque. Uma regra diz que ninguém pode retirar mais unidades do que há. Meu primeiro teste retirava 25 unidades de 10 e esperava uma recusa. Ele passava, mas também passaria se o código recusasse retirar exatamente 10. Então acrescentei dois casos: 10 unidades, que deve funcionar, e 11, que deve ser recusado. Para ver se eram úteis, troquei `>` por `>=` no código, e o caso de 10 falhou. Desde então, procuro primeiro o limite e vejo cada teste novo falhar uma vez.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Conta um caso concreto, com uma regra e valores
- Diz qual engano o teste encontra
- Mostra algo que aprendeu, e conta em menos de três minutos

## Etapa 2: Conceitos (6 minutos)

Um: `F` significa que o próprio teste falhou, por exemplo em um `assert`. `E` significa que algo fora dele quebrou, como uma fixture que não conseguiu abrir um arquivo, então leio a fixture, e não o teste.

Dois: `skip` não executa o teste, e eu o uso quando o teste não pode ser executado aqui, por exemplo em outro sistema operacional. `xfail` executa e espera uma falha, para um defeito conhecido que ninguém corrigiu ainda. Os dois precisam de um motivo, e nenhum serve para esconder um teste vermelho.

Três: a função pode ter mudado os dados antes de recusar. O usuário vê um erro e acredita que nada aconteceu, mas algumas unidades sumiram. Por isso comparo o estado de antes e de depois da recusa.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Separa a falha do teste de um erro na preparação
- Dá um uso adequado para `skip` e um para `xfail`
- Cita que os dados devem continuar iguais depois da recusa

## Etapa 3: Leitura de um teste (7 minutos)

O nome não diz qual regra quebrou. Há três situações em um teste, então a primeira falha esconde as outras. `"MOU-001" in result` também passaria se a lista tivesse o cabo, que não está com estoque baixo. E o último passo retira 5 cabos, o que deixa 5 com ponto de reposição 4: ele nunca testa a passagem do estoque normal para o estoque baixo. Eu escreveria três testes com uma fixture e compararia a lista completa:

```python
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=5, reorder_point=5),
    ])


def test_only_the_product_at_its_reorder_point_is_listed(stock):
    assert stock.to_restock() == ["MOU-001"]


def test_a_product_above_its_reorder_point_leaves_the_list(stock):
    stock.receive("MOU-001", 1)
    assert stock.to_restock() == []


def test_a_product_that_falls_to_its_reorder_point_is_listed(stock):
    stock.remove("CAB-001", 6)
    assert stock.to_restock() == ["CAB-001", "MOU-001"]
```

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Percebe que um teste cobre várias situações e tem um nome vazio
- Explica por que `in` aceita uma lista errada
- Vê que o último passo não chega ao limite
- Propõe testes com uma ação e resultados completos

## Etapa 4: Testes no papel (9 minutos)

A regra tem quatro grupos, então há três limites: entre 0 e 1, entre 5 e 6 e entre 20 e 21. Testo os dois vizinhos de cada um. Uma caixa de 12 kg não acrescentaria nada, porque 6 e 20 já representam o grupo do meio. Os pesos recusados ficam em um teste próprio, porque o resultado esperado é um erro.

```python
import pytest


@pytest.mark.parametrize(("weight", "expected"), [
    pytest.param(1, "top", id="lightest box"),
    pytest.param(5, "top", id="last on the top shelf"),
    pytest.param(6, "middle", id="first in the middle"),
    pytest.param(20, "middle", id="last in the middle"),
    pytest.param(21, "floor", id="first on the floor"),
])
def test_the_weight_decides_the_shelf(weight, expected):
    assert shelf(weight) == expected


@pytest.mark.parametrize("weight", [0, -1])
def test_a_weight_below_one_is_refused(weight):
    with pytest.raises(ValueError):
        shelf(weight)
```

Eu também perguntaria o que deve acontecer com 5,5 kg ou com texto, porque a regra só fala de quilogramas inteiros.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Testa os dois lados dos limites em 5 e em 20
- Inclui o menor peso válido e os recusados
- Escreve testes que o pytest poderia executar, com nomes ou IDs claros
- Explica as escolhas e pergunta o que a regra não diz

## Etapa 5: Suas perguntas (5 minutos)

Eu perguntaria três coisas. Quando um teste impediu pela última vez que um defeito chegasse a um usuário? A resposta mostra se a suíte é útil, melhor do que o número de testes. O que acontece aqui quando um teste está vermelho e a mudança é urgente? E quem revisa os testes de quem acabou de chegar? Quero aprender, então gostaria de saber como vou receber comentários sobre as minhas primeiras semanas de trabalho.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Pergunta sobre o trabalho diário, e não só sobre as ferramentas
- Pergunta algo cuja resposta mudaria uma decisão
- Mostra interesse em aprender e em receber comentários

**Aula:** [Ler relatórios e códigos de saída](../../../../modules/m01/reading-reports/README.pt-BR.md), [Marcadores, skip e xfail](../../../../modules/m01/markers-skip-xfail/README.pt-BR.md), [Preparar, agir, verificar](../../../../modules/m01/arrange-act-assert/README.pt-BR.md), [Valores-limite](../../../../modules/m02/boundary-values/README.pt-BR.md), [Estado depois de uma falha](../../../../modules/m02/state-after-failure/README.pt-BR.md), [Sua primeira fixture](../../../../modules/m03/first-fixture/README.pt-BR.md)

## Navegação

[Guia](../../../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
