# Objetos mock e verificações

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Objetos de `unittest.mock` que ocupam o lugar de uma dependência e lembram as suas chamadas. Verifique só as chamadas com que outros contam.

## `Mock`

**Finalidade:** Cria um objeto que aceita qualquer chamada. Configure cada resposta que o código usa: aqui, a que foi esquecida conta como verdadeira, e nenhum alerta é enviado.

**Assinatura:** `Mock(spec=None, side_effect=None, return_value=DEFAULT, wraps=None, name=None, spec_set=None, unsafe=False, **kwargs)`

**Exemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_an_unconfigured_mock_counts_as_true():
    history = Mock()
    assert bool(history.was_sent("MOU-001", FRIDAY)) is True
    assert notify(make_stock(), Mock(), history, FRIDAY) == []
```

**Aula:** [Objetos mock e verificação de chamadas](../../modules/m04/mock-objects/README.pt-BR.md)

## `return_value`

**Finalidade:** Escolhe o que toda chamada devolve. Para dar respostas diferentes a chamadas diferentes, use `side_effect`.

**Assinatura:** `mock.method.return_value = value`

**Exemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_a_chosen_number():
    rng = Mock()
    rng.randrange.return_value = 427
    assert new_reference(lambda: FRIDAY, rng) == "ORD-20270115-0427"
```

**Aula:** [Objetos mock e verificação de chamadas](../../modules/m04/mock-objects/README.pt-BR.md), [Controlar tempo e aleatoriedade](../../modules/m04/controlling-time/README.pt-BR.md)

## `side_effect`

**Finalidade:** Lança uma exceção, ou usa um item de uma lista em cada chamada. Quando a lista acaba, a chamada seguinte lança `StopIteration`.

**Assinatura:** `Mock(side_effect=effect)`

**Exemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_a_failed_alert_works_the_next_time():
    send = Mock(side_effect=[ConnectionRefusedError("server is down"), None])
    history = make_history()
    assert notify(make_stock(), send, history, FRIDAY) == []
    assert notify(make_stock(), send, history, FRIDAY) == ["MOU-001"]
```

**Aula:** [Objetos mock e verificação de chamadas](../../modules/m04/mock-objects/README.pt-BR.md)

## `assert_called_once_with`

**Finalidade:** Exige exatamente uma chamada, com estes argumentos. Compara todos eles, por isso um detalhe que ninguém prometeu pode quebrar o teste.

**Assinatura:** `mock.assert_called_once_with(*args, **kwargs)`

**Exemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_the_message_lists_the_low_products():
    send = Mock()
    notify(make_stock(), send, make_history(), FRIDAY)
    send.assert_called_once_with("Products to restock: 1", "MOU-001")
```

**Aula:** [Objetos mock e verificação de chamadas](../../modules/m04/mock-objects/README.pt-BR.md)

## `assert_called_once`

**Finalidade:** Exige exatamente uma chamada e ignora os seus argumentos. Não esqueça os parênteses: sem eles, nada é verificado.

**Assinatura:** `mock.assert_called_once()`

**Exemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_two_low_products_need_one_message():
    stock = make_stock()
    stock.add(Product("KEY-001", "Keyboard", quantity=1, reorder_point=2))
    send = Mock()
    notify(stock, send, make_history(), FRIDAY)
    send.assert_called_once()
```

**Aula:** [Onde aplicar o patch e autospec](../../modules/m04/where-to-patch/README.pt-BR.md), [Objetos mock e verificação de chamadas](../../modules/m04/mock-objects/README.pt-BR.md)

## `assert_not_called`

**Finalidade:** Exige que não tenha havido chamada. Também passa quando o código parou antes por outro motivo, por isso mantenha um segundo teste em que a chamada acontece.

**Assinatura:** `mock.assert_not_called()`

**Exemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_nothing_is_sent_twice_on_one_day():
    send = Mock()
    notify(make_stock(), send, make_history(was_sent=True), FRIDAY)
    send.assert_not_called()
```

**Aula:** [Objetos mock e verificação de chamadas](../../modules/m04/mock-objects/README.pt-BR.md)

## `call_args`

**Finalidade:** Dá os argumentos da última chamada, para verificar só a parte que importa. É `None` quando não houve chamada.

**Assinatura:** `mock.call_args`, com `args` e `kwargs`

**Exemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_the_text_has_one_line_for_each_product():
    send = Mock()
    notify(make_stock(), send, make_history(), FRIDAY)
    subject, text = send.call_args.args
    assert text.splitlines() == ["MOU-001"]
```

**Aula:** [Objetos mock e verificação de chamadas](../../modules/m04/mock-objects/README.pt-BR.md), [Quando há mocks demais](../../modules/m04/too-many-mocks/README.pt-BR.md)

## `call_args_list`

**Finalidade:** Dá todas as chamadas em ordem. O mock guarda o próprio argumento e não uma cópia, por isso uma lista que muda depois também muda aqui.

**Assinatura:** `mock.call_args_list`, comparado com uma lista de `call(...)`

**Exemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_each_day_is_recorded():
    history = make_history()
    for day in (FRIDAY, SATURDAY):
        notify(make_stock(), Mock(), history, day)
    assert history.record.call_args_list == [
        call("MOU-001", FRIDAY), call("MOU-001", SATURDAY)]
```

**Aula:** [Objetos mock e verificação de chamadas](../../modules/m04/mock-objects/README.pt-BR.md), [Quando há mocks demais](../../modules/m04/too-many-mocks/README.pt-BR.md)

## `create_autospec`

**Finalidade:** Cria um mock com os métodos e parâmetros do objeto real, que recusa chamadas impossíveis. Com uma classe, `instance=True` imita um objeto dessa classe.

**Assinatura:** `create_autospec(spec, spec_set=False, instance=False, *, unsafe=False, **kwargs)`

**Exemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_the_history_refuses_a_call_without_the_day():
    history = create_autospec(SqliteHistory, instance=True)
    with pytest.raises(TypeError, match="missing a required argument: 'day'"):
        history.was_sent("MOU-001")
```

**Aula:** [Onde aplicar o patch e autospec](../../modules/m04/where-to-patch/README.pt-BR.md)

## `MagicMock`

**Finalidade:** É um `Mock` que também funciona com `with`, `len` e outras operações do Python. É o que `patch` cria por padrão.

**Assinatura:** `MagicMock(...)`, com os argumentos de `Mock`

**Exemplo:**

```python
# from practice/m10/mock-objects-and-checks/test_mocks.py
def test_only_magicmock_works_with_with():
    with MagicMock() as server:
        server.send_message("text")
    with pytest.raises(TypeError):
        with Mock():
            pass
```

**Aula:** [Objetos mock e verificação de chamadas](../../modules/m04/mock-objects/README.pt-BR.md), [Onde aplicar o patch e autospec](../../modules/m04/where-to-patch/README.pt-BR.md)

## Executar os exemplos

Todos os exemplos passam:

```text
$ python -m pytest -q practice/m10/mock-objects-and-checks
..........                                                               [100%]
10 passed in 0.03s
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Fixtures nativas](../built-in-fixtures/README.pt-BR.md) · [Próxima: Ferramentas de patch](../patching-tools/README.pt-BR.md)
