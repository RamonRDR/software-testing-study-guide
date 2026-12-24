# O ciclo diário de testes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar um ciclo curto de executar, ler e corrigir enquanto altera o código

## Pré-requisitos

[Arquivos de teste e estrutura do projeto](../test-layout/README.pt-BR.md), com o ambiente ativo, o terminal na pasta `stockroom` e nenhuma mudança sua em `stockroom/rules.py`.

## Conceitos

Testes ajudam mais quando são executados com frequência. O ciclo diário é curto:

1. Faça uma mudança pequena.
2. Execute os testes mais próximos dela.
3. Leia a primeira falha e decida qual lado está errado.
4. Corrija e execute de novo os testes que falharam.
5. Quando passarem, execute a suíte inteira e só então faça o commit.

O tamanho do passo importa mais do que a velocidade. Se dez linhas mudaram e um teste falhou, a causa está em dez linhas. Se mudaram duzentas, você vai ter que procurar.

Três opções mantêm o ciclo rápido: `-x` para na primeira falha, `--lf` executa só os testes que falharam da última vez, e `--tb=short` encurta cada falha.

## Exemplos

Neste arquivo uma expectativa está errada de propósito, para você ver o ciclo:

```python
# practice/m00/daily-test-loop/example/test_loop.py
from stockroom.rules import Product, needs_restock, receive, remove


def make_cable():
    return Product("CAB-001", "USB cable", quantity=10, reorder_point=4)


def test_receive_adds_units():
    assert receive(make_cable(), 5).quantity == 15


def test_remove_takes_units():
    # Wrong on purpose: the lesson uses this failure.
    assert remove(make_cable(), 3).quantity == 8


def test_full_stock_does_not_need_restock():
    assert needs_restock(make_cable()) is False
```

Execute o arquivo, depois só o que falhou, e termine com a suíte inteira:

```bash
python -m pytest -q --tb=short practice/m00/daily-test-loop/example
python -m pytest -q --tb=short --lf practice/m00/daily-test-loop/example
python -m pytest -q
```

## Resultados esperados

O primeiro comando executa três testes, e um falha:

```text
$ python -m pytest -q --tb=short practice/m00/daily-test-loop/example
.F.                                                                      [100%]
=================================== FAILURES ===================================
___________________________ test_remove_takes_units ____________________________
practice/m00/daily-test-loop/example/test_loop.py:15: in test_remove_takes_units
    assert remove(make_cable(), 3).quantity == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4).quantity
E    +    where Product(sku='CAB-001', name='USB cable', quantity=7, reorder_point=4) = remove(Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4), 3)
E    +      where Product(sku='CAB-001', name='USB cable', quantity=10, reorder_point=4) = make_cable()
=========================== short test summary info ============================
FAILED practice/m00/daily-test-loop/example/test_loop.py::test_remove_takes_units
1 failed, 2 passed in 0.02s
```

O segundo repete a mesma falha e termina com "1 failed": os dois testes que passaram ficaram de fora. O terceiro executa a suíte do projeto, que não inclui esta pasta, e todos os testes dela passam.

## Erros comuns

Terminar com `--lf`: a correção pode ter quebrado outro teste, então a última execução é sempre a suíte inteira. Corrigir várias falhas de uma vez: comece pela primeira, porque as outras costumam ter a mesma causa. Fazer uma mudança grande e só executar os testes no fim do dia.

## Segurança

O `--lf` guarda as anotações dele na pasta `.pytest_cache`, que o Git ignora e que você pode apagar. Faça um commit antes de um experimento: assim, voltar atrás é um comando só.

## Atividade guiada

Percorra o ciclo com uma mudança real. Em `stockroom/rules.py`, dentro de `remove`, troque `if amount > product.quantity:` por `if amount >= product.quantity:`. Antes de executar, anote qual teste você acha que vai falhar. Depois execute:

```bash
python -m pytest -q -x --tb=short tests/test_rules.py
```

Leia a falha e diga em uma frase qual regra foi quebrada. Depois desfaça a mudança, salve o arquivo e execute:

```bash
python -m pytest -q --lf
python -m pytest -q
git diff stockroom/rules.py
```

No fim, `git diff stockroom/rules.py` não deve mostrar nada. Compare com a [resposta](../answers/README.pt-BR.md#o-ciclo-diário-de-testes).

## Resumo

Mudança pequena, testes mais próximos, primeira falha, correção, suíte inteira, commit. O próximo módulo aprofunda como escrever e ler cada teste.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Arquivos de teste e estrutura do projeto](../test-layout/README.pt-BR.md)
