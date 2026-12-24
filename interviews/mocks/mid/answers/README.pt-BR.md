# Simulado de entrevista Mid-level: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Outras respostas podem ser tão boas quanto esta. Use a rubrica para avaliar o que a sua tem.

## Etapa 1: Abertura (5 minutos)

Uma loja disse que alguns alertas de reposição não chegavam. Não conseguíamos repetir, então comparei os dias com e sem alertas. Nos dias ruins, o log tinha um erro do servidor de e-mail pela manhã. Isso me deu a entrada que faltava: uma entrega que falha. Escrevi um teste com um `send` que gera `OSError` e uma segunda chamada no mesmo dia. Ele falhou, porque o código registrava o alerta antes de enviá-lo, e a segunda chamada o encontrava como já enviado. A correção mudou uma linha de lugar. O teste ficou, com o nome da regra: um alerta que falhou é tentado de novo. Aprendi a perguntar primeiro o que foi diferente no dia ruim.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Descreve o caminho até a causa, com evidência e não sorte
- Mostra como fez a falha se repetir
- Deixa um teste de regressão e diz qual regra ele protege
- Separa o que se sabia do que se supunha

## Etapa 2: Conceitos (8 minutos)

Um: `os.environ` pertence ao processo inteiro. Se o meu teste grava nele e ninguém desfaz, o próximo teste vê o meu valor e pode falhar ou passar pelo motivo errado. `monkeypatch` devolve o valor antigo no fim, mesmo quando o teste falha.

Dois: de um mock que aceita qualquer coisa. Um `Mock` comum aceitaria `send_mail("ana@example.com")` sem o assunto e o texto, e o teste passaria enquanto o programa falha. Com `autospec=True`, essa chamada gera `TypeError`, como a função real faria.

Três: leio primeiro o traceback, porque muitas vezes ele mostra a linha e o valor. Abro o `pdb` quando os valores finais estão errados e não vejo como o código chegou ali, por exemplo em um laço. Antes de imprimir um valor, digo o que espero.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Explica o efeito sobre outros testes, também depois de uma falha
- Explica que um mock comum aceita chamadas que a função real recusa
- Usa o traceback e o depurador para necessidades diferentes
- Dá um exemplo em pelo menos duas respostas

## Etapa 3: Leitura de um teste que falha (10 minutos)

O patch está no lugar errado. `alerts.py` tem o seu próprio nome para a função, `stockroom.alerts.send_mail`, e esse nome continua apontando para a real. Definir a variável `STOCKROOM_MAIL_HOST` seria uma correção perigosa: o teste poderia enviar uma mensagem de verdade.

Há mais problemas. O arquivo `alerts.db` fica na pasta, então, depois de uma execução boa, a segunda no mesmo dia não enviaria nada. A conexão nunca é fechada. O comprador depende do computador em que o teste é executado. E `send_mail.called` aceita qualquer destinatário e qualquer texto.

```python
import sqlite3
from contextlib import closing
from unittest.mock import patch

from stockroom.alerts import daily_alert
from stockroom.database import SqliteHistory
from stockroom.rules import Product
from stockroom.stock import Stock

MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def test_the_buyer_receives_the_products_to_restock(monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")

    with closing(sqlite3.connect(":memory:")) as connection:
        with patch("stockroom.alerts.send_mail", autospec=True) as send_mail:
            daily_alert(Stock([MOUSE]), SqliteHistory(connection))

    send_mail.assert_called_once_with("ana@example.com", "Products to restock: 1", "MOU-001")
```

A data ainda vem do relógio, mas não muda este resultado, porque o banco está vazio e a função é executada uma só vez.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Explica por que a função real foi chamada
- Encontra o arquivo compartilhado e o que ele causa em uma segunda execução
- Percebe a variável de ambiente ou a verificação fraca
- Escreve um teste que confere destinatário, assunto e texto sem um servidor real

## Etapa 4: Testes no papel (14 minutos)

