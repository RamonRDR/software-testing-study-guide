# Respostas do M08

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Respostas das atividades guiadas do M08. Tente cada atividade antes. Quando a pergunta é aberta, o texto diz o que uma boa resposta precisa ter.

## O ciclo do TDD

**Ciclo 1.** O passo vermelho obtém 0 em vez de 2. A mudança mais simples não olha para as unidades em estoque, porque nenhum teste pede isso. Ela precisa de `needs_restock` na importação de `stockroom.rules`:

```python
def boxes_to_order(product, target, box):
    if needs_restock(product):
        return target // box
    return 0
```

**Ciclo 2.** A função responde 5 em vez de 4, porque ignora as 4 unidades:

```python
def boxes_to_order(product, target, box):
    if needs_restock(product):
        return (target - product.quantity) // box
    return 0
```

**Ciclo 3.** Faltam 16 unidades, e `16 // 10` dá 1 em vez de 2. Somar `box - 1` antes da divisão faz uma parte de caixa contar como uma caixa inteira:

```python
def boxes_to_order(product, target, box):
    if needs_restock(product):
        return (target - product.quantity + box - 1) // box
    return 0
```

**Refatoração.** O caso sem pedido vem primeiro, e as unidades que faltam ganham um nome:

```python
def boxes_to_order(product, target, box):
    if not needs_restock(product):
        return 0
    missing = target - product.quantity
    return (missing + box - 1) // box
```

Estes são os testes no fim, com a função do Stockroom:

```python
# practice/m08/tdd-cycle/solution/test_boxes.py
from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product


def cable(quantity):
    return Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)


def test_above_the_reorder_point_needs_no_order():
    assert boxes_to_order(cable(5), target=20, box=10) == 0


def test_empty_stock_needs_the_whole_target():
    assert boxes_to_order(cable(0), target=20, box=10) == 2


def test_units_in_stock_are_not_ordered_again():
    assert boxes_to_order(cable(4), target=20, box=4) == 4


def test_part_of_a_box_needs_a_whole_box():
    assert boxes_to_order(cable(4), target=20, box=10) == 2
```

```text
$ python practice/check.py m08/tdd-cycle --solution
Tests that pass on the correct code: 4
caught  boxes-ignore-reorder-point: a product above its reorder point is ordered too
caught  boxes-forget-stock: the units already in stock are ignored
caught  boxes-round-down: the order leaves out the last box when it is not full
caught  boxes-one-too-many: an exact number of boxes gets one more box
Planted defects caught: 4 of 4
This does not prove that the suite is complete.
```

Os seus nomes podem ser outros. O que importa é que você viu cada teste novo falhar antes de mudar a função. Se o verificador ainda diz `MISSED` para todos os defeitos, a sua função continua no arquivo. A função do Stockroom também recusa uma caixa sem unidades e uma meta baixa demais. Essas seriam as próximas linhas da lista.

## Refatorar com testes

1. Um resultado possível, depois de três passos: `needs_restock`, depois `units_to_order`, depois `order_line`:

```python
# from practice/m08/refactoring-with-tests/solution/test_order_text.py
def units_to_order(product):
    """Return the units that bring the product to twice its reorder point."""
    return product.reorder_point * 2 - product.quantity


def order_line(product):
    units = units_to_order(product)
    word = "unit" if units == 1 else "units"
    return f"{product.sku}: {units} {word}\n"


def order_text(products):
    """Return one line for each product that needs restock."""
    return "".join(order_line(p) for p in products if needs_restock(p))
```

```text
$ python -m pytest -q practice/m08/refactoring-with-tests/solution
..                                                                       [100%]
2 passed in 0.01s
```

2. (a) e (c) são refatorações: quem chama a função recebe o mesmo texto. As chamadas do arquivo passam a lista pela posição, então aqui o nome do parâmetro também pode mudar. (b) e (d) mudam o comportamento. (b) poderia passar despercebida: os produtos do teste já estão em ordem alfabética, e os testes continuam verdes. É um motivo para olhar a proteção antes de começar.

3. Deixe a linha como está e anote. A solução também produz `CAB-001: 0 units`. Pedir 0 unidades ao fornecedor provavelmente é um engano, mas corrigi-lo é mudar uma regra: isso pede uma decisão, um teste próprio e outro commit. Se quiser proteção durante a refatoração, registre o resultado de hoje em um teste. A próxima aula trata disso.

