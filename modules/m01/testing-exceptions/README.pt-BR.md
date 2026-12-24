# Testar exceções

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Verificar o tipo e a mensagem relevante de uma exceção esperada

## Pré-requisitos

[Escolher quais testes executar](../selecting-tests/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Algumas regras dizem que uma operação precisa ser recusada. No Stockroom, a recusa é uma exceção: retirar 11 unidades de 10 gera `InsufficientStock`. Para testar isso, coloque a chamada dentro de `with pytest.raises(InsufficientStock):`. O teste passa se a chamada gera essa exceção e falha se ela não gera nada ou gera outra.

Duas escolhas decidem quanto o teste confere:

- **O tipo.** Use o tipo exato da regra. `pytest.raises` também aceita os tipos derivados dele, então `Exception` aceita quase qualquer erro no código.
- **A mensagem.** Com `match`, a mensagem também precisa combinar. Isso importa quando o tipo é comum: no Stockroom, `ValueError` pode vir da quantidade, do SKU ou do nome.

Deixe dentro do bloco `with` só a chamada que precisa falhar. Se outra linha gera o mesmo tipo antes, o teste passa e a chamada nunca é executada.

## Exemplos

O primeiro teste é bom. O segundo espera uma recusa que a regra não pede:

```python
# practice/m01/testing-exceptions/example/test_remove_errors.py
import pytest

from stockroom.rules import InsufficientStock, Product, remove


def test_remove_refuses_more_than_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(InsufficientStock, match="has 10 units, cannot remove 11"):
        remove(cable, 11)


def test_remove_refuses_the_last_unit():
    # Wrong on purpose: the rule allows taking all 10 units.
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(InsufficientStock):
        remove(cable, 10)
```

Este outro teste passa, mas pelo motivo errado:

```python
# practice/m01/testing-exceptions/example/test_wrong_reason.py
import pytest

from stockroom.rules import Product, remove


def test_remove_refuses_zero_units():
    with pytest.raises(ValueError):
        cable = Product("CAB-1", "USB cable", quantity=10, reorder_point=4)
        remove(cable, 0)
        assert cable.quantity == 999
```

```bash
python -m pytest -q practice/m01/testing-exceptions/example/test_remove_errors.py
python -m pytest -q practice/m01/testing-exceptions/example/test_wrong_reason.py
```

O texto em `match` é uma expressão regular, um padrão para textos, e o pytest o procura em qualquer parte da mensagem. Não é uma comparação com a mensagem inteira, como mostra esta sessão:

```pycon
>>> import re
>>> message = "CAB-001 has 10 units, cannot remove 11"
>>> re.search("cannot remove 1", message) is not None
True
>>> re.search("cannot remove 1$", message) is not None
False
```

O padrão que termina em 1 também aceita 11. O sinal `$` significa "o fim do texto".

## Resultados esperados

```text
$ python -m pytest -q practice/m01/testing-exceptions/example/test_remove_errors.py
.F                                                                       [100%]
=================================== FAILURES ===================================
______________________ test_remove_refuses_the_last_unit _______________________

    def test_remove_refuses_the_last_unit():
        # Wrong on purpose: the rule allows taking all 10 units.
        cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
>       with pytest.raises(InsufficientStock):
E       Failed: DID NOT RAISE InsufficientStock

practice/m01/testing-exceptions/example/test_remove_errors.py:16: Failed
=========================== short test summary info ============================
FAILED practice/m01/testing-exceptions/example/test_remove_errors.py::test_remove_refuses_the_last_unit
1 failed, 1 passed in 0.02s
```

"DID NOT RAISE" ("não gerou") é a falha de uma exceção que não veio. O outro arquivo passa:

```text
$ python -m pytest -q practice/m01/testing-exceptions/example/test_wrong_reason.py
.                                                                        [100%]
1 passed in 0.01s
```

Mas `CAB-1` não é um SKU válido, então `Product` gerou o seu próprio `ValueError`. O bloco terminou ali. `remove` nunca foi chamado, e o `assert` que espera 999 também não foi executado. Com `match="amount must be at least 1"`, este teste teria falhado e mostrado a mensagem real.

## Erros comuns

Preparar dados dentro do bloco `with`. Escrever um `assert` dentro do bloco, depois da chamada que falha: ele nunca é executado. Usar `pytest.raises(Exception)`. Copiar a mensagem inteira para o `match`: o teste quebra a cada mudança de redação, então confira só a parte que importa para a regra. Esquecer que sinais como `.`, `(` e `+` têm um significado especial em uma expressão regular: `re.escape` transforma um texto em um padrão que significa exatamente aquele texto.

## Segurança

Uma mensagem costuma mostrar dados para ajudar quem lê. Confira se ela ajuda, e nunca coloque senhas nem dados privados em uma exceção, porque ela vai parar em logs e relatórios de teste.

## Atividade guiada

Estes dois testes passam, e o verificador mostra o que eles não encontram:

```python
# practice/m01/testing-exceptions/start/test_errors.py
import pytest

from stockroom.rules import Product, receive, remove


def test_receive_refuses_zero_units():
    with pytest.raises(ValueError):
        cable = Product("CAB-1", "USB cable", quantity=10, reorder_point=4)
        receive(cable, 0)


def test_remove_refuses_more_than_the_stock():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    with pytest.raises(Exception):
        remove(cable, 11)
```

```bash
python practice/check.py m01/testing-exceptions
```

```text
$ python practice/check.py m01/testing-exceptions
Tests that pass on the correct code: 2
MISSED  m01-receive-accepts-zero: receive accepts zero units
MISSED  m01-remove-loses-its-error: remove no longer raises InsufficientStock
MISSED  m01-error-shows-wrong-stock: the InsufficientStock message shows the wrong stock
Planted defects caught: 0 of 3
```

Para cada teste, diga o que o faz passar quando a regra está quebrada. Depois corrija o arquivo em `practice/m01/testing-exceptions/start`: o tipo certo, a parte relevante da mensagem e uma única chamada dentro de cada bloco. Compare com a [resposta](../answers/README.pt-BR.md#testar-exceções).

## Resumo

Espere o tipo exato, confira a parte da mensagem que importa e deixe dentro do bloco só a chamada que precisa falhar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Escolher quais testes executar](../selecting-tests/README.pt-BR.md) · [Próxima: Comparar números e coleções](../comparing-values/README.pt-BR.md)