Meus casos, com ponto de reposição 4: de 10 para 4 avisa, porque o próprio ponto já conta como estoque baixo. De 6 para 5 não avisa. De 4 para 3 também não, porque o estoque já estava baixo. Uma recusa não avisa ninguém e não muda nada. Um aviso que falha devolve `False`, e as unidades saem mesmo assim. O estoque é o real, porque é rápido. Só `send` precisa de um dublê: o método `append` de uma lista, ou uma função que gera `OSError`.

```python
import pytest

from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock


def cables(quantity):
    return Stock([Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)])


def broken_send(sku):
    raise OSError("server is down")


def test_the_removal_that_reaches_the_reorder_point_warns_once():
    stock, warned = cables(10), []
    assert remove_and_warn(stock, "CAB-001", 6, warned.append) is True
    assert warned == ["CAB-001"]
    assert stock.get("CAB-001").quantity == 4


@pytest.mark.parametrize("quantity", [
    pytest.param(6, id="still above the point"),
    pytest.param(4, id="already low"),
])
def test_other_removals_warn_nobody(quantity):
    stock, warned = cables(quantity), []
    assert remove_and_warn(stock, "CAB-001", 1, warned.append) is False
    assert warned == []
    assert stock.get("CAB-001").quantity == quantity - 1


def test_a_refused_removal_warns_nobody_and_changes_nothing():
    stock, warned = cables(10), []
    with pytest.raises(InsufficientStock):
        remove_and_warn(stock, "CAB-001", 11, warned.append)
    assert warned == []
    assert stock.get("CAB-001").quantity == 10


def test_the_units_leave_even_if_the_warning_fails():
    stock = cables(10)
    assert remove_and_warn(stock, "CAB-001", 6, broken_send) is False
    assert stock.get("CAB-001").quantity == 4
```

O caso do produto que já estava com estoque baixo é o mais fácil de esquecer. Sem ele, uma função que avisa a cada retirada passaria.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Cobre os três pontos de partida: o estoque fica baixo, continua acima, já estava baixo
- Testa a recusa, sem aviso e sem mudança
- Testa a entrega que falha, e confere as unidades e o valor devolvido
- Usa o estoque real, e um dublê só para `send`

## Etapa 5: Uma situação no trabalho (5 minutos)

Eu ofereceria ajuda antes de discutir: "Mostre como você conferiu à mão." Esses passos já são o teste, com uma entrada e um resultado esperado, então podemos escrevê-lo juntos em dez minutos. Executamos no código antigo, para ver que falha pelo motivo do relato, e depois na linha nova. Se o cliente realmente perde dinheiro a cada minuto, aceito que a correção vá primeiro. Mas aí a tarefa do teste existe antes da entrega, com um nome e a segunda-feira como data, e observamos o programa depois da entrega. Uma correção de uma linha pode se perder em uma linha, quando alguém a simplifica. O teste é o que conta a essa pessoa por que a linha está ali.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Ajuda o colega em vez de só recusar
- Quer ver o teste falhar no código antigo
- Pesa a urgência e não deixa promessa sem nome e data

## Etapa 6: Suas perguntas (3 minutos)

Quanto tempo vocês esperam pelo resultado da suíte depois de uma mudança, e o que fazem enquanto esperam? Como testam as partes que dependem de outras empresas, como pagamento ou e-mail? E contem sobre o último defeito que chegou a um usuário: o que mudaram depois? A terceira resposta é a que mais me interessa, porque mostra se a equipe procura a causa ou um culpado.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Pergunta sobre tempo, dependências ou defeitos que escaparam, e não sobre nomes de ferramentas
- Explica por que a resposta importa
- Usa o tempo para duas ou três perguntas, com espaço para as respostas

**Aula:** [Substituir valores com monkeypatch](../../../../modules/m04/monkeypatch/README.pt-BR.md), [Onde aplicar o patch e autospec](../../../../modules/m04/where-to-patch/README.pt-BR.md), [Quando há mocks demais](../../../../modules/m04/too-many-mocks/README.pt-BR.md), [Um banco SQLite isolado](../../../../modules/m05/sqlite-isolation/README.pt-BR.md), [Depurar com pdb](../../../../modules/m06/debugging-with-pdb/README.pt-BR.md), [Testes de regressão](../../../../modules/m06/regression-tests/README.pt-BR.md)

## Navegação

[Guia](../../../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
