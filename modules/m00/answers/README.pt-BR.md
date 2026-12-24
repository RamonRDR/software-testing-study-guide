# Respostas do M00

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respostas das atividades guiadas do M00. Tente cada atividade antes. Quando a pergunta é aberta, o texto diz o que uma boa resposta precisa ter.

## Por que testar software

1. **Sim.** O limite é uma decisão, e um pedido exatamente no limite é o caso em que as pessoas erram. O teste encontra um `>` escrito como `>=`, ou o contrário.
2. **Não.** Ele é executado uma vez, e você confere o resultado olhando doze fotos. Uma cópia dos arquivos protege mais do que um teste.
3. **Sim.** Um defeito que já aconteceu pode voltar. O teste repete o caso que deu o total errado.
4. **Não.** O Python já testa o `len`. Teste as suas próprias regras.

Uma boa resposta diz qual é o defeito. "Sim, porque é importante" não basta. Mudar a resposta do caso 2 é aceitável se o script for reutilizado.

## Ambiente virtual e dependências fixadas

O pip recusa, e nada é instalado. A mensagem começa assim e depois sugere uma linha com um hash:

```text
ERROR: Hashes are required in --require-hashes mode, but they are missing from some requirements.
```

Esse hash é o do arquivo que acabou de ser baixado. Se você o copia sem conferir, aprova o que quer que tenha chegado, e é isso que o hash deveria impedir. Compare com uma fonte em que você confia, como a página do projeto no PyPI ou o lock deste repositório, onde o mesmo hash aparece para o pytest 9.2.0.

## O projeto Stockroom

1. Sim. `remove` só recusa quando `amount > product.quantity`, e 10 não é maior que 10.
2. Não. `SKU_PATTERN` pede letras maiúsculas, então `Product` gera `ValueError`.
3. Sim. `needs_restock` usa `<=`, então estar no ponto de reposição conta.
4. `ValueError`. `receive` exige pelo menos 1.
5. `TypeError`. No Python, `True` vale como o número 1, e `_require_whole_number` o recusa de propósito.

```pycon
>>> from stockroom.rules import Product, needs_restock, receive, remove
>>> cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
>>> remove(cable, 10).quantity
0
>>> Product("cab-001", "USB cable", quantity=10, reorder_point=4)
Traceback (most recent call last):
  ...
ValueError: sku must look like ABC-123
>>> needs_restock(remove(cable, 6))
True
>>> receive(cable, 0)
Traceback (most recent call last):
  ...
ValueError: amount must be at least 1
>>> receive(cable, True)
Traceback (most recent call last):
  ...
TypeError: amount must be a whole number
```

Uma boa resposta aponta a linha do código, não só sim ou não.

## Seu primeiro teste

```python
# practice/m00/first-test/solution/test_remove.py
from stockroom.rules import Product, remove


def test_remove_takes_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
```

```text
$ python practice/check.py m00/first-test --solution
Tests that pass on the correct code: 1
caught  remove-adds-units: remove adds units instead of taking them
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Retirar 1 unidade esconderia o segundo defeito: tirar `amount` e tirar sempre 1 dão o mesmo resultado quando a quantidade é 1. Qualquer quantidade de 2 a 10 serve, assim como outro nome de função que comece com `test_`.

## Ver um teste falhar

```python
# practice/m00/watching-a-test-fail/solution/test_restock.py
from stockroom.rules import Product, needs_restock


def test_stock_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True


def test_stock_above_the_reorder_point_does_not_need_restock():
    cable = Product("CAB-001", "USB cable", quantity=5, reorder_point=4)
    assert needs_restock(cable) is False
```

```text
$ python practice/check.py m00/watching-a-test-fail --solution
Tests that pass on the correct code: 2
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  restock-always: every product needs restock
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

O teste original usava 1 unidade, longe do limite, onde a regra correta e os dois defeitos dão a mesma resposta. Com exatamente 4 unidades, `<` e `<=` são diferentes. Com 5, só uma regra que sempre pede reposição responde sim. Nenhum dos dois testes encontra os dois defeitos sozinho.

## Arquivos de teste e estrutura do projeto

Dois nomes estavam errados: o arquivo `stock_checks.py` e a função `receive_adds_units`. Renomeie o arquivo para um nome como `test_stock.py`, e a função para `test_receive_adds_units`:

```python
# practice/m00/test-layout/solution/test_stock.py
from stockroom.rules import Product, receive, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def test_remove_takes_units():
    assert remove(make_cable(), 3).quantity == 7
```

```text
$ python practice/check.py m00/test-layout --solution
Tests that pass on the correct code: 2
caught  receive-ignores-amount: receive always adds one unit
caught  remove-ignores-amount: remove always takes one unit
Planted defects caught: 2 of 2
This does not prove that the suite is complete.
```

Se o verificador disser que um defeito passou, olhe o número de testes: com 1 em vez de 2, um nome ainda está errado.

## O ciclo diário de testes

O teste que falha é `test_remove_can_empty_the_stock`. A regra quebrada: precisa ser possível retirar todas as unidades. Na suíte inteira, quatro testes de outros arquivos também falham com essa mudança, porque usam a mesma regra. O verificador mostra a mesma falha sem mudar os seus arquivos:

```text
$ python practice/check.py tests/test_rules.py --show remove-rejects-last-unit
..F.........................                                             [100%]
=================================== FAILURES ===================================
_______________________ test_remove_can_empty_the_stock ________________________
suite/test_rules.py:22: in test_remove_can_empty_the_stock
    assert remove(make_product(quantity=10), 10).quantity == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
stockroom/rules.py:53: in remove
    raise InsufficientStock(
E   stockroom.rules.InsufficientStock: CAB-001 has 10 units, cannot remove 10
=========================== short test summary info ============================
FAILED suite/test_rules.py::test_remove_can_empty_the_stock - stockroom.rules...
1 failed, 27 passed in 0.05s
```

Com `-x`, o pytest para ali e não executa o resto. Depois que você desfaz a mudança, `--lf` executa só esse teste, e ele passa. Em seguida a suíte completa passa, e `git diff stockroom/rules.py` não mostra nada. As respostas que você escreveu nas pastas `start` são outras mudanças, e você pode mantê-las.

Uma boa resposta diz a regra em palavras. "A linha 22 falhou" diz onde, não o que quebrou.

[Voltar ao guia](../../../docs/localized/README.pt-BR.md)
