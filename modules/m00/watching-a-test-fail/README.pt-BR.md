# Ver um teste falhar

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Fazer um teste falhar de propósito para confirmar que ele detecta um defeito

## Pré-requisitos

[Seu primeiro teste](../first-test/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um teste que nunca falhou não mostrou que consegue falhar. Talvez ele não confira nada: falta um `assert`, o pytest nunca executou a função, ou a entrada esconde o defeito. Antes de confiar em um teste novo, veja-o falhar uma vez.

Há dois jeitos:

- **Mudar a expectativa.** É rápido, e mostra que o `assert` é executado e que você consegue ler a mensagem.
- **Quebrar o código.** É mais forte, porque mostra que o teste encontra um defeito real na regra.

Depois de qualquer um deles, desfaça a mudança e veja o teste passar de novo.

## Exemplos

Este arquivo tem uma expectativa errada de propósito. Retirar 3 de 10 deixa 7, não 8:

```python
# practice/m00/watching-a-test-fail/example/test_wrong_expectation.py
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 8
```

O segundo comando quebra o código. Ele planta um defeito em uma cópia, em que `remove` sempre tira uma unidade, e executa contra ela os testes das regras do próprio projeto:

```bash
python -m pytest -q practice/m00/watching-a-test-fail/example
python practice/check.py tests/test_rules.py --show remove-ignores-amount
```

## Resultados esperados

```text
$ python -m pytest -q practice/m00/watching-a-test-fail/example
F                                                                        [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________

    def test_remove_takes_units():
        cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
>       assert remove(cable, 3).quantity == 8
E       AssertionError: assert 7 == 8
E        +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
E        +    where Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)

practice/m00/watching-a-test-fail/example/test_wrong_expectation.py:7: AssertionError
=========================== short test summary info ============================
FAILED practice/m00/watching-a-test-fail/example/test_wrong_expectation.py::test_remove_takes_units
1 failed in 0.02s
```

Leia a falha nesta ordem: a última linha diz quantos falharam; a linha com `>` é o `assert` que parou o teste; as linhas com `E` mostram os valores, 7 obtido e 8 esperado. Aqui quem está errado é o teste, não o código.

```text
$ python practice/check.py tests/test_rules.py --show remove-ignores-amount
.FF.........................                                             [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
suite/test_rules.py:18: in test_remove_takes_units
    assert remove(make_product(quantity=10), 3).quantity == 7
E   AssertionError: assert 9 == 7
E    +  where 9 = Product(sku='CAB-001', name='USB cable', quantity=9, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=9, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)
E    +      where Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4) = make_product(quantity=10)
_______________________ test_remove_can_empty_the_stock ________________________
suite/test_rules.py:22: in test_remove_can_empty_the_stock
    assert remove(make_product(quantity=10), 10).quantity == 0
E   AssertionError: assert 9 == 0
E    +  where 9 = Product(sku='CAB-001', name='USB cable', quantity=9, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=9, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 10)
E    +      where Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4) = make_product(quantity=10)
=========================== short test summary info ============================
FAILED suite/test_rules.py::test_remove_takes_units - AssertionError: assert ...
FAILED suite/test_rules.py::test_remove_can_empty_the_stock - AssertionError:...
2 failed, 26 passed in 0.04s
```

Dois testes perceberam o defeito. No primeiro, o valor esperado, 7, está certo, e o código devolveu 9. A mensagem é parecida nos dois casos. O pytest mostra que os dois lados são diferentes; decidir qual está errado é trabalho seu, e quem decide é a regra.

## Erros comuns

Mudar o valor esperado até o teste passar, sem perguntar qual lado está errado. Quebrar o código e esquecer de desfazer. Ver um erro de import e achar que o teste falhou pelo motivo certo: a falha precisa vir do `assert` que confere a regra.

## Segurança

Ao quebrar o código à mão, confira que `stockroom/rules.py` não tem outras mudanças e desfaça com `git restore stockroom/rules.py`. Esse comando descarta todas as mudanças daquele arquivo. O verificador evita o risco, porque só quebra uma cópia.

## Atividade guiada

Este teste passa, mas não encontra nenhum dos defeitos plantados:

```python
# practice/m00/watching-a-test-fail/start/test_restock.py
from stockroom.rules import Product, needs_restock


def test_low_stock_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=1, reorder_point=4)
    assert needs_restock(cable) is True
```

Execute o verificador e veja o resultado:

```bash
python practice/check.py m00/watching-a-test-fail
```

```text
$ python practice/check.py m00/watching-a-test-fail
Tests that pass on the correct code: 1
MISSED  restock-ignores-reorder-point: a product at its reorder point does not need restock
MISSED  restock-always: every product needs restock
Planted defects caught: 0 of 2
```

Mude o arquivo em `practice/m00/watching-a-test-fail/start` até os dois defeitos serem encontrados. Você pode escrever mais de um teste. Compare com a [resposta](../answers/README.pt-BR.md#ver-um-teste-falhar).

## Resumo

Veja cada teste novo falhar pelo menos uma vez, pelo motivo certo. Um teste que continua verde quando a regra quebra não está conferindo essa regra.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Seu primeiro teste](../first-test/README.pt-BR.md) · [Próxima: Arquivos de teste e estrutura do projeto](../test-layout/README.pt-BR.md)
