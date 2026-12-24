# Simulado de entrevista Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Nível:** Mid-level

**Como usar.** Reserve 45 minutos, com um relógio e sem outro material. Faça as etapas em ordem e pare cada uma quando o tempo acabar. Se puder, peça a uma pessoa que leia as perguntas. Avalie-se só no fim.

`mock-mid` · Dificuldade: média

## Etapa 1: Abertura (5 minutos)

Conte sobre um defeito difícil de encontrar. Como você chegou à causa, e o que ficou na suíte depois?

## Etapa 2: Conceitos (8 minutos)

Responda a cada pergunta em dois ou três minutos. Um: por que usar `monkeypatch.setenv` em vez de gravar em `os.environ` no teste? Dois: de que `autospec=True` protege você? Três: quando você abre o depurador `pdb` em vez de ler o traceback?

## Etapa 3: Leitura de um teste que falha (10 minutos)

`daily_alert` avisa o comprador sobre os produtos que precisam de reposição, uma vez por dia para cada um. Este teste falha com `RuntimeError: set STOCKROOM_MAIL_HOST to send mail`, uma mensagem da `send_mail` real. Explique por quê. Depois procure os outros problemas e escreva o teste de novo.

```python
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def test_alert():
    history = SqliteHistory(sqlite3.connect("alerts.db"))
    with patch("stockroom.mail.send_mail") as send_mail:
        daily_alert(Stock([MOUSE]), history)
    assert send_mail.called


# From stockroom/alerts.py:
#     from stockroom.mail import send_mail
#
#     def daily_alert(stock, history):
#         buyer = os.environ.get("STOCKROOM_BUYER", "buyer@example.com")
#
#         def send(subject, text):
#             send_mail(buyer, subject, text)
#
#         return notify(stock, send, history, date.today())
```

## Etapa 4: Testes no papel (14 minutos)

Escreva no papel os testes desta função. Você pode usar `Stock` e `Product` do Stockroom, em que `stock.remove` gera `InsufficientStock` quando não há unidades suficientes. Comece por uma lista de casos e só depois escreva código.

```python
def remove_and_warn(stock, sku, amount, send):
    """Take units from one product, and warn when it becomes low.

    send receives the SKU. It is called only when this removal takes the
    product from above its reorder point to the point or below it.
    When send raises OSError, the units stay out of the stock.
    A refused removal warns nobody.
    Return True if a warning was delivered, and False if not.
    """
```

## Etapa 5: Uma situação no trabalho (5 minutos)

É sexta-feira à tarde. Um colega corrigiu um defeito em uma linha e quer entregar sem teste: "Conferi à mão, e o cliente está esperando." O que você diz e faz?

## Etapa 6: Suas perguntas (3 minutos)

O que você quer saber sobre os nossos testes e o nosso modo de trabalhar?

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Respostas](answers/README.pt-BR.md)
