# Desafios: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Junior

### 1. A lista de reposição

O teste tem um produto para cada situação: acima do ponto de reposição, exatamente nele, abaixo dele e sem nenhuma unidade. Um produto vazio está abaixo do ponto de reposição como qualquer outro, mas o código muitas vezes trata o 0 de um jeito especial, então ele merece um lugar próprio.

A comparação com a lista inteira faz o resto. Ela falha se a ordem mudar, se faltar um produto e se a lista tiver nomes no lugar dos SKUs. Uma comparação do tamanho, como no teste inicial, ou de um conjunto deixaria passar parte disso. Os produtos são adicionados fora de ordem de propósito: com produtos já em ordem, o teste não veria que nada os ordena.

O segundo teste diz o que acontece quando não há nada para comprar. Os dois usam `Stock`, então não provam nada sobre `SqliteStock`, que tem seu próprio código para esta lista.

```python
# practice/m11/restock-list/solution/test_restock_list.py
from stockroom.rules import Product
from stockroom.stock import Stock


def make_product(sku, quantity):
    """Return a product with reorder point 5. Its name does not matter here."""
    return Product(sku, f"Product {sku}", quantity=quantity, reorder_point=5)


def test_low_and_empty_products_come_in_sku_order():
    stock = Stock([
        make_product("PEN-001", quantity=0),
        make_product("CAB-001", quantity=6),
        make_product("MOU-001", quantity=5),
        make_product("HUB-001", quantity=1),
    ])
    assert stock.to_restock() == ["HUB-001", "MOU-001", "PEN-001"]


def test_nothing_low_gives_an_empty_list():
    stock = Stock([make_product("CAB-001", quantity=6)])
    assert stock.to_restock() == []
```

**Aula:** [Fábricas de dados](../../modules/m03/data-factories/README.pt-BR.md), [Comparar números e coleções](../../modules/m01/comparing-values/README.pt-BR.md), [Partições de equivalência](../../modules/m02/equivalence-partitions/README.pt-BR.md)

### 2. O texto de uma etiqueta

Dois tipos de etiqueta e três estados do estoque dão seis linhas, e cada linha é um caso da parametrização.

O produto vazio na prateleira mostra por que a ordem das condições importa: 0 unidades também está abaixo do ponto de reposição, então duas regras parecem valer, e o texto diz qual delas vence. O produto exatamente no ponto de reposição tem 4 unidades porque é ali que um asterisco pode sumir por uma unidade. As três linhas da caixa parecem repetidas, mas são elas que percebem uma etiqueta de caixa que perde as unidades quando o estoque está baixo ou vazio.

A tabela está completa para essas duas condições e para este nome. Ela não diz nada sobre nomes longos, que a função corta, nem sobre espaços em volta do nome.

```python
# practice/m11/label-table/solution/test_label_table.py
import pytest

from stockroom.labels import label
from stockroom.rules import Product


def make_label(quantity, box):
    """Return the label of a cable with reorder point 4."""
    cable = Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)
    return label(cable, f=1 if box else 0)


@pytest.mark.parametrize(("quantity", "box", "text"), [
    pytest.param(0, False, "001 OUT USB CABLE", id="shelf, empty"),
    pytest.param(4, False, "001 * USB CABLE", id="shelf, at the reorder point"),
    pytest.param(5, False, "001 USB CABLE", id="shelf, enough"),
    pytest.param(0, True, "001 USB CABLE x0", id="box, empty"),
    pytest.param(4, True, "001 USB CABLE x4", id="box, at the reorder point"),
    pytest.param(5, True, "001 USB CABLE x5", id="box, enough"),
])
def test_label(quantity, box, text):
    assert make_label(quantity, box) == text
```

**Aula:** [Tabelas de decisão](../../modules/m02/decision-tables/README.pt-BR.md), [Testes parametrizados](../../modules/m02/parametrization/README.pt-BR.md)

### 3. Pedidos que não fazem sentido

Uma meta de 4, igual ao ponto de reposição, é o primeiro valor que precisa ser recusado. Uma meta de 1 também é recusada, mas também seria recusada por uma regra errada que aceita 4. O par 4 e 5 fixa o limite pelos dois lados.

