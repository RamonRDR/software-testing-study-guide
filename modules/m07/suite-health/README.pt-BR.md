# Avaliar a saúde de uma suíte

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Avaliar uma suíte pelos defeitos que encontra, pelo custo e pela confiança que transmite

## Pré-requisitos

[Suítes lentas](../slow-suites/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

O número de testes não diz se uma suíte é boa, e a cobertura também não. Faça três perguntas e responda a cada uma com algo que você executou:

1. **Defeitos.** Quais erros ela encontra, e quais sobrevivem? Olhe os defeitos plantados e os reais que escaparam.
2. **Custo.** Quanto tempo ela leva? Quantos testes precisam mudar quando uma regra muda?
3. **Confiança.** Quando está vermelha, há um defeito? Quando está verde, a regra no nome de cada teste foi mesmo conferida? Os testes passam em qualquer ordem?

Não existe uma nota única que junte as três. Uma suíte pode ser rápida e não encontrar nada, ou encontrar tudo e ser tão lenta que ninguém a executa. As respostas devem terminar em uma decisão: o que reforçar, o que juntar, o que remover.

## Exemplos

Esta suíte de `Stock` tem cinco testes verdes:

```python
# from practice/m07/suite-health/start/test_stock.py
@pytest.fixture
def stock():
    time.sleep(0.05)  # Give the stock time to get ready.
    return Stock([
        Product("CAB-001", "USB cable", quantity=10, reorder_point=4),
        Product("MOU-001", "Mouse", quantity=3, reorder_point=5),
    ])


@pytest.mark.parametrize(("amount", "left"), [(2, 8), (3, 7), (4, 6)])
def test_remove_takes_units(stock, amount, left):
    stock.remove("CAB-001", amount)
    assert stock.get("CAB-001").quantity == left


def test_refused_order_changes_nothing(stock):
    with pytest.raises(InsufficientStock):
        stock.remove_all({"CAB-001": 1, "MOU-001": 4})


def test_to_restock(stock):
    assert "MOU-001" in stock.to_restock()
```

Meça o tempo e depois plante os defeitos:

```bash
python -m pytest -q --durations=3 practice/m07/suite-health/start
python practice/check.py m07/suite-health
```

## Resultados esperados

A saída de uma execução, com tempos que mudam em cada computador:

```text
.....                                                                    [100%]
============================= slowest 3 durations ==============================
0.05s setup    practice/m07/suite-health/start/test_stock.py::test_remove_takes_units[2-8]
0.05s setup    practice/m07/suite-health/start/test_stock.py::test_remove_takes_units[3-7]
0.05s setup    practice/m07/suite-health/start/test_stock.py::test_remove_takes_units[4-6]
5 passed in 0.27s
```

```text
$ python practice/check.py m07/suite-health
Tests that pass on the correct code: 5
caught  remove-ignores-amount: remove always takes one unit
MISSED  remove-all-changes-before-failing: a failed remove_all keeps the changes made before the error
MISSED  restock-always: every product needs restock
Planted defects caught: 1 of 3
```

As três respostas, com a evidência:

| Pergunta | Evidência | Leitura |
|---|---|---|
| Defeitos | 1 de 3 encontrado | Duas regras podem quebrar sem nenhum aviso |
| Custo | `setup` leva 0.05 s em cada teste | A fixture dorme à toa: um `Stock` está pronto assim que é criado |
| Confiança | `test_refused_order_changes_nothing` passa quando o pedido muda o estoque | O nome promete mais do que o teste confere |

O número cinco também engana. Três dos testes são o mesmo caso com outras quantidades, então encontram os mesmos defeitos.

## Erros comuns

Responder por opinião: "a suíte é boa" precisa de um comando e do resultado dele. Acrescentar testes para aumentar um número. Julgar quem a escreveu, e não a suíte: ela pode ter sido certa para uma regra antiga. Tentar consertar tudo de uma vez: comece pelo defeito que custaria mais caro.

## Segurança

Antes de remover um teste que parece inútil, descubra para qual defeito ele foi escrito, pelo nome ou pelo histórico do projeto. Só o remova depois de ver que os outros encontram esse defeito.

## Atividade guiada

Melhore a suíte em `practice/m07/suite-health/start` até que cada uma das três respostas fique melhor. Decida o que fazer com:

1. a pausa na fixture;
2. os três casos de `test_remove_takes_units`;
3. o teste cujo nome promete demais;
4. `test_to_restock`, que também passa se todo produto precisar de reposição.

```bash
python practice/check.py m07/suite-health
```

O verificador também executa esta suíte na ordem inversa. No fim, preencha a tabela de novo com a nova evidência e escreva uma frase para um colega: dá para confiar nesta suíte, e para quê? Compare com a [resposta](../answers/README.pt-BR.md#avaliar-a-saúde-de-uma-suíte).

## Resumo

Defeitos encontrados, custo e confiança, cada um com evidência, e depois uma decisão. O próximo módulo usa essas respostas para mudar código e testes com menos risco.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Suítes lentas](../slow-suites/README.pt-BR.md)
