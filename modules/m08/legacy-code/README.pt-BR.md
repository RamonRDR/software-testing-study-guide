# Testar código legado

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Registrar o comportamento atual com testes de caracterização antes de mudar código sem testes

## Pré-requisitos

[Refatorar com testes](../refactoring-with-tests/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Código legado é código que as pessoas usam e que não tem testes para protegê-lo. Muitas vezes ninguém lembra por que ele faz o que faz. Para mudá-lo com segurança você precisa de testes, mas não há uma regra escrita de onde tirar o resultado esperado.

Nessa situação, pergunte ao código. Um teste de caracterização registra o que o código faz hoje, certo ou errado:

1. Chame o código com uma entrada que interessa a você e compare o resultado com algo claramente errado, como `"?"`.
2. Execute o teste. A falha mostra o resultado real.
3. Copie esse resultado para o teste e dê a ele um nome que descreva o que você viu.

É o contrário do conselho de sempre, que é tirar o resultado esperado da regra. O objetivo também é outro. O teste não diz que o resultado está certo. Ele avisa quando uma mudança o altera.

Escolha as entradas lendo o código. Cada `if` e cada parâmetro é uma pergunta.

## Exemplos

Na aula anterior, protegemos só as marcas das etiquetas de prateleira antes de mudar `label`. O que ela faz com um nome de mais de 20 caracteres? Pergunte:

```python
# practice/m08/legacy-code/example/test_1_question.py
from stockroom.labels import label
from stockroom.rules import Product


def test_what_happens_to_a_long_name():
    keyboard = Product("KEY-001", "Mechanical keyboard full size", quantity=10, reorder_point=2)
    assert label(keyboard) == "?"
```

Depois de ler a resposta, o teste vira um registro:

```python
# from practice/m08/legacy-code/example/test_2_record.py
def test_a_long_name_is_cut_and_ends_with_a_period():
    keyboard = Product("KEY-001", "Mechanical keyboard full size", quantity=10, reorder_point=2)
    assert label(keyboard) == "001 MECHANICAL KEYBOARD."
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m08/legacy-code/example/test_1_question.py
F                                                                        [100%]
=================================== FAILURES ===================================
_______________________ test_what_happens_to_a_long_name _______________________
practice/m08/legacy-code/example/test_1_question.py:8: in test_what_happens_to_a_long_name
    assert label(keyboard) == "?"
E   AssertionError: assert '001 MECHANICAL KEYBOARD.' == '?'
E     
E     - ?
E     + 001 MECHANICAL KEYBOARD.
=========================== short test summary info ============================
FAILED practice/m08/legacy-code/example/test_1_question.py::test_what_happens_to_a_long_name
1 failed in 0.02s
```

O produto é um "Mechanical keyboard full size", e a etiqueta diz `MECHANICAL KEYBOARD.`, com um ponto no fim. O nome foi cortado, mas parece completo. É um defeito? Você ainda não sabe. Alguém pode ter uma impressora que só aceita 20 caracteres. Registre, pergunte a quem usa as etiquetas e mude depois, se todos concordarem.

```text
$ python -m pytest -q practice/m08/legacy-code/example/test_2_record.py
.                                                                        [100%]
1 passed in 0.01s
```

Se alguém mudar o corte sem perceber, este teste falha e mostra o texto antigo e o novo.

## Erros comuns

Corrigir um resultado estranho ao mesmo tempo em que o registra: aí nenhum teste mostra o que mudou para quem usa. Escrever o resultado que você acha certo, em vez do real. Registrar centenas de saídas sem olhar para elas: ninguém vai saber quais importam. Chamar o teste de `test_label_3`: o nome precisa dizer o que o código faz.

## Segurança

Antes de chamar um código desconhecido, leia-o e procure no que ele mexe: arquivos, banco de dados, mensagens. Substitua essas partes ou use uma pasta temporária. Uma pergunta ao código não pode enviar um e-mail de verdade.

## Atividade guiada

Registre o comportamento de `label` antes que alguém a mude. Esta suíte tem só um teste:

```python
# practice/m08/legacy-code/start/test_label_today.py
from stockroom.labels import label
from stockroom.rules import Product


def product(name="USB cable", quantity=10):
    return Product("CAB-001", name, quantity=quantity, reorder_point=4)


def test_shelf_label():
    assert label(product()) == "001 USB CABLE"
```

```bash
python practice/check.py m08/legacy-code
```

Pergunte ao código sobre estes pontos, um por um, e transforme cada resposta em um teste:

1. Um nome com exatamente tantos caracteres quanto a largura `w`. Você pode escolher um `w` pequeno em vez de um nome longo.
2. Uma etiqueta de caixa, com `f=1`. Ela mostra que o produto está com estoque baixo?
3. Espaços antes e depois do nome.

O projeto tem os próprios testes em `tests/test_labels.py`. Não os abra ainda. Quando os seus testes encontrarem todos os defeitos do verificador, compare-os com os do projeto: o que eles registram que os seus não registram? Depois veja a [resposta](../answers/README.pt-BR.md#testar-código-legado).

## Resumo

Quando não há regra escrita, pergunte ao código e registre a resposta. Primeiro proteja o que ele faz hoje, depois decida o que precisa mudar.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Refatorar com testes](../refactoring-with-tests/README.pt-BR.md) · [Próxima: Uma estratégia de testes por risco](../risk-based-strategy/README.pt-BR.md)
