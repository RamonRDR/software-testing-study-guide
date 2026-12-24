# Defect Hunt & Regression

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reproduzir, reduzir e corrigir defeitos relatados, cada um com um teste de regressão

## Nível

Mid-level. Reserve de duas a três horas.

## Pré-requisitos

[Reproduzir um defeito](../../modules/m06/reproducing-a-defect/README.pt-BR.md), [Reduzir o caso que falha](../../modules/m06/reducing-the-case/README.pt-BR.md) e [Testes de regressão](../../modules/m06/regression-tests/README.pt-BR.md). Você também usa arquivos de [Arquivos e importação de CSV](../../modules/m05/files-and-csv/README.pt-BR.md), um banco de [Um banco SQLite isolado](../../modules/m05/sqlite-isolation/README.pt-BR.md) e comandos de [Testar uma linha de comando](../../modules/m05/command-line-tests/README.pt-BR.md). Tenha o ambiente ativo e o terminal na pasta `stockroom`.

## Cenário

Uma loja fictícia usa o Stockroom todos os dias, pela linha de comando. Na semana passada, alguém alterou três módulos: `importer.py`, `database.py` e `cli.py`. A suíte que a loja tinha então continuou verde, mas chegaram quatro relatos. Eles foram escritos por pessoas que usam o programa e não leem o código. Alguns detalhes são irrelevantes, e a explicação dada por um usuário pode estar errada.

**Relato 1, de quem recebe as entregas.** "Importei este arquivo. Eu sei que a linha 5 está errada, porque esqueci o número. Por isso escrevi o hub de novo na linha 7, e ele também foi recusado. Acho que o programa não gosta da palavra USB, porque o cabo também demorou a aparecer."

```text
sku,name,quantity,reorder_point
CAB-001,USB cable,10,4
KEY-001,Keyboard,1,2
MOU-001,Mouse,5,5
HUB-001,USB hub,,3
PEN-001,USB drive,12,6
HUB-001,USB hub,7,3
SPK-001,Speaker,4,2
```

```text
5 products added
line 5: quantity must be a whole number
line 7: HUB-001 appears more than once
```

**Relato 2, de quem atende no balcão.** "Retirei 3 unidades do cabo branco, `CAB-002`. Quando contei a prateleira no fim do dia, o preto estava errado no programa. Foi em um dia muito cheio, então talvez o programa estivesse lento. Com o mouse isso nunca acontece."

```text
Before:
CAB-001     10  USB cable
CAB-002      8  USB cable
CAB-003      6  Long USB cable
MOU-001      9  Mouse

After:
CAB-001      5  USB cable
CAB-002      5  USB cable
CAB-003      6  Long USB cable
MOU-001      9  Mouse
```

**Relato 3, de quem cuida do script da noite.** "O script importa um arquivo e me manda uma mensagem quando o código de saída não é 0. Na segunda, uma linha tinha uma letra na quantidade, e recebi a mensagem. Na terça, quatro produtos foram recusados, e não recebi nada. Só vi porque abri o log."

```text
0 products added
CAB-001 is already in the stock
CAB-002 is already in the stock
CAB-003 is already in the stock
MOU-001 is already in the stock
```

**Relato 4, de quem faz as compras.** "O mouse tem 5 unidades e o ponto de reposição dele é 5, mas a lista diz que ele precisa de reposição. Só deveria dizer isso quando houvesse menos de 5. Por favor, corrijam."

```text
MOU-001      5  Mouse  restock
```

## Requisitos

1. Para cada relato, encontre a regra documentada de que ele trata. As regras estão nas docstrings dos módulos e também em `rules.py`.
2. Decida se cada relato descreve um defeito. Se algum não descrever, não altere o código. Escreva duas ou três frases para responder a essa pessoa.
3. Reproduza cada defeito com um teste que falhe pelo motivo do relato.
4. Reduza o caso. O teste final tem só as linhas, os produtos e os passos sem os quais o defeito desaparece.
5. Corrija a causa em `start/code`, com a menor mudança que siga a regra.
6. Mantenha um teste de regressão para cada defeito, em `start/test_reports.py`, com o nome da regra e não o número do relato.
7. A suíte passa no Stockroom original e no seu código, os testes de aceitação passam, e todos os defeitos plantados são encontrados.

