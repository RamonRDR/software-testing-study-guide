# Validation & Negative Cases: Solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## A solução

Um arquivo, com os valores aceitos primeiro e depois um teste para cada tipo de recusa:

```python
# practice/m09/validation-negative-cases/solution/test_product.py
import pytest

from stockroom.rules import Product


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


def test_a_valid_product_keeps_the_four_values():
    product = make_product()
    assert (product.sku, product.name) == ("CAB-001", "USB cable")
    assert (product.quantity, product.reorder_point) == (10, 4)


@pytest.mark.parametrize(("field", "value"), [
    pytest.param("sku", "AAA-000", id="first letters and digits"),
    pytest.param("sku", "ZZZ-999", id="last letters and digits"),
    pytest.param("name", "X", id="name with one letter"),
    pytest.param("name", "Cabo único 2 m", id="name with accents and digits"),
    pytest.param("quantity", 0, id="no units"),
    pytest.param("reorder_point", 0, id="reorder point zero"),
])
def test_an_extreme_valid_value_is_accepted(field, value):
    assert getattr(make_product(**{field: value}), field) == value


@pytest.mark.parametrize("sku", [
    pytest.param("", id="empty"),
    pytest.param("cab-001", id="lowercase"),
    pytest.param("CAB001", id="no hyphen"),
    pytest.param("CA-001", id="two letters"),
    pytest.param("CABX-001", id="four letters"),
    pytest.param("CAB-01", id="two digits"),
    pytest.param("CAB-0011", id="four digits"),
    pytest.param("CAB-001 ", id="space at the end"),
    pytest.param(" CAB-001", id="space at the start"),
])
def test_a_sku_with_another_format_is_refused(sku):
    with pytest.raises(ValueError, match="sku must look like ABC-123"):
        make_product(sku=sku)


@pytest.mark.parametrize("name", [
    pytest.param("", id="empty"),
    pytest.param("   ", id="only spaces"),
])
def test_a_name_without_letters_is_refused(name):
    with pytest.raises(ValueError, match="name must not be empty"):
        make_product(name=name)


@pytest.mark.parametrize("field", ["sku", "name"])
@pytest.mark.parametrize("value", [
    pytest.param(None, id="missing"),
    pytest.param(123, id="number"),
])
def test_a_text_field_with_another_type_is_refused(field, value):
    with pytest.raises(TypeError, match=f"{field} must be text"):
        make_product(**{field: value})


@pytest.mark.parametrize("field", ["quantity", "reorder_point"])
def test_a_negative_number_is_refused(field):
    with pytest.raises(ValueError, match=f"{field} must be at least 0"):
        make_product(**{field: -1})


@pytest.mark.parametrize("field", ["quantity", "reorder_point"])
@pytest.mark.parametrize("value", [
    pytest.param(None, id="missing"),
    pytest.param("10", id="text"),
    pytest.param(2.5, id="fraction"),
    pytest.param(True, id="yes or no"),
])
def test_a_number_with_another_type_is_refused(field, value):
    with pytest.raises(TypeError, match=f"{field} must be a whole number"):
        make_product(**{field: value})
```

## Resultado esperado

```text
$ python practice/check.py m09/validation-negative-cases --solution
Tests that pass on the correct code: 32
caught  m09-sku-ignores-what-follows: a SKU with extra characters at the end is accepted
caught  m09-sku-without-hyphen: a SKU without the hyphen is accepted
caught  m02-sku-accepts-lowercase: a SKU with lowercase letters is accepted
caught  m02-name-accepts-spaces: a name with only spaces is accepted
caught  m09-name-of-any-type: a name that is not text loses its documented error
caught  m09-true-counts-as-one: True is accepted as a number
caught  m09-wrong-type-is-value-error: a number of the wrong type raises ValueError
caught  m09-message-names-wrong-field: a wrong reorder point is reported as quantity
caught  m02-minimum-is-refused: the smallest valid number is refused
Planted defects caught: 9 of 9
This does not prove that the suite is complete.
```

Uma boa suíte pode ter mais ou menos casos. Compare os grupos, não o número.

## Decisões

**O que estava errado no início.** O arquivo tinha um exemplo para quase todo problema e não percebia quase nada, por três motivos:

- `pytest.raises(Exception)` aceita qualquer erro. Sem a verificação do nome, `None` chega a `self.name.strip()` e causa um `AttributeError`. O produto continua recusado, mas por acidente, com uma mensagem que não ajuda ninguém.
- Três das quatro linhas tinham dois ou mais valores inválidos. Na terceira, o SKU é recusado primeiro, e assim ninguém chega a olhar a quantidade.
- O único produto válido estava longe dos limites. Ninguém perguntou se 0 unidades é uma quantidade válida.

