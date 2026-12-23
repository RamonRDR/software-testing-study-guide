# Seu primeiro teste

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever, executar e ler um teste que passa para uma regra de estoque

## Pré-requisitos

[O projeto Stockroom](../the-stockroom-project/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

No pytest, um teste é uma função. Três coisas fazem com que ele funcione:

- o nome do arquivo começa com `test_`, e assim o pytest encontra o arquivo;
- o nome da função começa com `test_`, e assim o pytest encontra a função;
- a linha com `assert` afirma o que precisa ser verdade. Se for falso, o teste falha.

Um bom primeiro teste tem uma regra, entradas que você calcula de cabeça e um nome que diz qual é a regra.

## Exemplos

A regra: receber soma unidades. Um produto com 10 unidades que recebe 5 precisa ficar com 15.

```python
# practice/m00/first-test/example/test_receive.py
from stockroom.rules import Product, receive


def test_receive_adds_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(cable, 5).quantity == 15
```

Leia de cima para baixo. O import traz o código que será testado. A primeira linha da função prepara um produto. A segunda chama a regra e compara o resultado com 15, um número que veio da regra, e não da execução do código.

```bash
python -m pytest -q practice/m00/first-test/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m00/first-test/example
.                                                                        [100%]
1 passed in 0.01s
```

Cada ponto é um teste que passou. A opção `-q` encurta a saída, e o caminho diz ao pytest onde procurar. A última linha é a primeira que você deve ler: quantos passaram, quantos falharam.

## Erros comuns

"no tests ran": o arquivo ou a função não começa com `test_`. Escrever `receive(cable, 5).quantity == 15` sem `assert`: a comparação é calculada e descartada, então o teste sempre passa. Usar `print` e olhar a tela: aí a conferência depende de você, não do teste.

## Segurança

Escreva os seus testes na pasta `start` de cada exercício. O verificador trabalha em uma cópia temporária, então não muda os seus arquivos.

## Atividade guiada

Abra `practice/m00/first-test/start/test_remove.py` e escreva um teste para a regra de que retirar tira unidades:

```python
# practice/m00/first-test/start/test_remove.py
from stockroom.rules import Product, remove

# Write one test here: removing 3 units from a product with 10 leaves 7.
```

Execute o seu teste e depois o verificador:

```bash
python -m pytest -q practice/m00/first-test/start
python practice/check.py m00/first-test
```

Primeiro o verificador executa o seu teste no código correto, onde ele precisa passar. Depois planta defeitos conhecidos em uma cópia de `rules.py`, um de cada vez, e o seu teste precisa falhar com cada um. Um dos defeitos sempre tira uma única unidade: qual quantidade o esconderia? Compare com a [resposta](../answers/README.pt-BR.md#seu-primeiro-teste).

## Resumo

Um arquivo e uma função que começam com `test_`, uma regra, um `assert` com um resultado que você mesmo calculou. Isso já é um teste de verdade.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: O projeto Stockroom](../the-stockroom-project/README.pt-BR.md) · [Próxima: Ver um teste falhar](../watching-a-test-fail/README.pt-BR.md)
