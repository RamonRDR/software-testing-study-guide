# Opções de configuração

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Configurações do projeto, guardadas na tabela `[tool.pytest.ini_options]` do `pyproject.toml`, para que todos executem os testes da mesma forma.

## `testpaths`

**Finalidade:** Diz onde procurar testes quando o comando não tem caminho. Um comando com caminho ignora esta opção.

**Assinatura:** `testpaths = ["folder", ...]`

**Exemplo:**

```toml
# from pyproject.toml
# Run pytest from this folder: python -m pytest
testpaths = ["tests"]
```

**Aula:** [Arquivos de teste e estrutura do projeto](../../modules/m00/test-layout/README.pt-BR.md)

## `pythonpath`

**Finalidade:** Acrescenta pastas ao caminho de importação, para que `from stockroom.rules import Product` funcione. As pastas são relativas à que contém o `pyproject.toml`.

**Assinatura:** `pythonpath = ["folder", ...]`

**Exemplo:**

```toml
# from pyproject.toml
pythonpath = ["."]
```

**Aula:** [Arquivos de teste e estrutura do projeto](../../modules/m00/test-layout/README.pt-BR.md)

## `addopts`

**Finalidade:** Acrescenta opções a todos os comandos. Deixe aqui só aquilo de que toda execução precisa: uma opção que esconde testes os esconderia de todos.

**Assinatura:** `addopts = ["option", ...]`

**Exemplo:**

```toml
# from pyproject.toml
addopts = ["--strict-markers", "--strict-config", "--import-mode=importlib"]
```

**Aula:** [Arquivos de teste e estrutura do projeto](../../modules/m00/test-layout/README.pt-BR.md)

## `markers`

**Finalidade:** Registra os marcadores do projeto. O texto depois dos dois-pontos aparece em `python -m pytest --markers`.

**Assinatura:** `markers = ["name: description", ...]`

**Exemplo:**

```toml
# from pyproject.toml
markers = ["slow: takes longer than the others"]
```

**Aula:** [Marcadores, skip e xfail](../../modules/m01/markers-skip-xfail/README.pt-BR.md)

## `--strict-markers`

**Finalidade:** Interrompe a execução em um marcador que não está registrado. Sem esta opção, o nome errado abaixo só gera um aviso, e `-m "not slow"` ainda executa o teste.

**Assinatura:** `addopts = ["--strict-markers"]`

**Exemplo:**

```python
# from practice/m01/markers-skip-xfail/example/test_typo.py
@pytest.mark.slwo
def test_receive_adds_units():
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert receive(cable, 5).quantity == 15
```

**Aula:** [Marcadores, skip e xfail](../../modules/m01/markers-skip-xfail/README.pt-BR.md)

## `--strict-config`

**Finalidade:** Transforma uma configuração desconhecida em erro, para que um erro de digitação não seja ignorado. Aqui, `-o` define um `testpaths` mal escrito em uma única execução.

**Assinatura:** `addopts = ["--strict-config"]`

**Exemplo:**

```text
$ python -m pytest -q -o testpats=tests practice/m10/configuration-options/full
no tests ran in 0.01s
ERROR: Unknown config option: testpats
```

**Aula:** [Arquivos de teste e estrutura do projeto](../../modules/m00/test-layout/README.pt-BR.md)

## `--import-mode`

**Finalidade:** Escolhe como os arquivos de teste são importados. Com `importlib`, duas pastas podem ter um arquivo com o mesmo nome. Com o padrão, `prepend`, dois arquivos assim, sem `__init__.py`, causam o erro "import file mismatch".

**Assinatura:** `--import-mode=mode`, `mode`: `prepend`, `append`, `importlib`

**Exemplo:**

```python
# from practice/m10/configuration-options/low/test_stock.py
# The folder "full" has a file with this same name.
from stockroom.rules import Product
from stockroom.stock import Stock


def test_a_low_stock_needs_cables():
    cable = Product("CAB-001", "USB cable", quantity=2, reorder_point=4)
    assert Stock([cable]).to_restock() == ["CAB-001"]
```

**Aula:** [Arquivos de teste e estrutura do projeto](../../modules/m00/test-layout/README.pt-BR.md)

## `xfail_strict`

**Finalidade:** Faz falhar um teste marcado com `xfail` que passa, para que ninguém esqueça um marcador antigo. No pytest 9, a configuração também se chama `strict_xfail`.

**Assinatura:** `xfail_strict = true`

**Exemplo:**

```python
# from practice/m10/configuration-options/test_xfail.py
@pytest.mark.xfail(reason="remove refuses the last unit")
def test_remove_can_empty_the_stock():
    # Wrong on purpose: the reason is no longer true, so the test passes.
    cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
    assert remove(cable, 10).quantity == 0
```

**Aula:** [Marcadores, skip e xfail](../../modules/m01/markers-skip-xfail/README.pt-BR.md)

## Executar os exemplos

Os dois arquivos chamados `test_stock.py` passam. O teste com o `xfail` esquecido falha de propósito:

```text
$ python -m pytest -q practice/m10/configuration-options
..F                                                                      [100%]
=================================== FAILURES ===================================
_______________________ test_remove_can_empty_the_stock ________________________
[XPASS(strict)] remove refuses the last unit
=========================== short test summary info ============================
FAILED practice/m10/configuration-options/test_xfail.py::test_remove_can_empty_the_stock
1 failed, 2 passed in 0.01s
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Opções de linha de comando](../command-line-options/README.pt-BR.md) · [Próxima: Asserções e exceções](../assertions-and-exceptions/README.pt-BR.md)
