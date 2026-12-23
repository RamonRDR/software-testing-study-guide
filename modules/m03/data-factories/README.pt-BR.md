# Fábricas de dados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Criar dados de teste que mostram só os valores importantes para o teste

## Pré-requisitos

[Arquivos temporários com tmp_path](../tmp-path/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Uma fixture é boa quando vários testes precisam dos mesmos dados. Quando cada teste precisa de uma pequena variação, um valor fixo atrapalha: o teste tem que ajustá-lo, e o número que explica o resultado desaparece.

Uma fábrica de dados é uma função comum que cria dados de teste válidos. Ela tem um valor padrão para cada campo, e o teste passa só os campos importantes para a regra dele. Quem lê o teste vê esses valores e ignora o resto.

A regra que mantém isso honesto: se o resultado depende de um valor, escreva esse valor no teste, mesmo quando ele é igual ao padrão.

## Exemplos

Sem uma fábrica, o teste tem que preencher campos que não importam para ele:

```python
def test_one_unit_above_the_reorder_point_does_not_need_restock():
    cable = Product("CAB-001", "USB cable", quantity=5, reorder_point=4)
    assert needs_restock(cable) is False
```

Com `make_product`, ficam só os números que decidem o resultado. `**changes` reúne os argumentos nomeados em um dicionário, e eles substituem os valores padrão:

```python
# practice/m03/data-factories/example/test_factory.py
from stockroom.rules import Product, needs_restock, receive


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


def test_receive_adds_units():
    assert receive(make_product(quantity=2), 5).quantity == 7


def test_one_unit_above_the_reorder_point_does_not_need_restock():
    assert needs_restock(make_product(quantity=5, reorder_point=4)) is False
```

```bash
python -m pytest -q practice/m03/data-factories/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m03/data-factories/example
..                                                                       [100%]
2 passed in 0.01s
```

No segundo teste, 5 e 4 estão visíveis e lado a lado, então você confere a resposta sem abrir a fábrica. No primeiro, o ponto de reposição não aparece, porque não muda o resultado.

## Erros comuns

Depender de um valor padrão sem mostrá-lo: alguém troca 10 por 20 na fábrica, e testes distantes falham ou deixam de conferir o limite. Escolher valores padrão inválidos: todo teste teria que corrigi-los. Usar valores aleatórios: uma falha pode não se repetir. Colocar regras dentro da fábrica, como calcular a quantidade esperada: ela passaria a precisar dos próprios testes. Um nome de campo errado não passa despercebido: `Product` gera `TypeError`.

## Segurança

Com uma fábrica é fácil inventar dados, então não há motivo para copiar registros reais. Use nomes e códigos claramente fictícios.

## Atividade guiada

Esta fábrica não aceita mudanças, então os testes usam o único produto que existe:

```python
# practice/m03/data-factories/start/test_products.py
from stockroom.forecast import days_left
from stockroom.rules import Product, needs_restock, remove


def make_product():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_product_at_its_reorder_point_needs_restock():
    assert needs_restock(remove(make_product(), 7)) is True


def test_days_left_can_end_in_half_a_day():
    assert days_left(make_product(), 2) == 5
```

Os dois nomes prometem um caso que o teste não confere. Execute o verificador e depois calcule à mão qual quantidade cada teste usa de verdade:

```bash
python practice/check.py m03/data-factories
```

Faça `make_product` aceitar mudanças, como no exemplo. Em cada teste, passe os valores que tornam o nome verdadeiro e corrija o resultado esperado se for preciso. `days_left` divide a quantidade pelo uso diário. Compare com a [resposta](../answers/README.pt-BR.md#fábricas-de-dados).

## Resumo

Uma fábrica preenche o que não importa, para que o teste mostre o que importa. Se um valor decide o resultado, ele precisa estar no teste.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Arquivos temporários com tmp_path](../tmp-path/README.pt-BR.md) · [Próxima: Fixtures parametrizadas](../parametrized-fixtures/README.pt-BR.md)
