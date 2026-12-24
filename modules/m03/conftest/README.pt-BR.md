# Compartilhar fixtures com conftest.py

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Compartilhar fixtures por pasta e explicar de onde cada uma vem

## Pré-requisitos

[Escopo de fixtures](../fixture-scope/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Uma fixture escrita em um arquivo de teste só está disponível nesse arquivo. Para compartilhá-la, escreva-a em um arquivo chamado `conftest.py`. Os testes da mesma pasta, e das pastas dentro dela, podem então pedi-la pelo nome, sem nenhum import. O pytest encontra o arquivo por causa do nome.

Quando um teste pede uma fixture, o pytest procura o nome no arquivo de teste, depois no `conftest.py` da mesma pasta, depois na pasta acima, e assim por diante. A mais próxima vence. Por isso o mesmo nome pode significar dados diferentes em duas pastas, e quem olha o `conftest.py` errado entende mal o teste.

Deixe a fixture o mais perto possível dos testes que a usam: no arquivo de teste enquanto um só arquivo precisa dela, e no `conftest.py` quando dois precisam.

## Exemplos

Esta pasta tem dois arquivos `conftest.py`, e cada um define `stock`:

```text
example/
  conftest.py
  test_full.py
  low/
    conftest.py
    test_low.py
```

O primeiro está em `example`:

```python
# practice/m03/conftest/example/conftest.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    """Ten cables, above the reorder point."""
    return Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
```

O que está em `low` usa o mesmo nome:

```python
# from practice/m03/conftest/example/low/conftest.py
@pytest.fixture
def stock():
    """Two cables, below the reorder point."""
    return Stock([Product("CAB-001", "USB cable", quantity=2, reorder_point=4)])
```

Dois testes pedem `stock`:

```python
# practice/m03/conftest/example/test_full.py
def test_full_stock_needs_nothing(stock):
    assert stock.to_restock() == []
```

```python
# practice/m03/conftest/example/low/test_low.py
def test_low_stock_needs_cables(stock):
    assert stock.to_restock() == ["CAB-001"]
```

O segundo comando abaixo não executa os testes. Ele mostra quais fixtures cada teste usa e onde cada uma foi escrita:

```bash
python -m pytest -q practice/m03/conftest/example
python -m pytest -q --fixtures-per-test practice/m03/conftest/example
```

## Resultados esperados

Os dois testes passam, embora esperem respostas opostas de uma fixture com o mesmo nome:

```text
$ python -m pytest -q practice/m03/conftest/example
..                                                                       [100%]
2 passed in 0.01s
```

Estas são as linhas do segundo comando que importam: o arquivo, a linha e o texto de cada fixture.

```text
stock -- practice/m03/conftest/example/low/conftest.py:8
    Two cables, below the reorder point.
stock -- practice/m03/conftest/example/conftest.py:8
    Ten cables, above the reorder point.
```

`test_low.py` recebeu a da própria pasta. `test_full.py` recebeu a de `example`, porque o pytest nunca procura nas pastas de baixo.

## Erros comuns

Escrever `from conftest import stock`: peça a fixture com um parâmetro, sem importá-la. Chamar o arquivo de `conftests.py` ou `fixtures.py`: o pytest não procura esses nomes. Colocar todas as fixtures no `conftest.py` de cima: o arquivo cresce, e ninguém sabe quem usa cada uma. Repetir um nome para dados diferentes sem necessidade: dois nomes, como `full_stock` e `low_stock`, são mais claros.

## Segurança

Uma fixture em `conftest.py` pode afetar muitos testes. Antes de mudar os dados dela, execute a suíte inteira, não só o arquivo que está na sua frente.

## Atividade guiada

Em `practice/m03/conftest/start`, a fixture está dentro de `test_add.py`:

```python
# practice/m03/conftest/start/test_add.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


def test_add_rejects_a_repeated_sku(stock):
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(Product("CAB-001", "Another cable", quantity=1, reorder_point=0))
```

Os testes de `test_remove_all.py` precisam dos mesmos dados:

```python
# practice/m03/conftest/start/test_remove_all.py
import pytest

from stockroom.rules import InsufficientStock


def test_refused_remove_all_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10
```

Execute o verificador e leia o erro. Depois compartilhe a fixture sem copiá-la, remova os imports que não são mais usados e execute o verificador de novo:

```bash
python practice/check.py m03/conftest
```

Agora volte ao exemplo. Se você apagasse `low/conftest.py`, qual `stock` o `test_low.py` receberia, e ele passaria? Compare com a [resposta](../answers/README.pt-BR.md#compartilhar-fixtures-com-conftestpy).

## Resumo

O `conftest.py` compartilha fixtures com a pasta dele e com as pastas dentro dela, e a definição mais próxima vence. Na dúvida, `--fixtures-per-test` diz de onde cada uma vem.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Escopo de fixtures](../fixture-scope/README.pt-BR.md) · [Próxima: Arquivos temporários com tmp_path](../tmp-path/README.pt-BR.md)
