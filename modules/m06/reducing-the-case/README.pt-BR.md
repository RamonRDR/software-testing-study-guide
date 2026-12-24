# Reduzir o caso que falha

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Remover o que é irrelevante até sobrar só a causa da falha

## Pré-requisitos

[Reproduzir um defeito](../reproducing-a-defect/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um caso real traz muitas coisas que não têm nada a ver com o defeito. Reduzi-lo é retirar essas coisas até que tudo o que sobra seja necessário para a falha. O que sobra aponta para a causa.

Trabalhe em passos pequenos e execute o teste depois de cada um:

1. Retire uma parte. Comece com metade dos dados, porque assim é rápido.
2. Se o teste ainda falha do mesmo jeito, a parte era irrelevante. Deixe-a de fora.
3. Se o teste passa, a parte era necessária, sozinha ou junto com outra. Coloque-a de volta e retire outra coisa.
4. Pare quando retirar qualquer parte faz o teste passar.

No fim, simplifique do mesmo jeito os valores que sobraram, como números grandes.

## Exemplos

Esta função soma as unidades de cada família de produtos. Uma família é formada pelos produtos cujo SKU começa com as mesmas letras. Com seis produtos, somem unidades. A lista do teste mostra cada passo da redução:

```python
# from practice/m06/reducing-the-case/example/test_steps.py
def units_by_family(products):
    """Add the units of the products whose SKU starts with the same letters."""
    families = groupby(products, key=lambda product: product.sku[:3])
    return {family: sum(p.quantity for p in group) for family, group in families}


A = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
B = Product("HUB-001", "USB hub", quantity=9, reorder_point=3)
C = Product("KEY-001", "Keyboard", quantity=1, reorder_point=2)
D = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
E = Product("CAB-002", "Network cable", quantity=25, reorder_point=10)
F = Product("CAM-001", "Camera", quantity=4, reorder_point=2)


@pytest.mark.parametrize("products", [
    pytest.param([A, B, C, D, E, F], id="all six"),
    pytest.param([A, B, C], id="first half"),
    pytest.param([D, E, F], id="second half"),
    pytest.param([A, C, D, E, F], id="without B"),
    pytest.param([A, D, E, F], id="without B, C"),
    pytest.param([A, E, F], id="without B, C, D"),
    pytest.param([A, D, E], id="without B, C, F"),
])
def test_no_unit_is_lost(products):
    totals = units_by_family(products)
    assert sum(totals.values()) == sum(p.quantity for p in products)
```

No fim dos passos, o caso ganha um teste pequeno só para ele:

```python
# from practice/m06/reducing-the-case/example/test_reduced.py
def test_a_family_split_by_another_keeps_all_its_units():
    products = [
        Product("CAB-001", "USB cable", quantity=1, reorder_point=0),
        Product("MOU-001", "Mouse", quantity=1, reorder_point=0),
        Product("CAB-002", "Network cable", quantity=1, reorder_point=0),
    ]
    assert units_by_family(products) == {"CAB": 2, "MOU": 1}
```

No primeiro comando, `--tb=no` esconde os tracebacks e `-rpf` lista os testes que passaram e os que falharam. Aqui só importa o resultado de cada passo:

```bash
python -m pytest -q --tb=no -rpf practice/m06/reducing-the-case/example/test_steps.py
python -m pytest -q --tb=short practice/m06/reducing-the-case/example/test_reduced.py
```

## Resultados esperados

```text
$ python -m pytest -q --tb=no -rpf practice/m06/reducing-the-case/example/test_steps.py
F..FF.F                                                                  [100%]
=========================== short test summary info ============================
PASSED practice/m06/reducing-the-case/example/test_steps.py::test_no_unit_is_lost[first half]
PASSED practice/m06/reducing-the-case/example/test_steps.py::test_no_unit_is_lost[second half]
PASSED practice/m06/reducing-the-case/example/test_steps.py::test_no_unit_is_lost[without B, C, D]
FAILED practice/m06/reducing-the-case/example/test_steps.py::test_no_unit_is_lost[all six]
FAILED practice/m06/reducing-the-case/example/test_steps.py::test_no_unit_is_lost[without B]
FAILED practice/m06/reducing-the-case/example/test_steps.py::test_no_unit_is_lost[without B, C]
FAILED practice/m06/reducing-the-case/example/test_steps.py::test_no_unit_is_lost[without B, C, F]
4 failed, 3 passed in 0.02s
```

Cada metade passa sozinha, então a falha precisa de algo das duas. As duas metades ficam, e os produtos saem um de cada vez. B e C são irrelevantes. Sem D o teste passa, então D volta. F é irrelevante.

Sobram A, D e E, e retirar qualquer um deles faz o teste passar. Leia o que eles são: dois produtos da família `CAB` com outra família entre eles. Isso aponta para a causa: `groupby` junta só os elementos que estão lado a lado, e o segundo grupo de `CAB` substitui o primeiro. Uma correção é ordenar os produtos pelo SKU antes de agrupá-los.

Com uma unidade em cada produto, a falha fica ainda mais fácil de ler:

```text
$ python -m pytest -q --tb=short practice/m06/reducing-the-case/example/test_reduced.py
F                                                                        [100%]
=================================== FAILURES ===================================
______________ test_a_family_split_by_another_keeps_all_its_units ______________
practice/m06/reducing-the-case/example/test_reduced.py:19: in test_a_family_split_by_another_keeps_all_its_units
    assert units_by_family(products) == {"CAB": 2, "MOU": 1}
E   AssertionError: assert {'CAB': 1, 'MOU': 1} == {'CAB': 2, 'MOU': 1}
E     
E     Omitting 1 identical items, use -vv to show
E     Differing items:
E     {'CAB': 1} != {'CAB': 2}
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED practice/m06/reducing-the-case/example/test_reduced.py::test_a_family_split_by_another_keeps_all_its_units
1 failed in 0.02s
```

## Erros comuns

Retirar várias coisas de uma vez e não saber qual delas importava. Aceitar qualquer falha: se a mensagem muda, você pode estar olhando para outro defeito. Concluir que uma parte é inocente porque o teste passa só com ela: aqui as duas metades passaram. Corrigir o código no meio da redução.

## Segurança

Reduza uma cópia e guarde o caso original até terminar. A redução também ajuda na privacidade: no fim, não deve sobrar nenhum dado real.

## Atividade guiada

`busiest` deveria devolver o SKU com mais unidades retiradas. Com estas oito linhas, ela devolve o produto errado:

```python
# practice/m06/reducing-the-case/start/test_busiest.py
def busiest(lines):
    """Return the SKU with the most units removed."""
    return max(lines, key=lambda line: line.split()[1]).split()[0]


LINES = [
    "CAB-001 120",
    "CAB-002 35",
    "CAM-001 4",
    "HUB-001 18",
    "KEY-001 27",
    "KEY-002 40",
    "MOU-001 6",
    "MOU-002 95",
]


def test_the_busiest_product_has_the_most_units():
    units = {sku: int(number) for sku, number in map(str.split, LINES)}
    most = max(units.values())
    assert units[busiest(LINES)] == most
```

```bash
python -m pytest -q --tb=short practice/m06/reducing-the-case/start
```

Ainda não corrija nada. Retire linhas de `LINES`, executando o teste depois de cada passo, até sobrarem só duas e o teste ainda falhar. Depois deixe os números tão pequenos quanto puder. O que dois números precisam ter para a falha aparecer, e o que isso diz sobre a causa? Compare com a [resposta](../answers/README.pt-BR.md#reduzir-o-caso-que-falha).

## Resumo

Retire uma parte, execute e só mantenha a retirada se a mesma falha continuar. Quando nada mais pode sair, o que sobra descreve a causa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Reproduzir um defeito](../reproducing-a-defect/README.pt-BR.md) · [Próxima: Testes de regressão](../regression-tests/README.pt-BR.md)
