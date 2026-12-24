# Avaliar a suíte com defeitos plantados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Plantar defeitos pequenos em uma cópia do código e reforçar os testes que não os percebem

## Pré-requisitos

[O que a cobertura não prova](../what-coverage-misses/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Para saber se uma suíte percebe um defeito, coloque um lá e observe. Isso é um defeito plantado: uma mudança pequena, em uma cópia do código, que quebra uma regra. Se um teste falha, a suíte o encontrou. Se tudo passa, o defeito sobreviveu.

Um bom defeito plantado é um erro que uma pessoa cometeria: `<` no lugar de `<=`, uma condição que some, um valor fixo, uma linha removida. Plante um de cada vez, ou você não saberá qual deles o teste percebeu.

Quando um defeito sobrevive, pergunte qual regra ele quebra:

- A regra existe, e nenhum teste a confere. Escreva o teste.
- Ninguém prometeu aquele comportamento, ou o resultado é igual para qualquer entrada. Então nenhum teste é necessário.

O verificador que você usa desde o M00 faz esse trabalho com defeitos escolhidos à mão. Existem ferramentas que criam as mudanças sozinhas e executam a suíte para cada uma. Isso se chama teste de mutação. É demorado, e o resultado precisa da mesma leitura.

## Exemplos

Este teste salva um estoque, carrega-o de volta e compara os produtos:

```python
# practice/m07/planted-defects/example/test_storage.py
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save

CABLE = Product("CAB-001", "Cabo único", quantity=10, reorder_point=4)


def test_load_returns_what_was_saved(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([CABLE]), path)
    assert load(path).products() == [CABLE]
```

Para plantar à mão, faça uma cópia do projeto ao lado da pasta do guia e trabalhe só nela:

```bash
python -c "import shutil; shutil.copytree('.', '../../planted')"
cd ../../planted
```

Na cópia, abra `stockroom/storage.py` e encontre este trecho:

```python
# from stockroom/storage.py
    text = json.dumps([asdict(product) for product in stock.products()],
                      ensure_ascii=False, indent=2)
```

Troque `ensure_ascii=False` por `ensure_ascii=True`, salve e execute o teste na cópia:

```bash
python -m pytest -q practice/m07/planted-defects/example/test_storage.py
```

## Resultados esperados

Na cópia, com o defeito, o teste passa:

```text
.                                                                        [100%]
1 passed in 0.03s
```

O defeito sobreviveu. `load` entende as duas formas, então os produtos voltam iguais. Mas, no arquivo, `Cabo único` virou `Cabo \u00fanico`, e quem o abre não consegue ler bem o nome. Essa é uma regra do projeto que esta suíte não testa:

```python
# from practice/m07/planted-defects/example/test_readable_file.py
def test_accents_are_readable_in_the_file(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([CABLE]), path)
    assert "Cabo único" in path.read_text(encoding="utf-8")
```

Ele já está na mesma pasta. Na cópia, `python -m pytest -q --tb=no practice/m07/planted-defects/example` executa os dois testes, e o novo encontra o defeito:

```text
F.                                                                       [100%]
=========================== short test summary info ============================
FAILED practice/m07/planted-defects/example/test_readable_file.py::test_accents_are_readable_in_the_file
1 failed, 1 passed in 0.03s
```

Desfaça a mudança antes de plantar a próxima. Mais duas, experimentadas do mesmo jeito:

| Mudança na cópia | Resultado | Leitura |
|---|---|---|
| `stock.products()` vira `stock.products()[1:]` | Encontrado | O primeiro produto se perde, e o primeiro teste percebe |
| `indent=2` vira `indent=None` | Sobreviveu | Ninguém prometeu quantos espaços o arquivo tem. Nenhum teste é necessário |

No projeto original, os dois testes passam:

```text
$ python -m pytest -q practice/m07/planted-defects/example
..                                                                       [100%]
2 passed in 0.02s
```

## Erros comuns

Plantar no arquivo original e esquecer de desfazer. Plantar algo que impede o import, como um erro de sintaxe: todos os testes falham, e você não aprende nada. Escrever um teste para cada sobrevivente sem perguntar qual regra ele quebra: testes de detalhes dificultam toda mudança futura. Usar o número de defeitos encontrados como nota: ele depende dos defeitos que você escolheu.

## Segurança

Trabalhe sempre em uma cópia, ou faça um commit antes. Ao terminar, volte à pasta `stockroom` do guia e apague `planted`. Em um projeto com banco ou serviço de verdade, confira se a cópia não usa a mesma configuração.

## Atividade guiada

O verificador faz a mesma coisa. Cada defeito é uma entrada em `practice/defects.json`, como esta:

```json
{
  "file": "stockroom/storage.py",
  "description": "save writes accented letters as codes",
  "old": "ensure_ascii=False",
  "new": "ensure_ascii=True"
}
```

E esta função de `practice/check.py` o coloca na cópia:

```python
# from practice/check.py
def plant(source, defect):
    """Return the source with the defect, which must fit in exactly one place."""
    if source.count(defect["old"]) != 1:
        raise CheckError("the defect does not match " + target(defect)
                         + ". Restore that file and try again.")
    return source.replace(defect["old"], defect["new"])
```

Por que ela exige exatamente um lugar? Agora veja esta suíte do histórico de alertas, em `practice/m07/planted-defects/start`:

```python
# from practice/m07/planted-defects/start/test_history.py
def test_history_remembers_an_alert(history):
    assert not history.was_sent("CAB-001", FRIDAY)
    history.record("CAB-001", FRIDAY)
    assert history.was_sent("CAB-001", FRIDAY)
```

E o código que ela testa:

```python
# from stockroom/database.py
    def was_sent(self, sku, day):
        """Tell whether this product had an alert on this day."""
        return self._connection.execute(
            "SELECT 1 FROM alerts WHERE sku = ? AND day = ?",
            (sku, day.isoformat())).fetchone() is not None

    def record(self, sku, day):
        """Remember the alert. Recording it twice changes nothing."""
        with self._connection:
            self._connection.execute("INSERT OR IGNORE INTO alerts VALUES (?, ?)",
                                     (sku, day.isoformat()))
```

Anote três mudanças pequenas neste código que quebrariam uma promessa. Plante-as à mão em uma cópia, uma de cada vez, e anote quais sobrevivem. Depois reforce a suíte na pasta `start` do projeto original e use o verificador, que tem os próprios três defeitos:

```bash
python practice/check.py m07/planted-defects
```

Compare com a [resposta](../answers/README.pt-BR.md#avaliar-a-suíte-com-defeitos-plantados).

## Resumo

Plante um defeito pequeno em uma cópia, execute os testes e leia o sobrevivente: ou falta um teste, ou ninguém prometeu aquele comportamento.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: O que a cobertura não prova](../what-coverage-misses/README.pt-BR.md) · [Próxima: Testes instáveis](../flaky-tests/README.pt-BR.md)
