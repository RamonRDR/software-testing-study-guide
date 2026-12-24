# Opções de parametrização

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Formas de executar um teste com vários casos usando `@pytest.mark.parametrize` e de dar a cada caso um nome legível.

## `argnames`

**Finalidade:** Dá nome aos valores de cada caso, como um texto ou uma tupla de textos. A função precisa ter parâmetros com os mesmos nomes.

**Assinatura:** `@pytest.mark.parametrize(argnames, argvalues)`

**Exemplo:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize(("amount", "left"), [(1, 9), (10, 0)])
def test_remove_leaves_the_rest(amount, left):
    assert remove(CABLE, amount).quantity == left
```

**Aula:** [Testes parametrizados](../../modules/m02/parametrization/README.pt-BR.md)

## `argvalues`

**Finalidade:** Dá os casos, um para cada execução do teste. Qualquer lista ou intervalo serve, e com vários nomes cada caso é uma tupla.

**Assinatura:** `@pytest.mark.parametrize("name", argvalues)`

**Exemplo:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize("amount", range(1, 4))
def test_receive_then_remove_changes_nothing(amount):
    assert remove(receive(CABLE, amount), amount) == CABLE
```

**Aula:** [Testes parametrizados](../../modules/m02/parametrization/README.pt-BR.md), [Invariantes e raciocínio por propriedades](../../modules/m02/invariants-and-properties/README.pt-BR.md)

## `pytest.param`

**Finalidade:** Reúne os valores de um caso com o seu nome ou os seus marcadores. Use quando os valores sozinhos não dizem por que o caso existe.

**Assinatura:** `pytest.param(*values, marks=(), id=None)`

**Exemplo:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize(("quantity", "expected"), [
    pytest.param(4, True, id="at the point"),
    pytest.param(5, False, id="one above"),
])
def test_needs_restock(quantity, expected):
    assert needs_restock(Product("CAB-001", "USB cable", quantity, 4)) is expected
```

**Aula:** [Testes parametrizados](../../modules/m02/parametrization/README.pt-BR.md), [Valores-limite](../../modules/m02/boundary-values/README.pt-BR.md)

## `id`

**Finalidade:** Dá nome a um caso. O nome aparece entre colchetes no relatório e faz parte do ID do teste, por isso diga o que o caso tem de especial.

**Assinatura:** `pytest.param(*values, id="name of the case")`

**Exemplo:**

```text
$ python -m pytest -q --collect-only practice/m10/parametrization-options/test_cases.py::test_needs_restock
practice/m10/parametrization-options/test_cases.py::test_needs_restock[at the point]
practice/m10/parametrization-options/test_cases.py::test_needs_restock[one above]

2 tests collected in 0.01s
```

**Aula:** [Testes parametrizados](../../modules/m02/parametrization/README.pt-BR.md)

## `ids`

**Finalidade:** Dá nome a todos os casos em uma lista, na mesma ordem e com o mesmo tamanho. Quando um caso entra no meio, as duas listas precisam mudar, por isso prefira `id` em tabelas longas.

**Assinatura:** `@pytest.mark.parametrize(argnames, argvalues, ids=[...])`

**Exemplo:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize("amount", [0, -1], ids=["zero", "negative"])
def test_receive_refuses(amount):
    with pytest.raises(ValueError):
        receive(CABLE, amount)
```

**Aula:** [Testes parametrizados](../../modules/m02/parametrization/README.pt-BR.md)

## `marks`

**Finalidade:** Põe um marcador em um só caso. Aqui, `-m "not slow"` deixa de fora o caso com 10.000 entregas e mantém o outro.

**Assinatura:** `pytest.param(*values, marks=marker)`

**Exemplo:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize("times", [
    10,
    pytest.param(10_000, marks=pytest.mark.slow),
])
def test_many_deliveries(times):
    cable = CABLE
    for _ in range(times):
        cable = receive(cable, 1)
    assert cable.quantity == 10 + times
```

**Aula:** [Testes parametrizados](../../modules/m02/parametrization/README.pt-BR.md), [Marcadores, skip e xfail](../../modules/m01/markers-skip-xfail/README.pt-BR.md)

## Dois marcadores `parametrize`

**Finalidade:** Executa todas as combinações das duas listas, aqui 2 × 2 = 4 casos. O número cresce depressa, por isso use só quando uma mesma verificação vale para todas as combinações.

**Assinatura:** `@pytest.mark.parametrize(...)` `@pytest.mark.parametrize(...)`

**Exemplo:**

```python
# from practice/m10/parametrization-options/test_cases.py
@pytest.mark.parametrize("amount", [11, 12])
@pytest.mark.parametrize("paid", [True, False])
def test_payment_does_not_matter_without_stock(amount, paid):
    assert decide_order(CABLE, amount, paid=paid, backorder_allowed=False) == "reject"
```

**Aula:** [Tabelas de decisão](../../modules/m02/decision-tables/README.pt-BR.md), [Invariantes e raciocínio por propriedades](../../modules/m02/invariants-and-properties/README.pt-BR.md)

## Executar os exemplos

Seis funções de teste viram 15 testes:

```text
$ python -m pytest -q practice/m10/parametrization-options
...............                                                          [100%]
15 passed in 0.04s
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Marcadores nativos](../built-in-markers/README.pt-BR.md) · [Próxima: Opções de fixtures](../fixture-options/README.pt-BR.md)
