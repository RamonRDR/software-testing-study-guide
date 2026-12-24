# Controlar tempo e aleatoriedade

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Tornar repetível um código que depende do relógio ou do acaso

## Pré-requisitos

[Onde aplicar o patch e autospec](../where-to-patch/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um código que usa o relógio ou o acaso dá um resultado diferente a cada execução. Restam ao teste duas opções ruins: conferir quase nada ou repetir o cálculo do código.

A saída é escolher a data e o número. `new_reference` permite isso, porque recebe os dois como parâmetros:

```python
# from stockroom/references.py
def new_reference(clock=date.today, rng=random):
    """Return a reference such as ORD-20270115-0427."""
    return f"ORD-{clock():%Y%m%d}-{rng.randrange(10_000):04}"
```

No uso normal, `clock` é `date.today` e `rng` é o módulo `random`. Em um teste, `clock` pode ser qualquer função que devolva uma data, e `rng` qualquer objeto com o método `randrange`.

`daily_alert` chama `date.today()` por conta própria, então ali você troca o nome `date` no módulo que o usa. Não é possível trocar só `date.today`: o Python não permite mudanças nesse tipo.

## Exemplos

O primeiro teste passa as duas dependências. No segundo, `clock` é um mock cujo `today` devolve sempre o mesmo dia:

```python
# from practice/m04/controlling-time/example/test_time.py
class FixedChoice:
    def __init__(self, number):
        self.number = number

    def randrange(self, stop):
        return self.number


def test_reference_joins_the_day_and_the_number():
    reference = new_reference(lambda: date(2026, 1, 1), FixedChoice(4271))
    assert reference == "ORD-20260101-4271"


def test_the_alert_is_recorded_on_the_day_of_the_clock(monkeypatch):
    clock = Mock()
    clock.today.return_value = date(2026, 1, 15)
    monkeypatch.setattr(alerts, "date", clock)
    monkeypatch.setattr(alerts, "send_mail", Mock())
    history = Mock()
    history.was_sent.return_value = False
    mouse = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
    alerts.daily_alert(Stock([mouse]), history)
    history.record.assert_called_once_with("MOU-001", date(2026, 1, 15))
```

```bash
python -m pytest -q practice/m04/controlling-time/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m04/controlling-time/example
..                                                                       [100%]
2 passed in 0.01s
```

Os dois testes dão o mesmo resultado hoje, à meia-noite ou daqui a cinco anos. Os valores esperados estão escritos por inteiro, então você pode conferi-los lendo.

## Erros comuns

Chamar `date.today()` no teste e de novo no código: se a meia-noite passar entre as duas chamadas, elas diferem. Montar o valor esperado com a fórmula do código: um erro na fórmula aparece dos dois lados. Depender só de `random.Random(7)`, um gerador que parte de um número escolhido: ele repete os resultados, mas quem lê o teste não sabe por que o número é 5305. Esperar com `time.sleep`: a suíte fica lenta e o resultado ainda depende do computador.

## Segurança

Um número de `random` pode ser adivinhado. Ele serve para a referência de um pedido, mas não para uma senha ou um código de acesso. Para isso, o Python tem o módulo `secrets`.

## Atividade guiada

Este teste aceita qualquer data e quaisquer quatro dígitos:

```python
# practice/m04/controlling-time/start/test_reference.py
import re

from stockroom.references import new_reference


def test_reference_has_a_date_and_four_digits():
    assert re.fullmatch(r"ORD-\d{8}-\d{4}", new_reference())
```

Execute o verificador algumas vezes:

```bash
python practice/check.py m04/controlling-time
```

`reference-drops-zeros` só aparece quando o número tem menos de quatro dígitos, o que acontece mais ou menos uma vez a cada dez execuções. O outro defeito coloca o dia antes do mês, e este teste nunca consegue vê-lo.

Escreva um teste com data e número fixos, usando a classe `FixedChoice` do exemplo. Escolha bem os valores: 1º de janeiro e 4271, como no exemplo, encontrariam os dois defeitos? Termine quando o verificador encontrar os dois todas as vezes, e compare com a [resposta](../answers/README.pt-BR.md#controlar-tempo-e-aleatoriedade).

## Resumo

Controle a data e o número, de preferência por parâmetros. Depois escolha os valores que mostram o defeito, em vez de esperar que eles apareçam por acaso.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Onde aplicar o patch e autospec](../where-to-patch/README.pt-BR.md) · [Próxima: Quando há mocks demais](../too-many-mocks/README.pt-BR.md)