Uma caixa de 0 unidades mostra por que o tipo e a mensagem importam. Sem a verificação, a divisão também pararia o programa, mas com `ZeroDivisionError`, que não diz nada à pessoa sobre a caixa. `match` garante que a recusa vem da regra certa: aqui a meta de 20 é válida, então só a caixa pode ser o motivo.

A meta como texto poderia ser convertida em 20 por um código que tenta ajudar. A regra diz que ela é recusada, e o teste guarda essa decisão. O teste de texto cobre só a meta: o mesmo erro na caixa passaria. Os números negativos também não têm teste, porque estão no mesmo grupo do 0.

```python
# practice/m11/impossible-orders/solution/test_impossible_orders.py
import pytest

from stockroom.purchasing import boxes_to_order
from stockroom.rules import Product


@pytest.fixture
def cable():
    return Product("CAB-001", "USB cable", quantity=2, reorder_point=4)


def test_target_equal_to_the_reorder_point_is_refused(cable):
    with pytest.raises(ValueError, match="target must be above the reorder point"):
        boxes_to_order(cable, target=4, box=10)


def test_target_one_above_the_reorder_point_is_accepted(cable):
    assert boxes_to_order(cable, target=5, box=10) == 1


def test_box_without_units_is_refused(cable):
    with pytest.raises(ValueError, match="box must be at least 1"):
        boxes_to_order(cable, target=20, box=0)


def test_box_with_one_unit_is_accepted(cable):
    assert boxes_to_order(cable, target=20, box=1) == 18


def test_target_as_text_is_refused(cable):
    with pytest.raises(TypeError, match="target must be a whole number"):
        boxes_to_order(cable, target="20", box=10)
```

**Aula:** [Entradas inválidas e casos negativos](../../modules/m02/negative-cases/README.pt-BR.md), [Valores-limite](../../modules/m02/boundary-values/README.pt-BR.md), [Testar exceções](../../modules/m01/testing-exceptions/README.pt-BR.md)

### 4. Arquivos que não podem ser carregados

Os três arquivos estragados param em três passos diferentes, então são três tipos de entrada, e não três exemplos de um só.

`{}` é um JSON válido, mas não é uma lista. Um `load` que esquece essa verificação percorre um objeto sem elementos e devolve um estoque vazio, sem nenhum erro. Este é o pior resultado: a loja abre sem produtos e ninguém sabe por quê. O produto que só tem um SKU falha com `TypeError` dentro de `load`. A regra promete `ValueError`, então quem chama esperando um pararia com o outro. O nome do arquivo está em `match`, e não é o nome usado nos exemplos da documentação, então só pode vir do caminho.

O último teste protege o outro lado: uma regra que recusa demais fecharia a loja no primeiro dia. A suíte não testa um SKU repetido, uma quantidade negativa nem um arquivo que não existe.

```python
# practice/m11/broken-stock-files/solution/test_broken_files.py
import pytest

from stockroom.storage import load


@pytest.mark.parametrize("text", [
    pytest.param("not json", id="not json"),
    pytest.param("{}", id="not a list"),
    pytest.param('[{"sku": "CAB-001"}]', id="missing fields"),
])
def test_broken_file_is_refused_with_its_name(tmp_path, text):
    path = tmp_path / "monday.json"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ValueError, match="monday.json is not a valid stock file"):
        load(path)


def test_empty_list_is_a_valid_file(tmp_path):
    path = tmp_path / "monday.json"
    path.write_text("[]", encoding="utf-8")
    assert load(path).products() == []
```

**Aula:** [Arquivos temporários com tmp_path](../../modules/m03/tmp-path/README.pt-BR.md), [Testar exceções](../../modules/m01/testing-exceptions/README.pt-BR.md), [Testes parametrizados](../../modules/m02/parametrization/README.pt-BR.md)

## Mid-level

### 5. O que a API responde

Um status 200 diz que a requisição foi aceita, não que a resposta está certa. A comparação do corpo inteiro percebe uma quantidade de antes da retirada, e também perceberia um campo que muda de nome, o que quebra o outro programa do mesmo jeito.

O SKU desconhecido tem um status documentado e um motivo. Se a aplicação deixar de tratar esse caso, o erro sai da aplicação e o cliente de teste o gera dentro do teste, onde um servidor real responderia 500. O terceiro teste precisa das duas partes. O status mostra que o texto foi recusado, e a segunda requisição mostra que nada saiu do estoque.

