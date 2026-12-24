# Preparação e limpeza com yield

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Liberar um recurso depois do teste, mesmo quando ele falha

## Pré-requisitos

[Sua primeira fixture](../first-fixture/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Algumas preparações ocupam algo que precisa ser devolvido: um arquivo aberto, uma conexão, um aparelho. Devolver se chama limpeza.

Uma limpeza escrita na última linha do teste não é executada quando um `assert` antes dela falha. O recurso continua ocupado, e o próximo teste falha por um motivo que não tem nada a ver com ele.

Na fixture, troque `return` por `yield`. As linhas antes do `yield` preparam, o `yield` entrega o valor ao teste, e as linhas depois dele limpam. O pytest as executa quando o teste termina, tenha ele passado ou falhado.

## Exemplos

O estoque deste exemplo tem um único leitor de código de barras. Abri-lo duas vezes sem fechar é um erro. O primeiro teste tem uma expectativa errada de propósito:

```python
# practice/m03/setup-and-cleanup/example/test_close_in_test.py
class Scanner:
    """The only barcode scanner of the stockroom: one user at a time."""

    in_use = False

    def open(self):
        if Scanner.in_use:
            raise RuntimeError("the scanner is in use")
        Scanner.in_use = True

    def close(self):
        Scanner.in_use = False

    def read(self, label):
        return label.strip().upper()


def test_read_removes_spaces():
    scanner = Scanner()
    scanner.open()
    code = scanner.read(" CAB-001 ")
    # Wrong on purpose: the lesson uses this failure.
    assert len(code) == 8
    scanner.close()


def test_read_uses_capital_letters():
    scanner = Scanner()
    scanner.open()
    assert scanner.read("cab-001") == "CAB-001"
    scanner.close()
```

O segundo arquivo tem a mesma classe e as mesmas verificações, mas uma fixture abre e fecha o leitor:

```python
# from practice/m03/setup-and-cleanup/example/test_close_in_fixture.py
@pytest.fixture
def scanner():
    device = Scanner()
    device.open()
    yield device
    device.close()


def test_read_removes_spaces(scanner):
    code = scanner.read(" CAB-001 ")
    # Wrong on purpose: the lesson uses this failure.
    assert len(code) == 8


def test_read_uses_capital_letters(scanner):
    assert scanner.read("cab-001") == "CAB-001"
```

```bash
python -m pytest -q --tb=short practice/m03/setup-and-cleanup/example/test_close_in_test.py
python -m pytest -q --tb=short practice/m03/setup-and-cleanup/example/test_close_in_fixture.py
```

## Resultados esperados

No primeiro arquivo, os dois testes falham. Só o primeiro tem uma expectativa errada; o segundo encontrou o leitor ainda aberto:

```text
$ python -m pytest -q --tb=short practice/m03/setup-and-cleanup/example/test_close_in_test.py
FF                                                                       [100%]
=================================== FAILURES ===================================
___________________________ test_read_removes_spaces ___________________________
practice/m03/setup-and-cleanup/example/test_close_in_test.py:24: in test_read_removes_spaces
    assert len(code) == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = len('CAB-001')
________________________ test_read_uses_capital_letters ________________________
practice/m03/setup-and-cleanup/example/test_close_in_test.py:30: in test_read_uses_capital_letters
    scanner.open()
practice/m03/setup-and-cleanup/example/test_close_in_test.py:9: in open
    raise RuntimeError("the scanner is in use")
E   RuntimeError: the scanner is in use
=========================== short test summary info ============================
FAILED practice/m03/setup-and-cleanup/example/test_close_in_test.py::test_read_removes_spaces
FAILED practice/m03/setup-and-cleanup/example/test_close_in_test.py::test_read_uses_capital_letters
2 failed in 0.02s
```

No segundo arquivo, o primeiro teste falha do mesmo jeito, mas a fixture fecha o leitor depois da falha, e o segundo teste passa:

```text
$ python -m pytest -q --tb=short practice/m03/setup-and-cleanup/example/test_close_in_fixture.py
F.                                                                       [100%]
=================================== FAILURES ===================================
___________________________ test_read_removes_spaces ___________________________
practice/m03/setup-and-cleanup/example/test_close_in_fixture.py:33: in test_read_removes_spaces
    assert len(code) == 8
E   AssertionError: assert 7 == 8
E    +  where 7 = len('CAB-001')
=========================== short test summary info ============================
FAILED practice/m03/setup-and-cleanup/example/test_close_in_fixture.py::test_read_removes_spaces
1 failed, 1 passed in 0.02s
```

Agora um problema gera uma falha, e você não perde tempo com a outra.

## Erros comuns

Deixar `return` na fixture e escrever a limpeza depois dele: essas linhas nunca são executadas. Fazer várias coisas antes do `yield`: se a própria preparação falhar, o código depois do `yield` não é executado, então ocupe um recurso por fixture. Usar `yield` quando não há nada para devolver: um `Stock` na memória só precisa de `return`.

## Segurança

Limpe só o que a fixture criou. Uma limpeza que apaga uma pasta de nome fixo pode apagar um trabalho que já estava lá antes do teste.

## Atividade guiada

A pasta `practice/m03/setup-and-cleanup/start` tem dois testes que leem um produto com o leitor. Os dois estão corretos, mas um deles termina em ERROR por causa desta fixture:

```python
# from practice/m03/setup-and-cleanup/start/test_scanner.py
@pytest.fixture
def scanner():
    device = Scanner()
    device.open()
    return device
```

Veja o problema:

```bash
python -m pytest -q --tb=short practice/m03/setup-and-cleanup/start
```

Mude só a fixture `scanner`, para que ela feche o aparelho depois de cada teste, e execute o verificador:

```bash
python practice/check.py m03/setup-and-cleanup
```

Depois comprove que a limpeza resiste a uma falha: troque `== 15` por `== 16`, execute os testes de novo e conte as falhas. No fim, desfaça essa mudança. Compare com a [resposta](../answers/README.pt-BR.md#preparação-e-limpeza-com-yield).

## Resumo

O que a fixture ocupa antes do `yield`, ela devolve depois dele, mesmo quando o teste falha. Assim uma falha não se espalha para o próximo teste.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Sua primeira fixture](../first-fixture/README.pt-BR.md) · [Próxima: Escopo de fixtures](../fixture-scope/README.pt-BR.md)
