# Opções de linha de comando

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Opções que você escreve depois de `python -m pytest` para escolher testes e controlar o relatório. Execute os comandos na pasta `stockroom`.

## ID do teste `::`

**Finalidade:** Executa exatamente um teste. Copie o endereço de uma linha `FAILED`. Sem os colchetes de um caso, são executados todos os casos de um teste parametrizado.

**Assinatura:** `python -m pytest path/file.py::test_name`

**Exemplo:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q practice/m10/command-line-options/test_moves.py::test_receive_adds_units
def test_receive_adds_units():
    assert receive(CABLE, 5).quantity == 15
```

**Aula:** [Escolher quais testes executar](../../modules/m01/selecting-tests/README.pt-BR.md)

## `-k`

**Finalidade:** Seleciona testes por pedaços dos nomes, unidos com `and`, `or` e `not`. Também procura nos nomes de arquivos, pastas e marcadores, por isso pode selecionar mais do que você espera.

**Assinatura:** `-k EXPRESSION`

**Exemplo:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q -k "restock and not low" practice/m10/command-line-options
def test_full_product_needs_no_restock():
    assert needs_restock(CABLE) is False
```

**Aula:** [Escolher quais testes executar](../../modules/m01/selecting-tests/README.pt-BR.md)

## `-m`

**Finalidade:** Seleciona testes por marcador, por exemplo para deixar de fora os lentos enquanto você programa. Os testes que ficam de fora não protegem nada até que outra execução os inclua.

**Assinatura:** `-m MARKEXPR`

**Exemplo:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q -m "not slow" practice/m10/command-line-options
@pytest.mark.slow
def test_many_small_deliveries():
    cable = CABLE
    for _ in range(10_000):
        cable = receive(cable, 1)
    assert cable.quantity == 10_010
```

**Aula:** [Marcadores, skip e xfail](../../modules/m01/markers-skip-xfail/README.pt-BR.md), [Testes de integração rápidos e confiáveis](../../modules/m05/reliable-integration/README.pt-BR.md)

## `--collect-only`

**Finalidade:** Lista os testes selecionados sem executá-los. Use para conferir uma expressão antes de confiar nela.

**Assinatura:** `--collect-only`, `--co`

**Exemplo:**

```text
$ python -m pytest -q --collect-only -k restock practice/m10/command-line-options
practice/m10/command-line-options/test_moves.py::test_full_product_needs_no_restock
practice/m10/command-line-options/test_moves.py::test_low_product_needs_restock

2/6 tests collected (4 deselected) in 0.01s
```

**Aula:** [Escolher quais testes executar](../../modules/m01/selecting-tests/README.pt-BR.md)

## `-x`

**Finalidade:** Interrompe a execução na primeira falha, para que você trabalhe em um problema por vez. O número de falhas no resumo, nesse caso, não é o total.

**Assinatura:** `-x`, `--exitfirst`

**Exemplo:**

```text
$ python -m pytest -q -x --tb=short practice/m10/command-line-options
.F
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m10/command-line-options/test_moves.py:17: in test_remove_takes_units
    assert remove(CABLE, 3).quantity == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)
=========================== short test summary info ============================
FAILED practice/m10/command-line-options/test_moves.py::test_remove_takes_units
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
1 failed, 1 passed in 0.02s
```

**Aula:** [O ciclo diário de testes](../../modules/m00/daily-test-loop/README.pt-BR.md)

## `--lf`

**Finalidade:** Executa só os testes que falharam da última vez, enquanto você os corrige. Se nenhum falhou, executa todos. Termine com uma execução sem esta opção.

**Assinatura:** `--lf`, `--last-failed`

**Exemplo:**

```text
$ python -m pytest -q --tb=no --lf practice/m10/command-line-options
F                                                                        [100%]
=========================== short test summary info ============================
FAILED practice/m10/command-line-options/test_moves.py::test_remove_takes_units
1 failed in 0.01s
```

**Aula:** [O ciclo diário de testes](../../modules/m00/daily-test-loop/README.pt-BR.md), [Escolher quais testes executar](../../modules/m01/selecting-tests/README.pt-BR.md)

## `--tb`

**Finalidade:** Escolhe quanto de cada falha é mostrado. Use `short` para muitas falhas e `no` para ver só o resumo, mas leia uma falha por inteiro antes de corrigi-la.

**Assinatura:** `--tb=style`, `style`: `auto`, `long`, `short`, `line`, `native`, `no`

**Exemplo:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q --tb=line practice/m10/command-line-options
def test_remove_takes_units():
    # Wrong on purpose: 3 units leave 7, and this page uses the failure.
    assert remove(CABLE, 3).quantity == 8
```

**Aula:** [assert e o relatório de falha](../../modules/m01/assert-and-introspection/README.pt-BR.md), [Ler um traceback](../../modules/m06/reading-tracebacks/README.pt-BR.md)

## `-r`

**Finalidade:** Acrescenta linhas ao resumo final. Com `-ra`, cada teste pulado ou com falha esperada aparece com o seu motivo, e só ficam de fora os que passaram.

**Assinatura:** `-r chars`, `chars`: `f`, `E`, `s`, `x`, `X`, `p`, `P`, `a`, `A`, `w`, `N`

**Exemplo:**

```text
$ python -m pytest -q -ra --tb=no practice/m10/command-line-options
.Fs...                                                                   [100%]
=========================== short test summary info ============================
SKIPPED [1] practice/m10/command-line-options/test_moves.py:20: no supplier list yet
FAILED practice/m10/command-line-options/test_moves.py::test_remove_takes_units
1 failed, 4 passed, 1 skipped in 0.03s
```

**Aula:** [Ler relatórios e códigos de saída](../../modules/m01/reading-reports/README.pt-BR.md)

## `-q`

**Finalidade:** Encurta a saída: o cabeçalho desaparece e ficam só as letras, as falhas e o resumo. Muda só o relatório, nunca o resultado.

**Assinatura:** `-q`, `--quiet`

**Exemplo:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q --tb=no practice/m10/command-line-options
```

**Aula:** [Seu primeiro teste](../../modules/m00/first-test/README.pt-BR.md)

## `--durations`

**Finalidade:** Mostra as N etapas mais lentas, ou todas com 0. As que ficam abaixo do mínimo são ocultadas. A preparação, o teste e a limpeza são medidos separadamente, por isso uma fixture lenta aparece como `setup`.

**Assinatura:** `--durations=N`, `--durations-min=N`

**Exemplo:**

```python
# from practice/m10/command-line-options/test_moves.py
# python -m pytest -q --durations=3 --durations-min=0.01 practice/m10/command-line-options
```

**Aula:** [Suítes lentas](../../modules/m07/slow-suites/README.pt-BR.md)

## Executar os exemplos

Um teste falha de propósito, e outro é pulado:

```text
$ python -m pytest -q --tb=short practice/m10/command-line-options
.Fs...                                                                   [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m10/command-line-options/test_moves.py:17: in test_remove_takes_units
    assert remove(CABLE, 3).quantity == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)
=========================== short test summary info ============================
FAILED practice/m10/command-line-options/test_moves.py::test_remove_takes_units
1 failed, 4 passed, 1 skipped in 0.04s
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Próxima: Opções de configuração](../configuration-options/README.pt-BR.md)