A suíte não diz nada sobre dois programas que retiram ao mesmo tempo, nem sobre o que acontece na rede. As outras rotas e a recusa acima do estoque precisariam de testes próprios.

```python
# practice/m11/api-answers/solution/test_answers.py
import pytest
from fastapi.testclient import TestClient

from stockroom.api import create_app
from stockroom.rules import Product
from stockroom.stock import Stock


@pytest.fixture
def client():
    stock = Stock([Product("CAB-001", "USB cable", quantity=10, reorder_point=4)])
    return TestClient(create_app(stock))


def test_removal_answers_with_the_new_quantity(client):
    response = client.post("/products/CAB-001/removals", json={"amount": 3})
    assert response.status_code == 200
    assert response.json() == {
        "sku": "CAB-001", "name": "USB cable", "quantity": 7, "reorder_point": 4}


def test_unknown_product_is_not_found(client):
    response = client.get("/products/KEY-001")
    assert response.status_code == 404
    assert response.json() == {"detail": "KEY-001 is not in the stock"}


def test_amount_as_text_is_refused_and_changes_nothing(client):
    response = client.post("/products/CAB-001/removals", json={"amount": "3"})
    assert response.status_code == 422
    assert client.get("/products/CAB-001").json()["quantity"] == 10
```

**Aula:** [Testar uma API pequena](../../modules/m05/api-tests/README.pt-BR.md), [Estado depois de uma falha](../../modules/m02/state-after-failure/README.pt-BR.md)

### 6. A segunda importação

A retirada entre as duas importações é o passo importante. Sem ela, a loja e o arquivo têm 10 cabos, e uma segunda importação que sobrescreve o produto deixaria o mesmo número. Com 7 na loja e 10 no arquivo, a lista mostra qual dos dois ficou.

A ordem das linhas também é escolhida. O mouse vem depois do cabo que existe, então uma importação que para na primeira recusa o perde. O total é 1 enquanto o arquivo tem 2 produtos, então as duas maneiras de contar dão números diferentes.

Um só teste tem várias verificações, e aqui isso está certo: elas descrevem um único acontecimento, como a pessoa o vê. Ele passa por `main` porque a regra junta o arquivo, o banco e a saída. A suíte não cobre um arquivo com linhas erradas na mesma importação, nem um banco que outro programa está usando.

```python
# practice/m11/second-import/solution/test_second_import.py
import pytest

from stockroom.cli import main

HEADER = "sku,name,quantity,reorder_point\n"


@pytest.fixture
def run(tmp_path, capsys):
    """Run a command on one database. Return the code, the output and the errors."""
    def run(*arguments):
        code = main(["--db", str(tmp_path / "stock.db"), *arguments])
        return code, *capsys.readouterr()
    return run


@pytest.fixture
def import_rows(run, tmp_path):
    """Import a CSV file with these rows."""
    def import_rows(*rows):
        path = tmp_path / "delivery.csv"
        path.write_text(HEADER + "\n".join(rows) + "\n", encoding="utf-8")
        return run("import", str(path))
    return import_rows


def test_second_import_adds_only_what_is_new(import_rows, run):
    import_rows("CAB-001,USB cable,10,4")
    run("remove", "CAB-001", "3")
    code, output, errors = import_rows("CAB-001,USB cable,10,4", "MOU-001,Mouse,9,5")
    assert (code, output) == (1, "1 products added\n")
    assert errors == "CAB-001 is already in the stock\n"
    assert run("list")[1] == "CAB-001      7  USB cable\nMOU-001      9  Mouse\n"
```

**Aula:** [Testar uma linha de comando](../../modules/m05/command-line-tests/README.pt-BR.md), [Arquivos e importação de CSV](../../modules/m05/files-and-csv/README.pt-BR.md), [Escolher o nível do teste](../../modules/m05/choosing-the-level/README.pt-BR.md)

### 7. E-mail sem servidor

O dublê fica no lugar de `smtplib.SMTP`, como `mail.py` o encontra. Tudo antes desse ponto é real: a configuração, a mensagem e a chamada. É isso que dá valor ao teste.

O fake guarda o nome do servidor, então um nome fixo no código é percebido: o teste usa `mail.example.com`, que não é um padrão comum. O tempo limite é comparado com `None`, e não com 10. A regra é que exista um limite, e uma mudança de 10 para 15 segundos não deveria deixar o teste vermelho. O assunto e o texto são diferentes de propósito: com o mesmo texto nos dois, uma troca seria invisível.

