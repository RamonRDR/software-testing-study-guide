# Opções de fixtures

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Formas de preparar dados e recursos para os testes, compartilhá-los e limpá-los. Um teste pede uma fixture com um parâmetro de mesmo nome.

## `@pytest.fixture`

**Finalidade:** Marca uma função que prepara um valor para os testes que o pedem. Não a chame você mesmo: o pytest interrompe um teste que chama uma fixture diretamente.

**Assinatura:** `@pytest.fixture(*, scope="function", params=None, autouse=False, ids=None, name=None)`

**Exemplo:**

```python
# from practice/m10/fixture-options/test_fixtures.py
@pytest.fixture
def stock(cable):
    return Stock([cable])


def test_remove_takes_units(stock):
    stock.remove("CAB-001", 3)
    assert stock.get("CAB-001").quantity == 7
```

**Aula:** [Sua primeira fixture](../../modules/m03/first-fixture/README.pt-BR.md)

## `yield`

**Finalidade:** Entrega o valor e depois faz a limpeza. As linhas depois do `yield` são executadas mesmo quando o teste falha, mas não quando a preparação antes dele falha.

**Assinatura:** `yield value`

**Exemplo:**

```python
# from practice/m10/fixture-options/test_fixtures.py
@pytest.fixture
def connection():
    connection = sqlite3.connect(":memory:")
    yield connection
    connection.close()


def test_add_to_the_database(connection, cable):
    stock = SqliteStock(connection)
    stock.add(cable)
    assert stock.products() == [cable]
```

**Aula:** [Preparação e limpeza com yield](../../modules/m03/setup-and-cleanup/README.pt-BR.md)

## `scope`

**Finalidade:** Diz por quanto tempo o valor existe. Amplie só para dados lentos que nenhum teste muda. Uma fixture não pode pedir outra de escopo menor.

**Assinatura:** `@pytest.fixture(scope=scope)`, `scope`: `"function"`, `"class"`, `"module"`, `"package"`, `"session"`

**Exemplo:**

```python
# from practice/m10/fixture-options/test_fixtures.py
@pytest.fixture(scope="module")
def products():
    return tuple(Product(f"CAB-{number:03}", "Cable", 10, 4) for number in range(500))


def test_all_products_are_kept(products):
    assert len(Stock(products).products()) == 500
```

**Aula:** [Escopo de fixtures](../../modules/m03/fixture-scope/README.pt-BR.md)

## `params`

**Finalidade:** Repete cada teste que pede a fixture, uma vez para cada valor. Use quando todos os testes precisam valer em todos os contextos.

**Assinatura:** `@pytest.fixture(params=[...])`

**Exemplo:**

```python
# from practice/m10/fixture-options/test_fixtures.py
@pytest.fixture(params=["memory", "database"])
def any_stock(request, connection):
    if request.param == "memory":
        return Stock()
    return SqliteStock(connection)


def test_a_new_stock_is_empty(any_stock):
    assert any_stock.products() == []
```

**Aula:** [Fixtures parametrizadas](../../modules/m03/parametrized-fixtures/README.pt-BR.md), [Contratos entre camadas](../../modules/m05/contract-between-layers/README.pt-BR.md)

## `request.param`

**Finalidade:** Guarda o valor atual dentro de uma fixture com `params`. Não existe em uma fixture sem parâmetros.

**Assinatura:** `request.param`

**Exemplo:**

```python
# from practice/m03/parametrized-fixtures/example/test_contexts.py
@pytest.fixture(params=["new", "loaded"])
def stock(request, tmp_path):
    if request.param == "new":
        return make_stock()
    path = tmp_path / "stock.json"
    save(make_stock(), path)
    return load(path)
```

**Aula:** [Fixtures parametrizadas](../../modules/m03/parametrized-fixtures/README.pt-BR.md)

## `autouse`

**Finalidade:** Executa a fixture para cada teste que a enxerga, sem que ninguém peça. Reserve para proteções como esta, porque quem lê o teste não a vê.

**Assinatura:** `@pytest.fixture(autouse=True)`

**Exemplo:**

```python
# from practice/m10/fixture-options/test_fixtures.py
@pytest.fixture(autouse=True)
def no_mail_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)


def test_mail_needs_a_server():
    with pytest.raises(RuntimeError, match="set STOCKROOM_MAIL_HOST"):
        send_mail("ana@example.com", "subject", "text")
```

**Aula:** [Onde aplicar o patch e autospec](../../modules/m04/where-to-patch/README.pt-BR.md)

## `conftest.py`

**Finalidade:** Compartilha fixtures com os testes da pasta e das pastas dentro dela, sem import. Quando um nome se repete, vale a definição mais próxima.

**Assinatura:** `conftest.py`, na pasta dos testes ou em uma acima dela

**Exemplo:**

```python
# practice/m10/fixture-options/conftest.py
import pytest

from stockroom.rules import Product


@pytest.fixture
def cable():
    """Any test in this folder can ask for this cable."""
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
```

**Aula:** [Compartilhar fixtures com conftest.py](../../modules/m03/conftest/README.pt-BR.md)

## `--setup-show`

**Finalidade:** Mostra quando cada fixture é preparada e limpa. A letra é o escopo: `M` de módulo e `F` de função. A fixture com `autouse` também aparece.

**Assinatura:** `python -m pytest --setup-show`

**Exemplo:**

```text
$ python -m pytest -q --setup-show practice/m10/fixture-options/test_fixtures.py::test_all_products_are_kept
    SETUP    M products
        SETUP    F monkeypatch
        SETUP    F no_mail_server (fixtures used: monkeypatch)
        practice/m10/fixture-options/test_fixtures.py::test_all_products_are_kept (fixtures used: monkeypatch, no_mail_server, products) .
        TEARDOWN F no_mail_server
        TEARDOWN F monkeypatch
    TEARDOWN M products
1 passed in 0.01s
```

**Aula:** [Escopo de fixtures](../../modules/m03/fixture-scope/README.pt-BR.md)

## Executar os exemplos

Cinco funções de teste dão seis testes, porque `any_stock` tem dois valores:

```text
$ python -m pytest -q practice/m10/fixture-options
......                                                                   [100%]
6 passed in 0.02s
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Opções de parametrização](../parametrization-options/README.pt-BR.md) · [Próxima: Fixtures nativas](../built-in-fixtures/README.pt-BR.md)
