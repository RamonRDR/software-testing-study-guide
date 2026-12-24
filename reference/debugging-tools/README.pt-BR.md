# Ferramentas de depuração

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Ferramentas para parar o código, olhar valores e encontrar a origem de uma falha. Nos exemplos, `debug` digita os seus comandos em `(Pdb)` e devolve as respostas.

## `--pdb`

**Finalidade:** Interrompe a execução em cada falha e espera comandos, para que você veja os valores finais. Uma função que já retornou não pode mais ser inspecionada.

**Assinatura:** `python -m pytest --pdb`

**Exemplo:**

```python
# from practice/m10/debugging-tools/test_debugger.py
# python -m pytest -q --pdb practice/m06/debugging-with-pdb/example/test_orders.py
```

**Aula:** [Depurar com pdb](../../modules/m06/debugging-with-pdb/README.pt-BR.md)

## `breakpoint`

**Finalidade:** Interrompe o código no ponto em que você o escreve, antes que a linha seguinte seja executada. Remova-o no fim: onde ninguém pode digitar, o teste falha com `BdbQuit`.

**Assinatura:** `breakpoint()`

**Exemplo:**

```python
# from practice/m06/debugging-with-pdb/example/test_orders_stopped.py
    for product in products:
        if needs_restock(product):
            breakpoint()
            units += product.reorder_point * 2 - product.quantity
            orders[product.sku] = units
```

**Aula:** [Depurar com pdb](../../modules/m06/debugging-with-pdb/README.pt-BR.md)

## `p`

**Finalidade:** Mostra o valor de uma expressão no ponto de parada. Diga antes o que espera ver. A expressão é código real, por isso uma chamada nela acontece de verdade.

**Assinatura:** `p expression`

**Exemplo:**

```python
# from practice/m10/debugging-tools/test_debugger.py
def test_p_prints_a_value():
    assert debug("p products[0].sku, len(products)") == ["('KEY-001', 2)"]
```

**Aula:** [Depurar com pdb](../../modules/m06/debugging-with-pdb/README.pt-BR.md)

## `n`

**Finalidade:** Executa a linha atual e para na próxima da mesma função. A linha que o `pdb` mostra ainda não foi executada.

**Assinatura:** `n`, `next`

**Exemplo:**

```python
# from practice/m10/debugging-tools/test_debugger.py
def test_n_runs_the_line():
    # The first line is "total = 0".
    *_, total = debug("n", "p total")
    assert total == "0"
```

**Aula:** [Depurar com pdb](../../modules/m06/debugging-with-pdb/README.pt-BR.md)

## `s`

**Finalidade:** Faz o mesmo que `n`, mas entra em uma função que a linha chama. Aqui, a parada é em `needs_restock`, no arquivo `rules.py`.

**Assinatura:** `s`, `step`

**Exemplo:**

```python
# from practice/m10/debugging-tools/test_debugger.py
def test_s_goes_inside_the_function():
    *_, step = debug("n", "n", "s")
    assert "rules.py" in step
    assert "needs_restock(product)" in step
```

**Aula:** [Depurar com pdb](../../modules/m06/debugging-with-pdb/README.pt-BR.md)

## `c`

**Finalidade:** Continua até a próxima parada. Aqui, `b` cria uma parada em cada chamada de `needs_restock`, e a segunda é a do mouse. Para sair, use `q`.

**Assinatura:** `c`, `cont`, `continue`

**Exemplo:**

```python
# from practice/m10/debugging-tools/test_debugger.py
def test_c_continues_until_the_next_stop():
    *_, sku = debug("b needs_restock", "c", "c", "p product.sku")
    assert sku == "'MOU-001'"
```

**Aula:** [Depurar com pdb](../../modules/m06/debugging-with-pdb/README.pt-BR.md)

## `raise ... from`

**Finalidade:** Mantém o primeiro erro no traceback, antes de "The above exception was the direct cause of the following exception". Procure a origem acima dessa frase.

**Assinatura:** `raise new_error from original_error`

**Exemplo:**

```python
# from stockroom/storage.py
    except (ValueError, TypeError) as error:
        raise ValueError(f"{path.name} is not a valid stock file") from error
```

**Aula:** [Ler um traceback](../../modules/m06/reading-tracebacks/README.pt-BR.md)

## `git bisect run`

**Finalidade:** Encontra o commit que quebrou uma regra, executando um teste em cada passo. Mantenha o teste em um arquivo fora dos commits e termine com `git bisect reset`.

**Assinatura:** `git bisect run command`

**Exemplo:**

```python
# from practice/m10/debugging-tools/test_debugger.py
# git bisect start HEAD HEAD~11
# git bisect run python -m pytest -q test_thursday.py
# git bisect reset
```

**Aula:** [Encontrar o commit com git bisect](../../modules/m06/bisecting-history/README.pt-BR.md)

## Executar os exemplos

Os exemplos de `pdb` usam esta função e este auxiliar:

```python
# from practice/m10/debugging-tools/test_debugger.py
PRODUCTS = [
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
]


def units_to_order(products):
    total = 0
    for product in products:
        if needs_restock(product):
            total += product.reorder_point * 2 - product.quantity
    return total


def debug(*commands):
    """Stop at the first line of units_to_order, type the commands, return the answers."""
    screen = io.StringIO()
    debugger = pdb.Pdb(stdin=io.StringIO("\n".join([*commands, "q"]) + "\n"),
                       stdout=screen, nosigint=True, readrc=False)
    with suppress(bdb.BdbQuit):
        debugger.runcall(units_to_order, PRODUCTS)
    debugger.clear_all_breaks()
    # The first answer is the line of the stop, and the last one belongs to q.
    return [answer.strip() for answer in screen.getvalue().split("(Pdb) ")[1:-1]]
```

```text
$ python -m pytest -q practice/m10/debugging-tools
.....                                                                    [100%]
5 passed in 0.01s
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Padrões de integração](../integration-patterns/README.pt-BR.md) · [Próxima: Opções de cobertura](../coverage-options/README.pt-BR.md)