Um mock com `autospec` também seria uma boa resposta. O fake é mais longo, e as falhas dele são mais fáceis de ler. Nenhum dos dois prova que um servidor real aceita a mensagem, pede uma senha ou está acessível. Para isso é preciso um teste em um ambiente com um servidor real, executado à parte.

```python
# practice/m11/mail-without-server/solution/test_mail.py
import pytest

from stockroom import mail


class FakeServer:
    """Take the place of smtplib.SMTP and keep what it receives."""

    def __init__(self, host, timeout=None):
        self.host, self.timeout, self.messages = host, timeout, []

    def __enter__(self):
        return self

    def __exit__(self, *error):
        return False

    def send_message(self, message):
        self.messages.append(message)


@pytest.fixture
def servers(monkeypatch):
    """Return the list of the servers that the code opens."""
    opened = []

    def open_server(*arguments, **options):
        opened.append(FakeServer(*arguments, **options))
        return opened[-1]

    monkeypatch.setattr(mail.smtplib, "SMTP", open_server)
    monkeypatch.setenv("STOCKROOM_MAIL_HOST", "mail.example.com")
    return opened


def test_the_configured_server_is_used_with_a_time_limit(servers):
    mail.send_mail("buyer@example.com", "Restock", "MOU-001")
    assert [server.host for server in servers] == ["mail.example.com"]
    assert servers[0].timeout is not None


def test_the_message_has_its_subject_and_text(servers):
    mail.send_mail("buyer@example.com", "Restock", "MOU-001")
    (message,) = servers[0].messages
    assert message["To"] == "buyer@example.com"
    assert message["Subject"] == "Restock"
    assert message.get_content() == "MOU-001\n"
```

**Aula:** [Onde aplicar o patch e autospec](../../modules/m04/where-to-patch/README.pt-BR.md), [Fakes escritos à mão](../../modules/m04/hand-written-fakes/README.pt-BR.md), [Substituir valores com monkeypatch](../../modules/m04/monkeypatch/README.pt-BR.md)

### 8. Um fake que diz a verdade

A fixture parametrizada executa cada regra nos dois históricos, então uma diferença aparece como um caso vermelho com o nome do lado que está errado.

O fake guardava só o último dia de cada SKU, e `test_a_new_alert_does_not_erase_the_one_before` mostra isso. No arquivo inicial isso era invisível, porque o único teste registrava um só alerta. Um conjunto de pares de SKU e dia é mais curto e segue o contrato inteiro.

Do lado do banco, o dia anterior e o dia seguinte são conferidos: uma comparação com o sinal errado aceita um deles. O segundo SKU começa com as mesmas letras do primeiro, porque dois SKUs muito diferentes não perceberiam um histórico que guarda só parte do código. O registro repetido parece inofensivo, e em uma tabela com chave ele pode ser um erro.

O verificador planta defeitos só em `SqliteHistory`, então não sabe dizer se você executou o contrato no fake. O contrato também só diz o que estas quatro regras dizem. Ele não prova que os dados continuam lá depois que a conexão fecha, porque aqui o banco está em memória.

```python
# practice/m11/trusted-fake/solution/test_history.py
import sqlite3
from contextlib import closing
from datetime import date

import pytest

from stockroom.database import SqliteHistory

THURSDAY = date(2027, 1, 14)
FRIDAY = date(2027, 1, 15)
SATURDAY = date(2027, 1, 16)


class FakeHistory:
    """The history of alerts for fast tests, without a database."""

    def __init__(self):
        self.sent = set()

    def was_sent(self, sku, day):
        return (sku, day) in self.sent

    def record(self, sku, day):
        self.sent.add((sku, day))


@pytest.fixture(params=["fake", "sqlite"])
def history(request):
    if request.param == "fake":
        yield FakeHistory()
    else:
        with closing(sqlite3.connect(":memory:")) as connection:
            yield SqliteHistory(connection)


def test_an_alert_counts_only_for_its_day(history):
    history.record("CAB-001", FRIDAY)
    sent = [history.was_sent("CAB-001", day) for day in (THURSDAY, FRIDAY, SATURDAY)]
    assert sent == [False, True, False]


def test_a_new_alert_does_not_erase_the_one_before(history):
    history.record("CAB-001", THURSDAY)
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", THURSDAY)


def test_an_alert_counts_only_for_its_sku(history):
    history.record("CAB-001", FRIDAY)
    assert not history.was_sent("CAB-002", FRIDAY)


def test_the_same_alert_can_be_recorded_twice(history):
    history.record("CAB-001", FRIDAY)
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", FRIDAY)
```

