# Nomes que explicam o comportamento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Nomear testes pela regra e pelo resultado esperado, não pela função chamada

## Pré-requisitos

[Preparar, agir, verificar](../arrange-act-assert/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

O nome de um teste é a primeira coisa que você lê quando ele falha, muitas vezes antes do código. Um nome útil diz duas coisas: a situação e o resultado esperado.

`test_needs_restock` só repete o nome da função. Quando ele falha, você ainda precisa abrir o arquivo para saber qual regra quebrou. `test_product_at_the_reorder_point_needs_restock` ("produto no ponto de reposição precisa de reposição") já é a regra. Aqui nomes longos não são problema, porque ninguém precisa chamar essas funções.

Uma conferência rápida: leia o nome sem `test_`, como uma frase. Se ela pudesse ser falsa, o nome é bom. "Precisa de reposição 2" não pode ser verdadeiro nem falso.

O nome também precisa ser único no arquivo. Quando o Python encontra duas funções com o mesmo nome, a segunda substitui a primeira, e o pytest nunca vê a que foi substituída.

## Exemplos

Estes dois arquivos têm as mesmas conferências. Só os nomes mudam:

```python
# practice/m01/test-names/example/test_vague.py
from stockroom.rules import Product, needs_restock


def test_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True


def test_needs_restock_2():
    cable = Product("CAB-001", "USB cable", quantity=5, reorder_point=4)
    assert needs_restock(cable) is False
```

```python
# practice/m01/test-names/example/test_clear.py
from stockroom.rules import Product, needs_restock


def test_product_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True


def test_product_above_the_reorder_point_does_not_need_restock():
    cable = Product("CAB-001", "USB cable", quantity=5, reorder_point=4)
    assert needs_restock(cable) is False
```

Peça ao pytest a lista de testes:

```bash
python -m pytest -q --collect-only practice/m01/test-names/example
```

## Resultados esperados

```text
$ python -m pytest -q --collect-only practice/m01/test-names/example
practice/m01/test-names/example/test_clear.py::test_product_at_the_reorder_point_needs_restock
practice/m01/test-names/example/test_clear.py::test_product_above_the_reorder_point_does_not_need_restock
practice/m01/test-names/example/test_vague.py::test_needs_restock
practice/m01/test-names/example/test_vague.py::test_needs_restock_2

4 tests collected in 0.01s
```

Os nomes de `test_clear.py` podem ser lidos como uma lista de regras, sem abrir o arquivo. Os de `test_vague.py` dizem qual função é chamada, e o número 2 não diz o que muda entre os dois testes.

## Erros comuns

Numerar testes: `test_remove_2` esconde o motivo de o segundo teste existir. Copiar um teste e esquecer de trocar o nome: o primeiro desaparece sem aviso. Dar o nome pelo modo como o código funciona por dentro, como `test_uses_less_or_equal`: o nome fica errado quando o código muda, mesmo que a regra continue igual. Mudar o que um teste espera e deixar o nome antigo.

## Segurança

Os nomes aparecem em relatórios que outras pessoas podem ler. Não coloque neles nomes de clientes nem outros dados privados.

## Atividade guiada

Este arquivo tem duas conferências para `remove`, ambas corretas:

```python
# practice/m01/test-names/start/test_remove.py
from stockroom.rules import Product, remove


def test_remove():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0


def test_remove():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 3).quantity == 7
```

Veja quantos testes o pytest encontra e execute o verificador:

```bash
python -m pytest -q --collect-only practice/m01/test-names/start
python practice/check.py m01/test-names
```

Qual defeito não foi encontrado, e por quê, se o arquivo tem uma conferência para ele? Mude só os nomes em `practice/m01/test-names/start/test_remove.py`, para que cada um diga a situação e o resultado esperado. Compare com a [resposta](../answers/README.pt-BR.md#nomes-que-explicam-o-comportamento).

## Resumo

Dê ao teste o nome da regra e do resultado esperado, não o da função. Um nome repetido faz um teste desaparecer, então olhe o número de testes.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Preparar, agir, verificar](../arrange-act-assert/README.pt-BR.md) · [Próxima: Escolher quais testes executar](../selecting-tests/README.pt-BR.md)