## Como começar

Tudo está em `practice/m09/defect-hunt-regression/start`. A pasta `code` tem os três módulos como a loja os usa agora, com os defeitos. Altere-os ali e deixe a pasta `stockroom/stockroom` como está. O arquivo de testes tem duas fixtures, `run` e `import_text`, que começam cada teste com um banco vazio. Esta importa um texto:

```python
# from practice/m09/defect-hunt-regression/start/test_reports.py
@pytest.fixture
def import_text(run, tmp_path):
    """Write the text to a CSV file and import it."""
    def import_text(text):
        path = tmp_path / "delivery.csv"
        path.write_text(text, encoding="utf-8")
        return run("import", str(path))
    return import_text


def test_a_good_file_is_imported(import_text):
    assert import_text(DELIVERY) == (0, "2 products added\n", "")
```

Comece pelo Relato 1. Escreva um teste com o arquivo inteiro do relato e execute sua suíte na sua versão do código:

```bash
python practice/check.py m09/defect-hunt-regression --run
```

Veja o teste falhar com a mensagem do relato. Depois retire linhas, poucas por vez, e execute de novo após cada passo. Só abra `code/importer.py` quando o caso estiver pequeno.

Não comece procurando os defeitos no código, nem comparando-o com os módulos originais. No trabalho, não existe uma cópia correta para comparar. Os relatos são o que você tem.

## Confira seu trabalho

```bash
python practice/check.py m09/defect-hunt-regression
```

O verificador primeiro executa no seu código os testes de aceitação, que são fixos. Enquanto restar um defeito, ele para ali e diz `the acceptance tests fail on your code`. Os nomes desses testes são só os números dos relatos: eles dizem o que ainda falha, e não por quê.

Depois, ele executa sua suíte no seu código e no Stockroom original, e traz cada defeito de volta para ver se os seus testes o percebem. Para ver como o seu teste falha com um deles, use o nome:

```bash
python practice/check.py m09/defect-hunt-regression --show m09-import-hides-known-sku
```

O verificador não vê se você reduziu os casos, se os seus testes falharam antes da correção, nem o que você respondeu à pessoa cujo relato não é um defeito. Para isso, use a rubrica. Depois compare com a [solução](solution/README.pt-BR.md).

## Rubrica

| Critério | Ainda não | Bom | Muito bom |
|---|---|---|---|
| Reprodução | A correção veio antes do teste | Cada teste foi visto falhando antes da correção | A mensagem de falha mostra o mesmo problema do relato |
| Redução | O teste copia o relato inteiro | As linhas e os produtos irrelevantes saíram | Você sabe dizer o que acontece se qualquer parte restante for retirada |
| Correção | Trata só os valores do relato | Corrige a causa para qualquer valor | É pequena, e nada mais mudou no módulo |
| Relato que não é um defeito | O código foi alterado para agradar à pessoa | A regra ficou, e a resposta diz qual é | A resposta também diz o que a pessoa pode fazer, ou quem pode mudar a regra |
| Nomes dos testes | Têm os números dos relatos | Dizem a regra | Quem nunca viu os relatos entende o que parou de funcionar |

## Extensões

1. Os três defeitos passaram por uma suíte verde. Para cada um, descreva uma suíte que parece cuidadosa e não o percebe.
2. O defeito do Relato 2 também existe em `receive`. Ele precisa de um teste de regressão próprio? Decida e dê o motivo.
3. Imagine que a pessoa do Relato 4 convence a equipe e a regra muda. Liste o que teria de mudar, e em que ordem.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
