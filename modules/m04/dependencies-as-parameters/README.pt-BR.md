# Dependências como parâmetros

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Receber uma dependência por parâmetro para o teste trocá-la sem patch

## Pré-requisitos

[Tipos de dublês](../kinds-of-doubles/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Uma dependência é algo de que uma função precisa para trabalhar: um servidor de e-mail, uma lista de preços, um relógio. Quando a função a procura sozinha, o teste não tem um jeito fácil de trocá-la. Compare `notify` com a função que a chama:

```python
# from stockroom/alerts.py
def daily_alert(stock, history):
    """Notify the buyer named in STOCKROOM_BUYER by e-mail."""
    buyer = os.environ.get("STOCKROOM_BUYER", "buyer@example.com")

    def send(subject, text):
        send_mail(buyer, subject, text)

    return notify(stock, send, history, date.today())
```

`daily_alert` encontra por conta própria o comprador, a função de e-mail e a data. `notify` recebe tudo, então basta o teste passar outra coisa. Isso se chama injeção de dependência, e em Python não exige nenhuma biblioteca: uma função é um valor e pode ser um argumento, como um número.

As decisões ficam na função que recebe. A que procura se torna curta e tem pouco a testar.

## Exemplos

`restock_cost` precisa de um preço, mas não se importa com a origem dele:

```python
# practice/m04/dependencies-as-parameters/example/test_cost.py
from stockroom.rules import Product

PRICES = {"CAB-001": 3, "MOU-001": 12}


def restock_cost(product, amount, price_of):
    """Return what amount units cost. price_of receives the SKU."""
    return amount * price_of(product.sku)


def test_cost_multiplies_the_price_by_the_amount():
    mouse = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)
    assert restock_cost(mouse, 10, PRICES.get) == 120
```

Em produção, `price_of` poderia consultar um serviço. Aqui é o método `get` de um dicionário, passado sem parênteses: `PRICES.get` é a própria função, enquanto `PRICES.get("MOU-001")` já seria o número.

```bash
python -m pytest -q practice/m04/dependencies-as-parameters/example
```

## Resultados esperados

```text
$ python -m pytest -q practice/m04/dependencies-as-parameters/example
.                                                                        [100%]
1 passed in 0.01s
```

10 unidades a 12 cada custam 120. O teste controla o preço porque a função o pede como parâmetro.

## Erros comuns

"TypeError: 'int' object is not callable": você passou o resultado de uma função, e não a função. Passar uma dependência que ninguém troca: uma regra pura como `needs_restock` pode ser chamada diretamente. Criar um parâmetro como `testing=True`: assim o teste percorre um caminho diferente do real. Troque a dependência e mantenha o caminho igual.

## Segurança

A injeção torna os acidentes mais difíceis, porque o teste decide o que é chamado. Um valor padrão diminui essa proteção: se um parâmetro `send` tivesse como padrão a função real de e-mail, um teste que o esquecesse tentaria enviar uma mensagem.

## Atividade guiada

A pasta `practice/m04/dependencies-as-parameters/start` tem um teste de `notify`, com um dia em `DAY` e um estoque com 3 mouses, abaixo do ponto de reposição:

```python
# from practice/m04/dependencies-as-parameters/start/test_alerts.py
class FakeHistory:
    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return sku in self.sent

    def record(self, sku, day):
        self.sent.add(sku)


def test_the_message_lists_the_product():
    messages = []

    def send(subject, text):
        messages.append((subject, text))

    assert notify(make_stock(), send, FakeHistory(), DAY) == ["MOU-001"]
    assert messages == [("Products to restock: 1", "MOU-001")]
```

Ele só confere uma mensagem que chega. Execute o verificador para ver o defeito que passa sem ser encontrado:

```bash
python practice/check.py m04/dependencies-as-parameters
```

É difícil encontrar um servidor real que falhe quando você pede, mas aqui `send` é um parâmetro. Acrescente um segundo teste. Chame `notify` com um `send` que gera `ConnectionRefusedError("server is down")` e depois de novo, no mesmo dia e com o mesmo histórico, com um `send` que funciona. O que cada chamada deve devolver? `ConnectionRefusedError` é um tipo de `OSError`, então `notify` o trata. Execute o verificador de novo e compare com a [resposta](../answers/README.pt-BR.md#dependências-como-parâmetros).

## Resumo

Receba como parâmetro o que vem de fora. O teste passa algo simples no lugar e pode até escolher quando aquilo falha.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Tipos de dublês](../kinds-of-doubles/README.pt-BR.md) · [Próxima: Fakes escritos à mão](../hand-written-fakes/README.pt-BR.md)
