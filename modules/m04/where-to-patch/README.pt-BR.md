# Onde aplicar o patch e autospec

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aplicar o patch no nome onde ele é consultado e recusar chamadas que o objeto real recusaria

## Pré-requisitos

[Objetos mock e verificação de chamadas](../mock-objects/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

`patch`, também de `unittest.mock`, faz duas coisas de uma vez: coloca um mock no lugar de um nome e devolve o original no fim do bloco `with`. O nome é escrito como texto, com o módulo na frente.

Qual módulo? `alerts.py` começa com esta linha:

```python
from stockroom.mail import send_mail
```

Ela cria um segundo nome, `stockroom.alerts.send_mail`, para a mesma função. É esse nome que `daily_alert` usa. Se você troca o nome em `stockroom.mail`, o de `stockroom.alerts` continua se referindo à função real. A regra é aplicar o patch no nome do módulo que o usa.

Há uma segunda armadilha. Um mock comum aceita quaisquer argumentos, até os que a função real recusaria. Com `autospec=True`, o mock copia os parâmetros da função real e gera `TypeError` para uma chamada que não se encaixa.

## Exemplos

O mesmo teste, com o patch em dois lugares. Uma fixture com `autouse=True` é executada para cada teste sem ser pedida. Esta garante que nenhum servidor de e-mail esteja configurado:

```python
# from practice/m04/where-to-patch/example/test_where.py
@pytest.fixture(autouse=True)
def no_mail_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)


def test_patch_where_the_function_is_defined():
    with patch("stockroom.mail.send_mail") as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once()


def test_patch_where_the_name_is_used():
    with patch("stockroom.alerts.send_mail") as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once()
```

O segundo arquivo chama `send_mail` de um jeito impossível, sem assunto e sem texto:

```python
# practice/m04/where-to-patch/example/test_autospec.py
from unittest.mock import patch

import pytest

from stockroom import alerts


def test_a_plain_patch_accepts_an_impossible_call():
    with patch("stockroom.alerts.send_mail") as mail:
        alerts.send_mail("ana@example.com")
    mail.assert_called_once_with("ana@example.com")


def test_autospec_refuses_it_like_the_real_function():
    with patch("stockroom.alerts.send_mail", autospec=True):
        with pytest.raises(TypeError, match="missing a required argument: 'subject'"):
            alerts.send_mail("ana@example.com")
```

```bash
python -m pytest -q --tb=short practice/m04/where-to-patch/example/test_where.py
python -m pytest -q --tb=short practice/m04/where-to-patch/example/test_autospec.py
```

## Resultados esperados

No primeiro arquivo, o patch em `stockroom.mail` não alcançou `daily_alert`. A `send_mail` real foi chamada, e parou porque não havia servidor:

```text
$ python -m pytest -q --tb=short practice/m04/where-to-patch/example/test_where.py
F.                                                                       [100%]
=================================== FAILURES ===================================
___________________ test_patch_where_the_function_is_defined ___________________
practice/m04/where-to-patch/example/test_where.py:30: in test_patch_where_the_function_is_defined
    alerts.daily_alert(make_stock(), NothingSent())
stockroom/alerts.py:38: in daily_alert
    return notify(stock, send, history, date.today())
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
stockroom/alerts.py:21: in notify
    send(f"Products to restock: {len(skus)}", "\n".join(skus))
stockroom/alerts.py:36: in send
    send_mail(buyer, subject, text)
stockroom/mail.py:11: in send_mail
    raise RuntimeError("set STOCKROOM_MAIL_HOST to send mail")
E   RuntimeError: set STOCKROOM_MAIL_HOST to send mail
=========================== short test summary info ============================
FAILED practice/m04/where-to-patch/example/test_where.py::test_patch_where_the_function_is_defined
1 failed, 1 passed in 0.03s
```

No segundo, os dois testes passam. O patch comum aceitou uma chamada que quebraria em produção, e o `autospec` a recusou:

```text
$ python -m pytest -q --tb=short practice/m04/where-to-patch/example/test_autospec.py
..                                                                       [100%]
2 passed in 0.01s
```

## Erros comuns

Aplicar o patch no módulo que define a função, embora outro tenha importado o nome: a função real é executada. Desistir do `autospec` porque ele gera `TypeError`: leia primeiro a mensagem, já que a chamada pode mesmo estar errada. Usar `patch` quando o código recebe a dependência como parâmetro: passe o dublê. Esperar demais do `autospec`: ele confere os parâmetros, não se os valores fazem sentido.

## Segurança

Um patch no lugar errado executa a coisa real. Antes de aplicar um patch em algo que envia, paga ou apaga, garanta que o ambiente de teste não tenha endereço nem senha reais, como faz a fixture `no_mail_server`.

## Atividade guiada

O teste de `practice/m04/where-to-patch/start` tem o patch no lugar errado:

```python
# from practice/m04/where-to-patch/start/test_daily_alert.py
def test_the_buyer_receives_the_alert(monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    with patch("stockroom.mail.send_mail") as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once_with("ana@example.com", "Products to restock: 1", "MOU-001")
```

Execute o verificador e encontre, na saída, a linha que mostra a função real em execução:

```bash
python practice/check.py m04/where-to-patch
```

Depois trabalhe em duas etapas, com o verificador depois de cada uma:

1. Corrija o lugar do patch. Qual defeito ainda passa sem ser encontrado, e o que aconteceria em produção?
2. Acrescente `autospec=True`.

Compare com a [resposta](../answers/README.pt-BR.md#onde-aplicar-o-patch-e-autospec).

## Resumo

Aplique o patch no nome onde ele é usado, não onde ele nasceu. Use `autospec=True`, para que o mock recuse as chamadas que a função real recusaria.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Objetos mock e verificação de chamadas](../mock-objects/README.pt-BR.md) · [Próxima: Controlar tempo e aleatoriedade](../controlling-time/README.pt-BR.md)
