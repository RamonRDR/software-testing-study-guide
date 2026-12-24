# Marcadores nativos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Etiquetas escritas acima de um teste com `@pytest.mark` que mudam se ou como ele é executado.

## `skip`

**Finalidade:** Não executa o teste, por exemplo porque a funcionalidade ainda não existe. Um teste pulado não protege nada, por isso diga no motivo o que precisa acontecer para ele ser executado.

**Assinatura:** `@pytest.mark.skip(reason=None)`

**Exemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.skip(reason="the supplier list does not exist yet")
def test_supplier_of_a_product():
    assert CABLE.supplier == "Example Cables"
```

**Aula:** [Marcadores, skip e xfail](../../modules/m01/markers-skip-xfail/README.pt-BR.md)

## `skipif`

**Finalidade:** Pula o teste só quando a condição é verdadeira, como outro sistema ou um Python mais antigo. Uma condição que é `True` ou `False` exige um `reason`.

**Assinatura:** `@pytest.mark.skipif(condition, ..., *, reason=...)`

**Exemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.skipif(sys.version_info < (3, 12), reason="needs Python 3.12")
def test_receive_adds_units():
    assert receive(CABLE, 5).quantity == 15
```

**Aula:** [Marcadores, skip e xfail](../../modules/m01/markers-skip-xfail/README.pt-BR.md)

## `xfail`

**Finalidade:** Executa o teste e espera que ele falhe, para registrar um problema conhecido. Sem `raises`, qualquer erro conta como a falha esperada, até um erro de digitação.

**Assinatura:** `@pytest.mark.xfail(condition, ..., *, reason=..., run=True, raises=None, strict=strict_xfail)`

**Exemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.xfail(reason="lower case is not accepted yet")
def test_sku_in_lower_case():
    assert Product("cab-001", "USB cable", 10, 4).sku == "CAB-001"
```

**Aula:** [Marcadores, skip e xfail](../../modules/m01/markers-skip-xfail/README.pt-BR.md)

## `raises`

**Finalidade:** Aceita só este tipo de erro como a falha esperada. Qualquer outro erro é relatado como uma falha normal.

**Assinatura:** `@pytest.mark.xfail(raises=exception, reason=...)`

**Exemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.xfail(raises=AssertionError, reason="spaces are not removed yet")
def test_name_loses_the_spaces_around_it():
    assert Product("CAB-001", " USB cable ", 10, 4).name == "USB cable"
```

**Aula:** [Marcadores, skip e xfail](../../modules/m01/markers-skip-xfail/README.pt-BR.md)

## `strict`

**Finalidade:** Faz a execução falhar se o teste marcado passar. O Stockroom já faz isso para todos os testes com `xfail_strict`, e o argumento decide para um só teste.

**Assinatura:** `@pytest.mark.xfail(strict=True, reason=...)`

**Exemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.xfail(strict=True, reason="labels are not checked yet")
def test_name_has_a_limit():
    with pytest.raises(ValueError):
        Product("CAB-001", "x" * 1_000, 10, 4)
```

**Aula:** [Marcadores, skip e xfail](../../modules/m01/markers-skip-xfail/README.pt-BR.md)

## `parametrize`

**Finalidade:** Executa o teste uma vez para cada caso, e cada caso passa ou falha sozinho. Uma lista de casos vazia pula o teste em vez de falhar.

**Assinatura:** `@pytest.mark.parametrize(argnames, argvalues, *, indirect=False, ids=None, scope=None)`

**Exemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.parametrize("quantity", [0, 3, 4])
def test_low_product_needs_restock(quantity):
    assert needs_restock(Product("CAB-001", "USB cable", quantity, 4)) is True
```

**Aula:** [Testes parametrizados](../../modules/m02/parametrization/README.pt-BR.md)

## `usefixtures`

**Finalidade:** Prepara uma fixture de cujo valor o teste não precisa. Não pode ser usado em outra fixture, que deve pedi-la com um parâmetro.

**Assinatura:** `@pytest.mark.usefixtures(fixturename1, fixturename2, ...)`

**Exemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.fixture
def no_mail_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)


@pytest.mark.usefixtures("no_mail_server")
def test_mail_needs_a_server():
    with pytest.raises(RuntimeError, match="set STOCKROOM_MAIL_HOST"):
        send_mail("ana@example.com", "subject", "text")
```

**Aula:** [Sua primeira fixture](../../modules/m03/first-fixture/README.pt-BR.md)

## `slow`

**Finalidade:** Agrupa testes com um nome seu, para selecioná-los com `-m`. O marcador sozinho não muda nada no teste.

**Assinatura:** `@pytest.mark.slow`, um marcador do projeto, registrado em `markers`

**Exemplo:**

```python
# from practice/m10/built-in-markers/test_markers.py
@pytest.mark.slow
def test_many_small_removals():
    cable = receive(CABLE, 10_000)
    for _ in range(10_000):
        cable = remove(cable, 1)
    assert cable == CABLE
```

**Aula:** [Marcadores, skip e xfail](../../modules/m01/markers-skip-xfail/README.pt-BR.md), [Testes de integração rápidos e confiáveis](../../modules/m05/reliable-integration/README.pt-BR.md)

## Executar os exemplos

Um teste é pulado, e três falham como esperado. Mesmo assim, a execução é bem-sucedida:

```text
$ python -m pytest -q practice/m10/built-in-markers
s.xxx.....                                                               [100%]
6 passed, 1 skipped, 3 xfailed in 0.05s
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Asserções e exceções](../assertions-and-exceptions/README.pt-BR.md) · [Próxima: Opções de parametrização](../parametrization-options/README.pt-BR.md)
