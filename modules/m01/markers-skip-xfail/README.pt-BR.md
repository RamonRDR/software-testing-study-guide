# Marcadores, skip e xfail

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Registrar marcadores e usar skip e xfail sem esconder falhas reais

## Pré-requisitos

[Comparar números e coleções](../comparing-values/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um marcador é uma etiqueta em um teste, escrita na linha acima dele como `@pytest.mark.name`.

Um marcador seu agrupa testes. O Stockroom registra um, `slow` ("lento"), na lista `markers` do `pyproject.toml`. Com `-m slow` você executa só esses testes, e com `-m "not slow"` você os deixa de fora. Para criar outro, acrescente uma linha a essa lista. Por causa de `--strict-markers`, um nome que não está na lista interrompe a execução.

Dois marcadores do pytest mudam o que acontece com o teste:

- `skip` não o executa. Use quando o teste não pode ser executado aqui, por exemplo porque a funcionalidade ainda não existe. `skipif` faz o mesmo só quando uma condição é verdadeira, como outro sistema operacional.
- `xfail` o executa e espera que ele falhe. Use para um problema conhecido que ninguém corrigiu ainda. O Stockroom define `xfail_strict = true`: se o teste começa a passar, a execução falha, para que você se lembre de tirar o marcador.

Os dois precisam de um motivo, em `reason`. Nenhum dos dois é um jeito de fazer uma falha sumir: uma falha que você não entendeu é uma informação, e um marcador a esconderia.

## Exemplos

O primeiro arquivo tem um teste com cada marcador. O Stockroom mantém os espaços em volta de um nome, e o último teste registra que isso deveria mudar:

```python
# practice/m01/markers-skip-xfail/example/test_marked.py
import pytest

from stockroom.rules import Product, receive


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


@pytest.mark.slow
def test_many_small_deliveries():
    cable = make_cable()
    for _ in range(10_000):
        cable = receive(cable, 1)
    assert cable.quantity == 10_010


@pytest.mark.skip(reason="the supplier list does not exist yet")
def test_supplier_of_a_product():
    assert make_cable().supplier == "Example Cables"


@pytest.mark.xfail(raises=AssertionError, reason="spaces around a name are not removed yet")
def test_name_loses_the_spaces_around_it():
    cable = Product("CAB-001", " USB cable ", quantity=10, reorder_point=4)
    assert cable.name == "USB cable"
```

Com `raises=AssertionError`, só se espera um `assert` que falha. Qualquer outro erro, como um erro de digitação no teste, continua sendo uma falha.

No segundo arquivo, o marcador foi esquecido depois que o problema foi corrigido:

```python
# practice/m01/markers-skip-xfail/example/test_fixed.py
import pytest

from stockroom.rules import Product, remove


@pytest.mark.xfail(reason="remove refuses to empty the stock")
def test_remove_can_empty_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0
```

Há também o `test_typo.py`, com um teste marcado como `slwo` em vez de `slow`:

```bash
python -m pytest -q practice/m01/markers-skip-xfail/example/test_marked.py
python -m pytest -q -m "not slow" practice/m01/markers-skip-xfail/example/test_marked.py
python -m pytest -q practice/m01/markers-skip-xfail/example/test_fixed.py
python -m pytest -q practice/m01/markers-skip-xfail/example/test_typo.py
```

## Resultados esperados

Um teste passou, um foi pulado (`s`) e um falhou como esperado (`x`). A execução é bem-sucedida:

```text
$ python -m pytest -q practice/m01/markers-skip-xfail/example/test_marked.py
.sx                                                                      [100%]
1 passed, 1 skipped, 1 xfailed in 0.05s
```

Sem os testes lentos, um fica de fora:

```text
$ python -m pytest -q -m "not slow" practice/m01/markers-skip-xfail/example/test_marked.py
sx                                                                       [100%]
1 skipped, 1 deselected, 1 xfailed in 0.03s
```

O `xfail` esquecido agora é uma falha. XPASS significa "passou, mas se esperava que falhasse":

```text
$ python -m pytest -q practice/m01/markers-skip-xfail/example/test_fixed.py
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________ test_remove_can_empty_the_stock ________________________
[XPASS(strict)] remove refuses to empty the stock
=========================== short test summary info ============================
FAILED practice/m01/markers-skip-xfail/example/test_fixed.py::test_remove_can_empty_the_stock
1 failed in 0.01s
```

O erro de digitação é encontrado antes de qualquer teste ser executado. Sem `--strict-markers` haveria só um aviso, e `-m "not slow"` ainda executaria aquele teste:

```text
$ python -m pytest -q practice/m01/markers-skip-xfail/example/test_typo.py
==================================== ERRORS ====================================
____ ERROR collecting practice/m01/markers-skip-xfail/example/test_typo.py _____
'slwo' not found in `markers` configuration option
=========================== short test summary info ============================
ERROR practice/m01/markers-skip-xfail/example/test_typo.py - Failed: 'slwo' n...
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.08s
```

## Erros comuns

Usar `skip` porque um teste falha e hoje não há tempo. Usar `xfail` sem `raises`: qualquer erro conta como a falha esperada. Escrever um motivo como "quebrado", que não diz o que precisa acontecer para o marcador sair. Nunca executar os testes que `-m "not slow"` deixa de fora.

## Segurança

Um teste pulado não protege nada, e a execução continua verde. Procure `skipped` e `xfailed` na última linha e revise esses testes de vez em quando.

## Atividade guiada

Alguém silenciou duas falhas neste arquivo:

```python
# practice/m01/markers-skip-xfail/start/test_hidden.py
import pytest

from stockroom.rules import Product, needs_restock, remove


@pytest.mark.skip(reason="fails, look at it later")
def test_product_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is False


@pytest.mark.xfail(reason="remove refuses to empty the stock")
def test_remove_can_empty_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantty == 0
```

```bash
python -m pytest -q practice/m01/markers-skip-xfail/start
python practice/check.py m01/markers-skip-xfail
```

```text
$ python practice/check.py m01/markers-skip-xfail
Not checked: skipped or expected-to-fail tests are not accepted here
```

O verificador não aceita suítes com testes silenciados. Em `practice/m01/markers-skip-xfail/start`, tire um marcador de cada vez, execute o teste e leia a falha. O problema está no Stockroom ou no teste? O motivo do `xfail` é verdadeiro? Corrija o que está errado até o verificador aceitar a suíte. Compare com a [resposta](../answers/README.pt-BR.md#marcadores-skip-e-xfail).

## Resumo

Registre os seus marcadores e dê um motivo a cada `skip` e `xfail`. Eles descrevem uma situação conhecida. Não são um lugar para guardar falhas que você não leu.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Comparar números e coleções](../comparing-values/README.pt-BR.md) · [Próxima: Ler relatórios e códigos de saída](../reading-reports/README.pt-BR.md)
