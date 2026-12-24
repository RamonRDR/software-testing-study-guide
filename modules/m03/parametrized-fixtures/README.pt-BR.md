# Fixtures parametrizadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Executar os mesmos testes em mais de um contexto preparado

## Pré-requisitos

[Fábricas de dados](../data-factories/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Parametrizar um teste, como no M02, muda as entradas dele. Às vezes as entradas são as mesmas e o que muda é o ponto de partida: o mesmo estoque pode ter acabado de ser criado ou ter sido lido de um arquivo. As regras precisam valer nos dois contextos.

Uma fixture também pode ter parâmetros. Com `@pytest.fixture(params=[...])`, o pytest a prepara uma vez para cada valor e repete cada teste que a pede. Dentro da fixture, `request.param` é o valor atual. `request` é um parâmetro que o próprio pytest preenche.

Escolha isso quando todos os testes precisam valer em todos os contextos. Se o resultado esperado muda com o caso, parametrize o teste.

## Exemplos

Dois testes, dois contextos, quatro execuções:

```python
# practice/m03/parametrized-fixtures/example/test_contexts.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save


def make_stock():
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.fixture(params=["new", "loaded"])
def stock(request, tmp_path):
    if request.param == "new":
        return make_stock()
    path = tmp_path / "stock.json"
    save(make_stock(), path)
    return load(path)


def test_only_the_mouse_needs_restock(stock):
    assert stock.to_restock() == ["MOU-001"]


def test_all_the_cables_can_leave(stock):
    stock.remove("CAB-001", 10)
    assert stock.get("CAB-001").quantity == 0
```

```bash
python -m pytest --collect-only -q practice/m03/parametrized-fixtures/example
python -m pytest -q practice/m03/parametrized-fixtures/example
```

## Resultados esperados

O contexto aparece entre colchetes no nome de cada teste:

```text
$ python -m pytest --collect-only -q practice/m03/parametrized-fixtures/example
practice/m03/parametrized-fixtures/example/test_contexts.py::test_only_the_mouse_needs_restock[new]
practice/m03/parametrized-fixtures/example/test_contexts.py::test_only_the_mouse_needs_restock[loaded]
practice/m03/parametrized-fixtures/example/test_contexts.py::test_all_the_cables_can_leave[new]
practice/m03/parametrized-fixtures/example/test_contexts.py::test_all_the_cables_can_leave[loaded]

4 tests collected in 0.01s
```

```text
$ python -m pytest -q practice/m03/parametrized-fixtures/example
....                                                                     [100%]
4 passed in 0.02s
```

Suponha que `save` perdesse o ponto de reposição. O mouse voltaria do arquivo com 0, e só `test_only_the_mouse_needs_restock[loaded]` falharia. O nome já diz onde procurar: no arquivo, não na regra.

## Erros comuns

Escrever `if` no teste para saber qual contexto está em execução: aí os testes já não são os mesmos, e é melhor separá-los. Acrescentar contextos que não podem quebrar nada de novo: cada um repete todos os testes, e a execução fica mais lenta. Combinar duas fixtures com parâmetros sem perceber: com dois contextos em uma e três na outra, cada teste que pede as duas é executado seis vezes.

## Segurança

Cada contexto precisa partir dos próprios dados. Aqui `make_stock()` cria um estoque novo a cada vez, e `tmp_path` dá uma pasta nova a cada execução. Não reutilize um objeto entre contextos.

## Atividade guiada

Um estoque precisa funcionar normalmente depois de recusar um pedido. Em `practice/m03/parametrized-fixtures/start`, os testes só usam um estoque novo. Os dados e os dois testes são os mesmos do exemplo, e a fixture é esta:

```python
# from practice/m03/parametrized-fixtures/start/test_refusal.py
@pytest.fixture
def stock():
    return make_stock()
```

Execute o verificador e veja o que passa sem ser encontrado. Depois dê à fixture dois contextos, `new` e `after_refusal`. No segundo, antes de devolver o estoque, chame `remove_all` com 2 cabos e 4 mouses e espere a recusa com `pytest.raises(InsufficientStock)`. Só há 3 mouses, então nada deve sair. Não mude os testes.

```bash
python practice/check.py m03/parametrized-fixtures
```

Qual teste encontra o defeito, e em qual contexto? Compare com a [resposta](../answers/README.pt-BR.md#fixtures-parametrizadas).

## Resumo

Uma fixture com parâmetros repete os mesmos testes a partir de pontos de partida diferentes. Use-a quando o resultado esperado não muda, e dê um nome claro a cada contexto.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Fábricas de dados](../data-factories/README.pt-BR.md) · [Próxima: Isolamento e ordem dos testes](../isolation-and-order/README.pt-BR.md)
