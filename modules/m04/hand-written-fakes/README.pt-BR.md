# Fakes escritos à mão

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever um fake pequeno que se comporta como a dependência real para a regra testada

## Pré-requisitos

[Dependências como parâmetros](../dependencies-as-parameters/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um fake é uma versão pequena e funcional de uma dependência. Você o escreve quando o teste precisa de memória: o que uma chamada guarda, outra precisa encontrar.

O fake não precisa fazer tudo o que a dependência real faz. Ele precisa concordar com ela no que importa para a regra testada. Aqui a regra é "uma vez por dia para cada produto", então um histórico precisa distinguir duas coisas: o produto e o dia.

Se o fake for mais simples do que a regra, duas coisas ruins podem acontecer. Um programa correto falha, ou um defeito passa porque o fake não o enxerga.

## Exemplos

Este fake esquece o dia. `THURSDAY` e `FRIDAY` são duas datas seguidas:

```python
# from practice/m04/hand-written-fakes/example/test_simple_fake.py
class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return sku in self.sent

    def record(self, sku, day):
        self.sent.add(sku)


def ignore(subject, text):
    pass


def test_the_same_product_is_not_sent_twice_on_one_day():
    history = FakeHistory()
    assert notify(make_stock(), ignore, history, THURSDAY) == ["MOU-001"]
    assert notify(make_stock(), ignore, history, THURSDAY) == []


def test_the_product_is_sent_again_on_the_next_day():
    history = FakeHistory()
    assert notify(make_stock(), ignore, history, THURSDAY) == ["MOU-001"]
    assert notify(make_stock(), ignore, history, FRIDAY) == ["MOU-001"]
```

```bash
python -m pytest -q --tb=short practice/m04/hand-written-fakes/example
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m04/hand-written-fakes/example
.F                                                                       [100%]
=================================== FAILURES ===================================
________________ test_the_product_is_sent_again_on_the_next_day ________________
practice/m04/hand-written-fakes/example/test_simple_fake.py:40: in test_the_product_is_sent_again_on_the_next_day
    assert notify(make_stock(), ignore, history, FRIDAY) == ["MOU-001"]
E   AssertionError: assert [] == ['MOU-001']
E     
E     Right contains one more item: 'MOU-001'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED practice/m04/hand-written-fakes/example/test_simple_fake.py::test_the_product_is_sent_again_on_the_next_day
1 failed, 1 passed in 0.02s
```

`notify` está correta. Ela passou `FRIDAY` para `was_sent`, mas o fake o ignorou e respondeu que o produto já tinha sido enviado. Quando um teste com um fake falha, há dois suspeitos: o código e o fake.

## Erros comuns

Consertar o programa por causa de um fake errado: primeiro compare o fake com a dependência real. Copiar a regra para dentro do fake: se ele decidisse quando um alerta pode ser enviado, o teste estaria conferindo o fake. Deixar o fake crescer até precisar dos próprios testes: nesse ponto, use a dependência real, como o SQLite em um arquivo temporário.

## Segurança

Um fake que recebe dados reais também pode guardá-los. Preencha-o só com produtos e endereços inventados.

## Atividade guiada

Em `practice/m04/hand-written-fakes/start/test_history.py` está o mesmo `FakeHistory`, e só o teste do mesmo dia. Execute o verificador:

```bash
python practice/check.py m04/hand-written-fakes
```

O defeito que passa sem ser encontrado registra o dia como texto, enquanto `notify` pergunta com uma data. Em produção, o alerta seria repetido.

1. Acrescente o teste do dia seguinte e execute o verificador. O que ele diz, embora o programa esteja correto?
2. Corrija o fake para que ele lembre o produto e o dia juntos, e execute o verificador de novo.

Por que agora o teste do mesmo dia encontra o defeito? Compare com a [resposta](../answers/README.pt-BR.md#fakes-escritos-à-mão).

## Resumo

Um bom fake é pequeno, mas concorda com a dependência real em tudo o que a regra usa. O que o fake ignora, o teste não consegue ver.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Dependências como parâmetros](../dependencies-as-parameters/README.pt-BR.md) · [Próxima: Substituir valores com monkeypatch](../monkeypatch/README.pt-BR.md)
