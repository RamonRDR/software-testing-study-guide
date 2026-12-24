# Invariantes e raciocínio por propriedades

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Enunciar uma propriedade válida para toda entrada aceita e verificá-la em muitos casos

## Pré-requisitos

[Estado depois de uma falha](../state-after-failure/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Até aqui, cada caso tinha o seu próprio resultado esperado. Há outro caminho: enunciar algo que é verdade para toda entrada válida e verificar isso em muitas delas. Essa afirmação é uma propriedade. Quando ela diz que algo não muda, também se chama invariante.

Três perguntas ajudam a encontrar uma:

- **O que se conserva?** Retirar unidades de vários produtos diminui o total exatamente nessas unidades.
- **O que desfaz?** Receber unidades e depois retirar as mesmas unidades devolve o mesmo produto.
- **O que nunca pode acontecer?** A quantidade nunca fica abaixo de zero.

Uma propriedade não precisa de uma lista de resultados, então um laço pode experimentar centenas de entradas, inclusive as que você não teria escolhido.

## Exemplos

O total do estoque depois de `remove_all`, para cada par válido de quantidades a partir de 10 cabos e 3 mouses:

```python
# practice/m02/invariants-and-properties/example/test_total.py
from stockroom.rules import Product
from stockroom.stock import Stock


def total(stock):
    return sum(product.quantity for product in stock.products())


def test_remove_all_lowers_the_total_by_the_units_taken():
    for cables in range(1, 11):
        for mice in range(1, 4):
            stock = Stock([
                Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
                Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
            ])
            stock.remove_all({"CAB-001": cables, "MOU-001": mice})
            assert total(stock) == 13 - (cables + mice), f"{cables} cables, {mice} mice"
```

Os laços experimentam 10 × 3 = 30 pares, sempre os mesmos, então uma falha pode ser repetida. A aula "Testes parametrizados" desaconselhou um laço porque ele para na primeira falha. Aqui todas as entradas verificam a mesma afirmação, e o primeiro par que a quebra já basta. O texto depois da vírgula no `assert` aparece quando ele falha e diz qual foi o par.

Existem ferramentas que escolhem as entradas por você. Hypothesis é uma delas; é opcional e não está instalada neste guia.

## Resultados esperados

```text
$ python -m pytest -q practice/m02/invariants-and-properties/example
.                                                                        [100%]
1 passed in 0.01s
```

Um teste, 30 casos. Mas uma propriedade é mais fraca do que um exemplo em um ponto: algumas respostas erradas também a satisfazem. Se o código trocasse os dois produtos ao guardar, com os cabos restantes gravados como mouses e os mouses restantes como cabos, o total continuaria certo. Por isso, as propriedades se somam aos exemplos e não os substituem.

## Erros comuns

Repetir no teste a conta do código: aí o mesmo erro fica dos dois lados. Um laço sem valores, como `range(1, 1)`: nada é verificado, e o teste passa. Entradas aleatórias sem uma semente fixa, o número de onde o gerador parte: a falha some na próxima execução. Incluir entradas que a regra recusa: uma propriedade fala das válidas.

## Segurança

Muitos casos levam tempo. Mantenha os intervalos pequenos o bastante para a suíte continuar rápida, e nunca execute um laço assim contra um serviço real.

## Atividade guiada

A ida e volta: receber unidades e depois retirar as mesmas unidades devolve o mesmo produto. A pasta start verifica isso com uma única entrada:

```python
# practice/m02/invariants-and-properties/start/test_round_trip.py
from stockroom.rules import Product, receive, remove


def test_receive_then_remove_gives_the_same_product():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(receive(cable, 1), 1) == cable
```

Ela não encontra os três defeitos plantados. Em `practice/m02/invariants-and-properties/start/test_round_trip.py`, verifique a propriedade para muitos estoques iniciais (`quantity`) e muitas quantidades recebidas (`amount`). Antes de escolher os intervalos, responda: qual é o menor estoque inicial válido? E a menor quantidade recebida válida? Depois execute:

```bash
python practice/check.py m02/invariants-and-properties
```

Um dos defeitos aparece com um único estoque inicial. Qual? E qual defeito a ida e volta nunca veria, por mais casos que você experimente? Compare com a [resposta](../answers/README.pt-BR.md#invariantes-e-raciocínio-por-propriedades).

## Resumo

Uma propriedade diz o que é verdade para toda entrada válida. Verifique-a em muitos casos fixos, a partir dos menores, e mantenha ao lado alguns exemplos com resultados exatos.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Estado depois de uma falha](../state-after-failure/README.pt-BR.md)