**Os grupos do SKU.** O formato tem um número fixo de letras e de dígitos, então cada contagem é um limite: duas e quatro letras, dois e quatro dígitos. O hífen, as maiúsculas e o que vem antes ou depois são grupos separados. O espaço no fim merece um caso próprio, porque é o que as pessoas copiam de uma planilha, e porque é invisível em um relatório.

**Mais casos do que defeitos.** Nove casos bastariam para os nove defeitos. Os outros existem porque a regra tem mais partes do que o verificador tem defeitos. Um SKU com duas letras é recusado hoje, e uma mudança no padrão poderia aceitá-lo amanhã.

**`make_product` recebe só o que muda.** Em `make_product(quantity=-1)`, quem lê vê o único valor inválido, e um segundo problema não entra por descuido.

**Os dois campos numéricos compartilham os testes.** A regra é a mesma para os dois, e a mensagem traz o nome do campo. Esse nome importa: com o defeito `m09-message-names-wrong-field`, o produto é recusado com o tipo certo, e o formulário mostra o erro ao lado do campo errado.

**Alternativas recusadas:**

- Uma tabela grande com os quatro campos, o erro e a mensagem em cada linha. Funcionaria, mas quem lê teria de comparar linhas para ver o que é diferente. Um teste para cada tipo de recusa tem um nome que diz a regra.
- Verificar a mensagem com `==`. `match` procura o texto dentro da mensagem, e isso basta aqui: o campo e a regra. Se a mensagem ganhar um detalhe no fim, o teste continua válido.
- Um caso para cada letra e dígito. Eles estão no mesmo grupo. O primeiro e o último de cada, `AAA-000` e `ZZZ-999`, são os limites.

## Extensões

**1. Dois problemas.** As regras dizem que cada valor é recusado, mas não qual verificação vem primeiro. O teste deve prometer só isso:

```python
# practice/m09/validation-negative-cases/extension/test_two_problems.py
import pytest

from stockroom.rules import Product


def test_a_product_with_two_problems_is_refused():
    with pytest.raises(ValueError):
        Product("cab-001", "USB cable", quantity=-1, reorder_point=4)
```

Os dois erros são `ValueError`, então o teste passa em qualquer ordem. Se o formulário precisasse mostrar todos os problemas de uma vez, essa seria uma regra nova, e `Product` teria de mudar. Este é o único lugar em que um caso com dois problemas faz sentido, porque os dois problemas são o assunto.

**2. Dígitos de outro sistema de escrita.** O caso usa três dígitos arábico-índicos, escritos como códigos para que qualquer editor os mostre bem:

```python
# practice/m09/validation-negative-cases/extension/test_other_digits.py
import pytest

from stockroom.rules import Product


def test_digits_of_another_alphabet_are_refused():
    sku = "CAB-\u0661\u0662\u0663"
    assert sku[4:].isdigit()
    with pytest.raises(ValueError, match="sku must look like ABC-123"):
        Product(sku, "USB cable", quantity=10, reorder_point=4)
```

A mudança pequena é `\d` no lugar de `[0-9]` no padrão. No Python, `\d` aceita os dígitos de qualquer sistema de escrita. A suíte da solução deixa passar essa mudança, e nenhum dos nove defeitos a mostra. Se ela merece um teste permanente depende de quem pode escrever um SKU. Para um formulário aberto a outras empresas, merece.

**3. O arquivo salvo.** `load` cria cada `Product` de novo, então a validação também vale ali. O erro, porém, é outro, porque a pessoa precisa corrigir um arquivo:

```python
# practice/m09/validation-negative-cases/extension/test_saved_file.py
import pytest

from stockroom.storage import load

PRODUCT = '[{"sku": "CAB-001", "name": "USB cable", "quantity": %s, "reorder_point": 4}]'


@pytest.fixture
def path(tmp_path):
    return tmp_path / "stock.json"


def test_a_saved_product_with_a_negative_quantity_is_refused(path):
    path.write_text(PRODUCT % "-1", encoding="utf-8")
    with pytest.raises(ValueError, match="stock.json is not a valid stock file"):
        load(path)


def test_the_same_file_with_a_valid_quantity_is_loaded(path):
    path.write_text(PRODUCT % "0", encoding="utf-8")
    assert load(path).get("CAB-001").quantity == 0
```

Um caso recusado e o seu vizinho aceito bastam. Eles provam que `load` usa a validação. As regras de cada campo já são testadas onde moram, e repetir a tabela inteira aqui faria duas suítes mudarem a cada regra.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Projeto](../README.pt-BR.md)