**Aula:** [Contratos entre camadas](../../modules/m05/contract-between-layers/README.pt-BR.md), [Fakes escritos à mão](../../modules/m04/hand-written-fakes/README.pt-BR.md), [Fixtures parametrizadas](../../modules/m03/parametrized-fixtures/README.pt-BR.md)

## Senior

### 9. Verde aqui, vermelho em uma máquina limpa

O teste procurava o arquivo a partir da pasta em que o comando foi iniciado, e não da pasta em que o teste está. `Path(__file__)` é o caminho do arquivo de teste, então `with_name("supplier.csv")` encontra o arquivo ao lado dele, para onde quer que a suíte seja copiada. Escrever o conteúdo em `tmp_path` também é uma boa resposta e deixa quem lê ver os dados. Um arquivo é melhor quando é o que o fornecedor enviou de verdade.

Pular o teste esconderia um fato: o teste nunca disse onde estavam os seus dados. Executar de novo não podia ajudar, porque a falha acontece sempre em uma pasta nova.

O teste inicial contava os produtos e os problemas, então não podia ver um nome estragado nem uma mensagem sem a coluna. As comparações com o produto inteiro e com a mensagem inteira mostram os dois.

Agora a suíte não depende da pasta. Isso não prova que ela não dependa de mais nada em uma máquina, como a versão do Python, o sistema operacional ou as variáveis de ambiente.

```python
# practice/m11/clean-machine/solution/test_supplier_file.py
from pathlib import Path

from stockroom.importer import read_products
from stockroom.rules import Product

FILE = Path(__file__).with_name("supplier.csv")


def test_the_good_row_keeps_its_accents():
    cable = Product("CAB-001", "Cabo de ligação", quantity=10, reorder_point=4)
    assert read_products(FILE).products == [cable]


def test_the_problem_says_the_line_and_the_column():
    assert read_products(FILE).problems == ["line 3: quantity must be a whole number"]
```

**Aula:** [A suíte no CI](../../modules/m08/suite-in-ci/README.pt-BR.md), [Arquivos temporários com tmp_path](../../modules/m03/tmp-path/README.pt-BR.md)

### 10. Testes que não podem falhar

O primeiro teste tem o `assert` dentro de um laço, e nenhum produto da fixture está com estoque baixo. A lista é vazia, então o laço nunca é executado. Mesmo com um produto com estoque baixo, ele aceitaria uma lista sempre vazia. O teste corrigido leva o mouse a exatamente 5 unidades e diz quais SKUs espera.

O segundo aceita qualquer exceção. A chamada não tem a quantidade, então o Python gera `TypeError` antes que o Stockroom faça alguma coisa. O teste passaria com qualquer regra. `pytest.raises` precisa da exceção documentada, e `match` mostra que a recusa tem o motivo certo.

O terceiro ordena a lista antes de compará-la. O teste faz o trabalho do código e depois confere o próprio trabalho.

Os três têm a mesma causa: ninguém os viu falhar. Um nome e a cor verde são uma promessa, e só uma falha pelo motivo certo a confirma. A suíte corrigida tem um exemplo para cada regra. Ela não testa, por exemplo, como fica o estoque depois da retirada recusada.

```python
# practice/m11/silent-tests/solution/test_database_stock.py
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product


@pytest.fixture
def stock():
    with closing(sqlite3.connect(":memory:")) as connection:
        stock = SqliteStock(connection)
        stock.add(Product("MOU-001", "Mouse", quantity=9, reorder_point=5))
        stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
        yield stock


def test_only_low_products_need_restock(stock):
    stock.remove("MOU-001", 4)
    assert stock.to_restock() == ["MOU-001"]


def test_a_removal_above_the_stock_is_refused(stock):
    with pytest.raises(InsufficientStock, match="CAB-001 has 10 units, cannot remove 11"):
        stock.remove("CAB-001", 11)


def test_products_come_in_sku_order(stock):
    skus = [product.sku for product in stock.products()]
    assert skus == ["CAB-001", "MOU-001"]
```