## Testar código legado

```python
# from practice/m08/legacy-code/solution/test_label_today.py
def test_a_name_with_exactly_the_width_is_not_cut():
    assert label(product("USB cable"), w=9) == "001 USB CABLE"


def test_box_label_shows_the_units():
    assert label(product(quantity=10), f=1) == "001 USB CABLE x10"


def test_box_label_of_a_low_product_has_no_mark():
    assert label(product(quantity=3), f=1) == "001 USB CABLE x3"


def test_spaces_around_the_name_are_removed():
    assert label(product("  USB cable ")) == "001 USB CABLE"
```

```text
$ python practice/check.py m08/legacy-code --solution
Tests that pass on the correct code: 5
caught  label-cuts-one-more: a name with exactly the full width is cut
caught  label-marks-box: the box label loses its units when the stock is low
caught  m08-label-keeps-spaces: the spaces around the name are printed
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

1. Com `w=9`, "USB cable" tem exatamente 9 caracteres, contando o espaço, e não é cortado.
2. Não. A etiqueta de caixa de um produto com estoque baixo mostra só as unidades. Pode ser de propósito ou não. O teste registra, e uma pessoa decide.
3. Os espaços são removidos.

`tests/test_labels.py` também registra que a marca não conta na largura: com `w=9`, um produto com estoque baixo dá `001 * USB CABLE`, que tem mais de 9 caracteres. Registra ainda a etiqueta de prateleira e a de caixa com 0 unidades. Uma boa resposta cita pelo menos um ponto que os seus testes não registram e diz se uma mudança ali seria percebida.

## Uma estratégia de testes por risco

Uma tabela possível:

| Risco | Impacto | Probabilidade | Decisão |
|---|---|---|---|
| Importação de CSV | Alto: quantidades erradas que ninguém confere | Alta: o arquivo mudou três vezes neste ano | Primeiro, teste de integração com um arquivo real em `tmp_path` |
| Alerta diário | Alto: os produtos acabam e só o log sabe | Alta: o servidor parou duas vezes no mês passado | Primeiro, teste unitário de `notify` com uma função fake de e-mail |
| Retiradas pela API | Alto: pedidos que não podem ser enviados | Baixa: código curto que raramente muda | A próxima da fila |
| Etiquetas | Baixo: quem está na prateleira vê o erro | Baixa: o código não muda há anos | Depois. Registrar o comportamento antes da próxima mudança |
| Ordem da lista | Baixo: as pessoas demoram mais | Baixa: nada sugere uma mudança | Agora não |

A API é a linha difícil. O impacto dela é tão alto quanto o das duas primeiras, mas nenhum fato torna a falha provável agora. Outra escolha é aceitável se um fato a sustenta, por exemplo se o outro programa vai começar a usar a API na semana que vem. Uma boa resposta usa os fatos, deixa algo de fora e diz por quê.

O comando mostra que `tests/test_alerts.py` falha com o defeito plantado: um alerta que falhou e conta como enviado já é percebido. Então essa parte não precisa de um teste novo, e o tempo vai para o que não está protegido. Sobre o alerta, você pode perguntar por outros defeitos, como uma falha que não deixa nada no log. Isso muda o plano, mas não a tabela: o risco continua alto, e agora tem proteção.

## Revisar testes

1. `test_received_units_are_added` não precisa de mudança. Tem valores claros, uma regra e um nome que a explica.

2. Comentários possíveis:

- `test_remove_all`: "O último `assert` está dentro do bloco `with`, depois da linha que gera a exceção, então nunca é executado. Se uma retirada recusada mudasse o primeiro produto, o teste continuaria passando. Você pode tirá-lo do bloco e pôr a regra no nome?"
- `test_to_restock`: "A lista esperada é calculada com `needs_restock`, a mesma função que o código usa. Se essa regra estiver errada, os dois lados erram juntos. Você pode escrever os SKUs à mão? O teclado está exatamente no ponto de reposição, então é um bom caso."
- `test_days_left`: "Sem uma comparação, qualquer número diferente de 0 passa. 10 unidades a 4 por dia duram 2,5 dias, e um resultado de 2 não seria percebido. Você pode comparar com 2.5?"

3. Os testes corrigidos:

```python
# from practice/m08/reviewing-tests/solution/test_pull_request.py
def test_a_refused_removal_changes_no_product():
    stock = make_stock()
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 2, "MOU-001": 4})
    assert stock.get("CAB-001").quantity == 10


