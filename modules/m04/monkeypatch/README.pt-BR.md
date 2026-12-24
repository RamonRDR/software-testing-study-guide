# Substituir valores com monkeypatch

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Substituir atributos e variáveis de ambiente só durante um teste

## Pré-requisitos

[Fakes escritos à mão](../hand-written-fakes/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Nem todo código recebe suas dependências. `daily_alert` chama `send_mail` diretamente e lê o comprador de uma variável de ambiente, um valor com nome que o sistema entrega a um programa. Para testá-la sem mudá-la, você troca esses valores por fora.

O perigo é o que vem depois. Um módulo e o `os.environ` são compartilhados por todos os testes da execução, então uma troca que ninguém desfaz chega ao próximo teste.

`monkeypatch` é uma fixture do pytest que faz a mudança e a desfaz quando o teste termina, mesmo que ele tenha falhado:

- `monkeypatch.setattr(alerts, "send_mail", replacement)` muda um atributo de um módulo ou objeto.
- `monkeypatch.setenv("NAME", "value")` define uma variável de ambiente.
- `monkeypatch.delenv("NAME", raising=False)` a remove, sem erro se ela não existia.

## Exemplos

Nos dois arquivos, uma fixture troca `send_mail` por um spy que guarda o destinatário:

```python
# from practice/m04/monkeypatch/example/test_by_hand.py
@pytest.fixture
def mails(monkeypatch):
    sent = []

    def send_mail(recipient, subject, text):
        sent.append(recipient)

    monkeypatch.setattr(alerts, "send_mail", send_mail)
    return sent
```

O primeiro arquivo define a variável à mão:

```python
# from practice/m04/monkeypatch/example/test_by_hand.py
def test_the_configured_buyer_receives_the_alert(mails):
    os.environ["STOCKROOM_BUYER"] = "ana@example.com"
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]


def test_without_configuration_the_default_buyer_receives_it(mails):
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["buyer@example.com"]
```

O segundo usa `monkeypatch` também para a variável:

```python
# from practice/m04/monkeypatch/example/test_with_monkeypatch.py
def test_the_configured_buyer_receives_the_alert(mails, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]


def test_without_configuration_the_default_buyer_receives_it(mails, monkeypatch):
    monkeypatch.delenv("STOCKROOM_BUYER", raising=False)
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["buyer@example.com"]
```

```bash
python -m pytest -q --tb=short practice/m04/monkeypatch/example/test_by_hand.py
python -m pytest -q --tb=short practice/m04/monkeypatch/example/test_with_monkeypatch.py
```

## Resultados esperados

No primeiro arquivo, o primeiro teste passa, e o segundo recebe o comprador que o primeiro deixou para trás:

```text
$ python -m pytest -q --tb=short practice/m04/monkeypatch/example/test_by_hand.py
.F                                                                       [100%]
=================================== FAILURES ===================================
___________ test_without_configuration_the_default_buyer_receives_it ___________
practice/m04/monkeypatch/example/test_by_hand.py:42: in test_without_configuration_the_default_buyer_receives_it
    assert mails == ["buyer@example.com"]
E   AssertionError: assert ['ana@example.com'] == ['buyer@example.com']
E     
E     At index 0 diff: 'ana@example.com' != 'buyer@example.com'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED practice/m04/monkeypatch/example/test_by_hand.py::test_without_configuration_the_default_buyer_receives_it
1 failed, 1 passed in 0.02s
```

No segundo arquivo, cada teste decide todo o ambiente de que precisa:

```text
$ python -m pytest -q --tb=short practice/m04/monkeypatch/example/test_with_monkeypatch.py
..                                                                       [100%]
2 passed in 0.01s
```

## Erros comuns

Não usar `delenv` porque a variável não existe no seu computador: ela pode existir em outro. "AttributeError: ... has no attribute 'send_mial'": `setattr` recusa um nome que não existe, o que protege você de erros de digitação. Trocar a função que você quer testar: assim o teste só confere a substituta. Usar `monkeypatch` quando a função já tem um parâmetro: passe o argumento.

## Segurança

Troque a função que alcança o lado de fora antes de chamar o código. Se você esquecer isso aqui, `send_mail` para com um erro, porque `STOCKROOM_MAIL_HOST` não está definida. Um projeto real pode não ter essa proteção.

## Atividade guiada

Estes dois testes passam na ordem do arquivo, mas mudam duas coisas e não desfazem nenhuma. Uma `lambda` é uma função pequena escrita em uma linha:

```python
# from practice/m04/monkeypatch/start/test_buyer.py
def test_without_configuration_the_default_buyer_receives_it():
    mails = []
    alerts.send_mail = lambda recipient, subject, text: mails.append(recipient)
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["buyer@example.com"]


def test_the_configured_buyer_receives_the_alert():
    mails = []
    alerts.send_mail = lambda recipient, subject, text: mails.append(recipient)
    os.environ["STOCKROOM_BUYER"] = "ana@example.com"
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]
```

O verificador também executa esta suíte do último teste para o primeiro:

```bash
python practice/check.py m04/monkeypatch
```

Que valor passa de um teste para o outro? Reescreva as duas mudanças com `monkeypatch`. A troca de `send_mail` é igual nos dois testes, então pode virar uma fixture. Termine quando o verificador encontrar os dois defeitos, e compare com a [resposta](../answers/README.pt-BR.md#substituir-valores-com-monkeypatch).

## Resumo

`monkeypatch` troca um atributo ou uma variável só durante o teste. Use-o para código que procura as próprias dependências, e diga em cada teste de que ambiente ele precisa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Fakes escritos à mão](../hand-written-fakes/README.pt-BR.md) · [Próxima: Objetos mock e verificação de chamadas](../mock-objects/README.pt-BR.md)