**Aula:** [Revisar testes](../../modules/m08/reviewing-tests/README.pt-BR.md), [Avaliar a suíte com defeitos plantados](../../modules/m07/planted-defects/README.pt-BR.md), [Testar exceções](../../modules/m01/testing-exceptions/README.pt-BR.md)

### 11. Dois comandos, uma função

`_change` recebe a operação em `options.change`, e o parser decide qual é ela. As duas funções antigas desaparecem, e a diferença entre os comandos fica em um só lugar. Outra boa resposta mantém o nome da operação e usa uma condição.

Quando duas funções viram uma, os erros de sempre são três. Os dois comandos podem acabar com a mesma operação: os testes usam quantidades e resultados diferentes, 15 e 7, então uma operação errada muda o número. A mensagem pode mostrar a quantidade pedida, e não o total: 5 e 15 são diferentes de propósito. A mensagem também pode ser escrita antes da operação: quando funciona, ninguém vê, mas uma retirada recusada passa a escrever uma quantidade que não existe. Só a comparação da saída vazia na recusa mostra isso.

Os testes são os mesmos antes e depois da mudança, e é isso que os torna úteis. Eles não chamam `_receive`, `_remove` nem `_change`. Um teste preso a esses nomes teria de mudar junto com o código e não poderia dizer se o comportamento continuou o mesmo.

O teste fixo que conta `now has` é uma regra deste exercício, não um exemplo para a sua suíte. Ele lê o texto do código. E os testes não cobrem `list`, `import` nem uma quantidade que não é um número.

```python
# practice/m11/command-refactor/solution/code/cli.py
"""The command line: python -m stockroom --db stock.db list"""
import argparse
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

from stockroom.database import SqliteStock
from stockroom.importer import read_products
from stockroom.rules import InsufficientStock, needs_restock
from stockroom.stock import UnknownProduct


def main(arguments=None):
    """Run one command. Return 0, or 1 when the stock refuses it."""
    options = _parser().parse_args(arguments)
    with closing(sqlite3.connect(options.db)) as connection:
        try:
            return options.run(SqliteStock(connection), options)
        except (InsufficientStock, UnknownProduct, ValueError, OSError) as error:
            print(f"error: {error}", file=sys.stderr)
            return 1


def _parser():
    parser = argparse.ArgumentParser(prog="stockroom", description="A small inventory.")
    parser.add_argument("--db", required=True, help="the SQLite file, created if missing")
    commands = parser.add_subparsers(required=True, metavar="command")
    command = commands.add_parser("list", help="show the products")
    command.set_defaults(run=_list)
    for name, change in (("receive", SqliteStock.receive), ("remove", SqliteStock.remove)):
        command = commands.add_parser(name, help=f"{name} units of one product")
        command.add_argument("sku")
        command.add_argument("amount", type=int)
        command.set_defaults(run=_change, change=change)
    command = commands.add_parser("import", help="add the products of a CSV file")
    command.add_argument("file", type=Path)
    command.set_defaults(run=_import)
    return parser


def _list(stock, options):
    for product in stock.products():
        mark = "  restock" if needs_restock(product) else ""
        print(f"{product.sku}  {product.quantity:>5}  {product.name}{mark}")
    return 0


def _change(stock, options):
    """Receive or remove units, and only then show the new quantity."""
    options.change(stock, options.sku, options.amount)
    print(f"{options.sku} now has {stock.get(options.sku).quantity} units")
    return 0


def _import(stock, options):
    """Add the good rows and report the others. Any problem gives exit code 1."""
    result = read_products(options.file)
    problems, added = list(result.problems), 0
    for product in result.products:
        try:
            stock.add(product)
            added += 1
        except ValueError as error:
            problems.append(str(error))
    print(f"{added} products added")
    for problem in problems:
        print(problem, file=sys.stderr)
    return 1 if problems else 0
```