def test_products_at_or_below_the_reorder_point_need_restock():
    assert make_stock().to_restock() == ["KEY-001", "MOU-001"]


def test_days_left_keeps_the_fraction():
    assert days_left(make_stock().get("CAB-001"), daily_use=4) == 2.5
```

```text
$ python practice/check.py m08/reviewing-tests --solution
Tests that pass on the correct code: 4
caught  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
caught  restock-ignores-reorder-point: a product at its reorder point does not need restock
caught  days-left-rounds: days_left drops the fraction of a day
Planted defects caught: 3 of 3
This does not prove that the suite is complete.
```

`needs_restock` também sai da importação, porque o teste não a usa mais.

## A suíte no CI

**Parte 1**

1. Não. `testing-smoke` tem `needs: quality`, então só começa quando `quality` passou nos dois sistemas. Uma falha no primeiro job esconde o resultado do segundo, por isso corrija-a primeiro.
2. Uma boa resposta cita três destas: o outro sistema; a ordem do último teste ao primeiro; a cobertura completa de desvios; as versões do lock em um ambiente novo; os exemplos das aulas; as verificações do job `quality`.

**Parte 2**

1. `test_an_accent_is_kept` falha. Com `encoding="cp1252"` em `write_text`, o `ç` é escrito como um byte que não é UTF-8 válido, e `read_products` gera `UnicodeDecodeError`. `test_a_good_row_is_imported` passa porque as letras dele têm os mesmos bytes nas duas codificações.

2. A busca faz os dois testes falharem, porque os dois arquivos são escritos sem codificação. O que hoje passa no CI falharia no dia em que alguém pusesse um acento nele. A correção é a mesma nos dois. Este é o segundo teste:

```python
# from practice/m08/suite-in-ci/solution/test_supplier_rows.py
def test_an_accent_is_kept(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(HEADER + "CAB-001,Cabo de força,10,4\n", encoding="utf-8")
    assert [p.name for p in read_products(path).products] == ["Cabo de força"]
```

```text
$ python -X warn_default_encoding -m pytest -q --tb=no -W error::EncodingWarning practice/m08/suite-in-ci/solution
..                                                                       [100%]
2 passed in 0.02s
```

O importador não precisa de mudança. Ele já diz com qual codificação lê.

## Manter e remover testes

1. Atualizar. A regra mudou de propósito, e a documentação da função confirma: com estoque suficiente, um pedido pago é enviado. Unir com `test_paid_order` ou excluir perderia o caso do limite, que nenhum outro teste confere.

2. Um resultado possível:

- `test_paid_order` fica, com o nome da regra.
- `test_paid_order_with_four_units` é unido a ele: 3 e 4 unidades, com 10 em estoque, são o mesmo tipo de entrada.
- `test_the_decision_is_text` é excluído: os outros testes comparam com textos exatos, então já falham com qualquer outra coisa.
- Os três testes do fim ficam como estão. Cada um protege um resultado diferente.

```python
# from practice/m08/test-maintenance/solution/test_decisions.py
def test_a_paid_order_ships():
    assert decide(3) == "ship"


def test_an_order_can_take_the_whole_stock():
    assert decide(10) == "ship"


def test_an_unpaid_order_is_held():
    assert decide(3, paid=False) == "hold"


def test_an_order_above_the_stock_can_wait():
    assert decide(11, backorder_allowed=True) == "backorder"


def test_an_order_above_the_stock_is_rejected():
    assert decide(11) == "reject"
```

```text
$ python practice/check.py m08/test-maintenance --solution
Tests that pass on the correct code: 5
caught  decision-refuses-last-unit: an order for the whole stock does not ship
caught  decision-ignores-payment: an unpaid order ships
caught  decision-ignores-backorder: every order without stock waits as a backorder
caught  m08-order-never-waits: an order that could wait is rejected
Planted defects caught: 4 of 4
This does not prove that the suite is complete.
```

3. Sem o teste do estoque inteiro, o verificador diz `MISSED  decision-refuses-last-unit`. Essa é a proteção que se perderia ao excluir o teste só porque ele falhava.

O verificador não obriga você a remover os testes repetidos, porque eles não prejudicam o resultado. Essa decisão é sua, e o motivo vai na mensagem do commit.

[Voltar ao guia](../../../docs/localized/README.pt-BR.md)
