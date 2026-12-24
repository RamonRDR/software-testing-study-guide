# Ferramentas de patch

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Formas de substituir um valor só durante um teste, quando o código não o recebe como parâmetro.

## `monkeypatch.setattr`

**Finalidade:** Substitui um atributo de um módulo ou objeto até o teste terminar. Use o módulo que chama o nome. Um nome que não existe causa um erro.

**Assinatura:** `monkeypatch.setattr(target, name, value, raising=True)`

**Exemplo:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_the_text_of_the_mail(monkeypatch):
    texts = []
    monkeypatch.setattr(alerts, "send_mail", lambda to, subject, text: texts.append(text))
    alerts.daily_alert(make_stock(), NothingSent())
    assert texts == ["MOU-001"]
```

**Aula:** [Substituir valores com monkeypatch](../../modules/m04/monkeypatch/README.pt-BR.md)

## `monkeypatch.setenv`

**Finalidade:** Define uma variável de ambiente durante o teste. O valor deve ser texto. O código que leu a variável ao ser importado não vê a mudança.

**Assinatura:** `monkeypatch.setenv(name, value, prepend=None)`

**Exemplo:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_the_configured_buyer(mails, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]
```

**Aula:** [Substituir valores com monkeypatch](../../modules/m04/monkeypatch/README.pt-BR.md)

## `monkeypatch.delenv`

**Finalidade:** Remove uma variável de ambiente durante o teste. Com `raising=False`, também funciona em um computador onde a variável não existe.

**Assinatura:** `monkeypatch.delenv(name, raising=True)`

**Exemplo:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_mail_needs_a_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)
    with pytest.raises(RuntimeError, match="set STOCKROOM_MAIL_HOST"):
        send_mail("ana@example.com", "subject", "text")
```

**Aula:** [Substituir valores com monkeypatch](../../modules/m04/monkeypatch/README.pt-BR.md)

## `patch`

**Finalidade:** Põe um mock no lugar de um nome dentro do bloco `with`. Escreva o módulo que usa o nome, e não o que o define, ou a função real é executada.

**Assinatura:** `patch(target, new=DEFAULT, spec=None, create=False, spec_set=None, autospec=None, new_callable=None, *, unsafe=False, **kwargs)`

**Exemplo:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_one_mail_is_sent():
    with patch("stockroom.alerts.send_mail") as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once()
```

**Aula:** [Onde aplicar o patch e autospec](../../modules/m04/where-to-patch/README.pt-BR.md)

## `autospec`

**Finalidade:** Faz o mock recusar as chamadas que a função real recusaria. Verifica os parâmetros, e não se os valores fazem sentido.

**Assinatura:** `patch(target, autospec=True)`

**Exemplo:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_a_call_without_subject_is_refused():
    with patch("stockroom.alerts.send_mail", autospec=True):
        with pytest.raises(TypeError, match="missing a required argument: 'subject'"):
            alerts.send_mail("ana@example.com")
```

**Aula:** [Onde aplicar o patch e autospec](../../modules/m04/where-to-patch/README.pt-BR.md)

## `patch.object`

**Finalidade:** Faz o mesmo que `patch`, mas recebe o próprio módulo ou objeto e o nome do atributo. A regra sobre o lugar é a mesma.

**Assinatura:** `patch.object(target, attribute, new=DEFAULT, spec=None, create=False, spec_set=None, autospec=None, new_callable=None, *, unsafe=False, **kwargs)`

**Exemplo:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_nothing_low_sends_nothing():
    with patch.object(alerts, "send_mail", autospec=True) as mail:
        alerts.daily_alert(Stock(), NothingSent())
    mail.assert_not_called()
```

**Aula:** [Onde aplicar o patch e autospec](../../modules/m04/where-to-patch/README.pt-BR.md)

## `patch.dict`

**Finalidade:** Muda itens de um dicionário, como `os.environ`, só dentro do bloco. Com `clear=True`, esvazia antes o dicionário, incluindo as variáveis de que o sistema precisa.

**Assinatura:** `patch.dict(in_dict, values=(), clear=False, **kwargs)`

**Exemplo:**

```python
# from practice/m10/patching-tools/test_patches.py
def test_the_buyer_only_inside_the_block(mails):
    with patch.dict(os.environ, {"STOCKROOM_BUYER": "ana@example.com"}):
        alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]
```

**Aula:** [Substituir valores com monkeypatch](../../modules/m04/monkeypatch/README.pt-BR.md)

## Executar os exemplos

Todos os exemplos passam:

```text
$ python -m pytest -q practice/m10/patching-tools
.......                                                                  [100%]
7 passed in 0.02s
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Objetos mock e verificações](../mock-objects-and-checks/README.pt-BR.md) · [Próxima: Padrões de integração](../integration-patterns/README.pt-BR.md)
