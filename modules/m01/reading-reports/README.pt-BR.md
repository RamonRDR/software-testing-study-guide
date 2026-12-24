# Ler relatórios e códigos de saída

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Interpretar o resumo, as letras de resultado e o código de saída de uma execução

## Pré-requisitos

[Marcadores, skip e xfail](../markers-skip-xfail/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Uma execução dá o resultado em três formas: uma letra para cada teste, um resumo para as pessoas e um número para outros programas.

As letras são:

- `.` passou, e `F` falhou;
- `E` é um erro fora do teste em si, na preparação ou na limpeza dele, assunto do módulo M03;
- `s` foi pulado, e `x` falhou como esperado;
- `X` passou quando se esperava uma falha. No Stockroom isso aparece como `F`, por causa de `xfail_strict`.

A opção `-ra` acrescenta ao resumo uma linha para cada teste que não passou simplesmente, com o motivo.

O número é o código de saída, que todo programa deixa quando termina. Um sistema automático, como o que executa os testes de um projeto depois de cada mudança, não lê o relatório. Ele olha só esse número, em que 0 significa sucesso:

- 0: os testes executados passaram;
- 1: pelo menos um teste falhou ou teve um erro;
- 2: a execução foi interrompida, por exemplo por um arquivo de teste quebrado ou por Ctrl+C;
- 4: o comando estava errado, como uma opção ou um caminho que não existe;
- 5: nenhum teste foi executado, porque nenhum foi encontrado ou escolhido.

Existem outros, mas são raros.

## Exemplos

Este arquivo tem um resultado diferente em quase todos os testes:

```python
# practice/m01/reading-reports/example/test_outcomes.py
import pytest

from stockroom.rules import Product, needs_restock, receive, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def test_remove_takes_units():
    # Wrong on purpose: the lesson uses this failure.
    assert remove(make_cable(), 3).quantity == 8


@pytest.mark.skip(reason="the supplier list does not exist yet")
def test_supplier_of_a_product():
    assert make_cable().supplier == "Example Cables"


@pytest.mark.xfail(raises=AssertionError, reason="spaces around a name are not removed yet")
def test_name_loses_the_spaces_around_it():
    cable = Product("CAB-001", " USB cable ", quantity=10, reorder_point=4)
    assert cable.name == "USB cable"


@pytest.mark.xfail(reason="a full stock asked for restock")
def test_full_stock_does_not_need_restock():
    assert needs_restock(make_cable()) is False
```

O terminal não mostra o código de saída sozinho. Peça-o logo depois do comando. No Bash:

```bash
python -m pytest -q -ra --tb=short practice/m01/reading-reports/example/test_outcomes.py
echo $?
```

No PowerShell:

```powershell
python -m pytest -q -ra --tb=short practice/m01/reading-reports/example/test_outcomes.py
$LASTEXITCODE
```

## Resultados esperados

```text
$ python -m pytest -q -ra --tb=short practice/m01/reading-reports/example/test_outcomes.py
.FsxF                                                                    [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m01/reading-reports/example/test_outcomes.py:17: in test_remove_takes_units
    assert remove(make_cable(), 3).quantity == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)
E    +      where Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4) = make_cable()
____________________ test_full_stock_does_not_need_restock _____________________
[XPASS(strict)] a full stock asked for restock
=========================== short test summary info ============================
SKIPPED [1] practice/m01/reading-reports/example/test_outcomes.py:20: the supplier list does not exist yet
XFAIL practice/m01/reading-reports/example/test_outcomes.py::test_name_loses_the_spaces_around_it - spaces around a name are not removed yet
FAILED practice/m01/reading-reports/example/test_outcomes.py::test_remove_takes_units
FAILED practice/m01/reading-reports/example/test_outcomes.py::test_full_stock_does_not_need_restock
2 failed, 1 passed, 1 skipped, 1 xfailed in 0.03s
```

O código de saída é 1. Leia a partir do fim: a última linha tem as contagens. Depois o resumo diz por que o teste pulado e a falha esperada estão ali, e quais são os dois testes que falharam. O segundo é um XPASS: `reason` descreve um problema que não existe mais.

A mesma pasta tem o `test_broken.py`, que usa `Prodct` em vez de `Product` fora de qualquer função. Se você executa a pasta inteira, o código de saída é 2:

```text
$ python -m pytest -q --tb=short practice/m01/reading-reports/example
==================================== ERRORS ====================================
_____ ERROR collecting practice/m01/reading-reports/example/test_broken.py _____
practice/m01/reading-reports/example/test_broken.py:4: in <module>
    CABLE = Prodct("CAB-001", "USB cable", quantity=10, reorder_point=4)
            ^^^^^^
E   NameError: name 'Prodct' is not defined
=========================== short test summary info ============================
ERROR practice/m01/reading-reports/example/test_broken.py - NameError: name '...
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.07s
```

Um arquivo quebrado parou tudo. Não há letras, porque nenhum dos outros testes foi executado.

## Erros comuns

Executar outro comando antes de pedir o código de saída: você vê o código desse outro comando. Usar `$?` no PowerShell, que só responde `True` ou `False`. Ler um 0 como "tudo foi conferido": testes pulados também dão 0. Tratar o 5 como sucesso: um erro em um nome pode ter deixado todos os testes de fora.

## Segurança

Não mude um script para ignorar um código diferente de 0 só para ele ficar verde. O número é a única coisa que a próxima etapa vê.

## Atividade guiada

Antes de executar cada comando, anote qual código de saída você espera. Depois execute-o e peça o código:

```bash
python -m pytest -q tests/test_rules.py
python -m pytest -q -ra practice/m01/reading-reports/example/test_all_skipped.py
python -m pytest -q -k supplyer practice/m01/reading-reports/example/test_outcomes.py
python -m pytest -q practice/m01/reading-reports/example/test_outcome.py
```

Qual deles dá 0 sem conferir nenhuma regra? O que você olharia no relatório para perceber isso? Compare com a [resposta](../answers/README.pt-BR.md#ler-relatórios-e-códigos-de-saída).

## Resumo

Letras para cada teste, `-ra` para os motivos e um código de saída para os programas. Um 0 diz que nada falhou, então olhe também quantos testes foram executados de verdade.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Marcadores, skip e xfail](../markers-skip-xfail/README.pt-BR.md)