```python
# practice/m11/command-refactor/solution/test_commands.py
import pytest

from stockroom.cli import main


@pytest.fixture
def run(tmp_path, capsys):
    """Run a command on a database with 10 cables. Return code, output and errors."""
    def run(*arguments):
        code = main(["--db", str(tmp_path / "stock.db"), *arguments])
        return code, *capsys.readouterr()

    path = tmp_path / "products.csv"
    path.write_text("sku,name,quantity,reorder_point\nCAB-001,USB cable,10,4\n",
                    encoding="utf-8")
    run("import", str(path))
    return run


def test_receive_adds_and_shows_the_total(run):
    assert run("receive", "CAB-001", "5") == (0, "CAB-001 now has 15 units\n", "")


def test_remove_takes_and_shows_the_total(run):
    assert run("remove", "CAB-001", "3") == (0, "CAB-001 now has 7 units\n", "")


@pytest.mark.parametrize(("arguments", "message"), [
    (["remove", "CAB-001", "11"], "CAB-001 has 10 units, cannot remove 11"),
    (["remove", "KEY-001", "1"], "KEY-001 is not in the stock"),
    (["receive", "KEY-001", "1"], "KEY-001 is not in the stock"),
])
def test_refused_command_writes_only_the_error(run, arguments, message):
    assert run(*arguments) == (1, "", f"error: {message}\n")
```

**Aula:** [Refatorar com testes](../../modules/m08/refactoring-with-tests/README.pt-BR.md), [Testar código legado](../../modules/m08/legacy-code/README.pt-BR.md), [Testar uma linha de comando](../../modules/m05/command-line-tests/README.pt-BR.md)

### 12. Muitas operações, uma resposta

O estoque em memória funciona como um modelo: ele é simples, então a resposta dele é a esperada, e o teste não precisa saber nenhum resultado de antemão. A propriedade é que os dois sempre concordam.

Cada defeito plantado precisa de uma situação a que exemplos pequenos raramente chegam: um produto que chega a zero, um produto com mais de 40 unidades e um pedido com três produtos ou mais. Ninguém precisou pensar neles, porque a variedade chega lá. A comparação após cada passo importa tanto quanto. No fim de 60 operações, você só saberia que algo deu errado, e aqui a mensagem mostra a primeira operação que fez diferença.

`random.Random(seed)` torna as execuções iguais. Sem isso, este seria um teste instável: um defeito real apareceria em um dia e se esconderia no outro. As cinco sementes são cinco dias diferentes, sempre os mesmos.

Há três limites. Se os dois estoques têm o mesmo erro, eles concordam e o teste fica verde. Esse é um risco real aqui, porque os dois usam `rules.py`, então as regras precisam dos seus próprios exemplos. As quantidades e as sementes escolhidas também decidem o que é alcançado: um problema acima de 1.000 unidades continuaria escondido. E uma falha aqui é um começo: reduza-a e escreva um pequeno teste de regressão com um nome.

```python
# practice/m11/random-operations/solution/test_two_stocks.py
import random
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

SKUS = ["CAB-001", "HUB-001", "KEY-001", "MOU-001"]


def make_products():
    return [Product(sku, f"Product {sku}", quantity=5, reorder_point=2) for sku in SKUS]


@pytest.fixture
def stocks():
    """Return the same products in memory and in a database."""
    with closing(sqlite3.connect(":memory:")) as connection:
        memory, database = Stock(), SqliteStock(connection)
        for product in make_products():
            memory.add(product)
            database.add(product)
        yield memory, database


def random_operation(rng):
    """Choose the name of an operation and its arguments."""
    if rng.random() < 0.5:
        return "receive", (rng.choice(SKUS), rng.randint(1, 20))
    skus = rng.sample(SKUS, rng.randint(1, 4))
    return "remove_all", ({sku: rng.randint(1, 8) for sku in skus},)


def result(stock, operation, arguments):
    """Return what the operation did: nothing special, or the text of the refusal."""
    try:
        getattr(stock, operation)(*arguments)
    except InsufficientStock as error:
        return str(error)
    return "done"


@pytest.mark.parametrize("seed", range(5))
def test_the_database_does_the_same_as_the_memory(stocks, seed):
    memory, database = stocks
    rng = random.Random(seed)
    for step in range(60):
        operation, arguments = random_operation(rng)
        expected = result(memory, operation, arguments)
        where = f"seed {seed}, step {step}: {operation} {arguments}"
        assert result(database, operation, arguments) == expected, where
        assert database.products() == memory.products(), where
```

**Aula:** [Invariantes e raciocínio por propriedades](../../modules/m02/invariants-and-properties/README.pt-BR.md), [Testes instáveis](../../modules/m07/flaky-tests/README.pt-BR.md), [Contratos entre camadas](../../modules/m05/contract-between-layers/README.pt-BR.md)

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
