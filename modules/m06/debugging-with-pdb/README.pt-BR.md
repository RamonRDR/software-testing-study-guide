# Depurar com pdb

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Parar em uma falha, inspecionar valores e avançar pelo código com o pdb

## Pré-requisitos

[Ler um traceback](../reading-tracebacks/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Uma falha mostra os valores finais. Para ver como o código chegou até eles, você pode pará-lo e olhar. O `pdb` é o depurador que vem com o Python: ele para o programa em uma linha, mostra `(Pdb)` e espera um comando.

Há duas formas de parar:

- `python -m pytest --pdb` para em cada falha, e você pode olhar os valores que estavam ali.
- `breakpoint()`, escrito no código, para logo antes de a próxima linha ser executada, e você pode acompanhar o código a partir dali.

Cinco comandos bastam para começar:

- `p expression` mostra um valor.
- `n` executa a linha atual e para na seguinte.
- `s` faz o mesmo, mas, quando a linha chama uma função, entra nela.
- `c` continua até a próxima parada.
- `q` sai.

Antes de olhar um valor, diga o que espera ver. O defeito está perto do primeiro valor que surpreende você.

## Exemplos

Cada produto com estoque baixo deve ser pedido até o dobro do ponto de reposição. O mouse tem 3 unidades e ponto de reposição 5, então o pedido deveria ser 7:

```python
# practice/m06/debugging-with-pdb/example/test_orders.py
from stockroom.rules import Product, needs_restock

PRODUCTS = [
    Product("KEY-001", "Keyboard", quantity=1, reorder_point=2),
    Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
]


def units_to_order(products):
    """For each low product, order up to twice its reorder point."""
    orders = {}
    units = 0
    for product in products:
        if needs_restock(product):
            units += product.reorder_point * 2 - product.quantity
            orders[product.sku] = units
    return orders


def test_each_product_has_its_own_units():
    orders = units_to_order(PRODUCTS)
    assert orders == {"KEY-001": 3, "MOU-001": 7}
```

`test_orders_stopped.py` é o mesmo arquivo com uma linha a mais:

```python
# from practice/m06/debugging-with-pdb/example/test_orders_stopped.py
    for product in products:
        if needs_restock(product):
            breakpoint()
            units += product.reorder_point * 2 - product.quantity
            orders[product.sku] = units
```

Execute os dois comandos e digite o que aparece depois de `(Pdb)` na próxima seção:

```bash
python -m pytest -q --pdb practice/m06/debugging-with-pdb/example/test_orders.py
python -m pytest -q practice/m06/debugging-with-pdb/example/test_orders_stopped.py
```

## Resultados esperados

Sem o depurador, a falha mostra que o mouse tem 10, e não 7:

```text
$ python -m pytest -q practice/m06/debugging-with-pdb/example/test_orders.py
F                                                                        [100%]
=================================== FAILURES ===================================
_____________________ test_each_product_has_its_own_units ______________________

    def test_each_product_has_its_own_units():
        orders = units_to_order(PRODUCTS)
>       assert orders == {"KEY-001": 3, "MOU-001": 7}
E       AssertionError: assert {'KEY-001': 3, 'MOU-001': 10} == {'KEY-001': 3, 'MOU-001': 7}
E         
E         Omitting 1 identical items, use -vv to show
E         Differing items:
E         {'MOU-001': 10} != {'MOU-001': 7}
E         Use -v to get more diff

practice/m06/debugging-with-pdb/example/test_orders.py:23: AssertionError
=========================== short test summary info ============================
FAILED practice/m06/debugging-with-pdb/example/test_orders.py::test_each_product_has_its_own_units
1 failed in 0.02s
```

Com `--pdb`, o pytest mostra a mesma falha e para no `assert`. O seu terminal também mostra algumas linhas de separação e o caminho completo do arquivo. Aqui essas linhas foram omitidas e o caminho está encurtado:

```text
> practice/m06/debugging-with-pdb/example/test_orders.py(23)test_each_product_has_its_own_units()
-> assert orders == {"KEY-001": 3, "MOU-001": 7}
(Pdb) p orders
{'KEY-001': 3, 'MOU-001': 10}
(Pdb) q
```

O valor errado está ali, mas `units_to_order` já terminou. A parada é tarde demais para ver como ele foi feito. O segundo comando para dentro do laço:

```text
> practice/m06/debugging-with-pdb/example/test_orders_stopped.py(17)units_to_order()
-> units += product.reorder_point * 2 - product.quantity
(Pdb) p product.sku, units
('KEY-001', 0)
(Pdb) n
> practice/m06/debugging-with-pdb/example/test_orders_stopped.py(18)units_to_order()
-> orders[product.sku] = units
(Pdb) p units
3
(Pdb) c
> practice/m06/debugging-with-pdb/example/test_orders_stopped.py(17)units_to_order()
-> units += product.reorder_point * 2 - product.quantity
(Pdb) p product.sku, units
('MOU-001', 3)
(Pdb) q
```

A linha com a seta ainda não foi executada. No teclado, `units` começa em 0 e vira 3, como esperado. No mouse, deveria começar em 0 de novo, mas já está em 3. As unidades do primeiro produto são somadas às do segundo, e 3 mais 7 dá o 10 da falha. A correção é `units =` no lugar de `units +=`.

## Erros comuns

Apertar `n` muitas vezes sem uma pergunta em mente: pare perto do valor suspeito e olhe dois ou três nomes. Achar que a linha com a seta já foi executada. Esquecer `breakpoint()` no código: onde não há teclado para responder, como em um servidor, o teste falha com `BdbQuit`.

## Segurança

O que você digita em `(Pdb)` é executado como código de verdade, então uma chamada que apaga ou envia algo faz isso mesmo. Não pare um programa que está atendendo pessoas reais.

## Atividade guiada

`only_low` deveria manter só os produtos que precisam de reposição, mas o hub USB, com 9 unidades e ponto de reposição 3, continua na lista:

```python
# from practice/m06/debugging-with-pdb/start/test_only_low.py
def only_low(stock, skus):
    """Return the SKUs that need restock, in the same order."""
    low = stock.to_restock()
    for sku in skus:
        if sku not in low:
            skus.remove(sku)
    return skus


def test_only_the_low_products_stay():
    skus = ["CAB-001", "HUB-001", "KEY-001", "MOU-001"]
    assert only_low(make_stock(), skus) == ["KEY-001", "MOU-001"]
```

```bash
python -m pytest -q practice/m06/debugging-with-pdb/start
```

Escreva `breakpoint()` como primeira linha dentro do `for`, execute o teste de novo e, em cada parada, use `p sku, skus` e depois `c`. Anote quais SKUs o laço visita. Qual deles nunca é visitado, e por quê?

Corrija a função, retire o `breakpoint()` e execute o verificador:

```bash
python practice/check.py m06/debugging-with-pdb
```

Compare com a [resposta](../answers/README.pt-BR.md#depurar-com-pdb).

## Resumo

`--pdb` mostra os valores na hora da falha. `breakpoint()` mostra como eles foram feitos. Diga o que espera, olhe e pare na primeira surpresa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Ler um traceback](../reading-tracebacks/README.pt-BR.md) · [Próxima: Logs e saída capturada](../logs-and-captured-output/README.pt-BR.md)
