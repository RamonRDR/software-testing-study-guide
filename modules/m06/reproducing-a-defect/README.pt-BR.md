# Reproduzir um defeito

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Transformar um relato de defeito em passos que falham sempre

## Pré-requisitos

[Logs e saída capturada](../logs-and-captured-output/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Reproduzir um defeito é fazê-lo acontecer quando você quer. Um relato diz que algo deu errado uma vez. Uma reprodução tem passos que falham sempre, para qualquer pessoa. Enquanto você não tem uma, não pode ter certeza de que entendeu o defeito nem de que o corrigiu.

Um relato vira um teste quando responde a três perguntas:

1. **O que entrou?** Os valores exatos, e não uma descrição deles.
2. **O que saiu?** O resultado errado ou a mensagem completa.
3. **O que deveria ter saído?** A regra que foi quebrada.

Se o defeito só aparece às vezes, falta uma entrada no relato. Procure o que estava diferente daquela vez: a data, o conteúdo de um arquivo, uma configuração, uma ação anterior. Depois fixe esse valor no teste.

## Exemplos

Uma cliente escreveu na sexta-feira, 15 de janeiro de 2027: "Ontem fiz um pedido e o programa prometeu a entrega para um sábado. Vocês não entregam no fim de semana! Tentei de novo hoje e ele disse segunda."

A regra é "dois dias depois do pedido, e um fim de semana passa para segunda". A mesma ação deu dois resultados, então há uma entrada escondida. Aqui é o dia do pedido. A função recebe a data, então cada teste pode fixar uma:

```python
# practice/m06/reproducing-a-defect/example/test_delivery.py
from datetime import date, timedelta


def delivery_day(today):
    """Two days after the order. A weekend moves it to Monday."""
    day = today + timedelta(days=2)
    if day.weekday() > 5:
        day += timedelta(days=1)
    return day


def test_order_on_friday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 15)) == date(2027, 1, 18)


def test_order_on_thursday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 14)) == date(2027, 1, 18)
```

```bash
python -m pytest -q --tb=short practice/m06/reproducing-a-defect/example
```

## Resultados esperados

```text
$ python -m pytest -q --tb=short practice/m06/reproducing-a-defect/example
.F                                                                       [100%]
=================================== FAILURES ===================================
___________________ test_order_on_thursday_arrives_on_monday ___________________
practice/m06/reproducing-a-defect/example/test_delivery.py:18: in test_order_on_thursday_arrives_on_monday
    assert delivery_day(date(2027, 1, 14)) == date(2027, 1, 18)
E   assert datetime.date(2027, 1, 16) == datetime.date(2027, 1, 18)
E    +  where datetime.date(2027, 1, 16) = delivery_day(datetime.date(2027, 1, 14))
E    +    where datetime.date(2027, 1, 14) = date(2027, 1, 14)
E    +  and   datetime.date(2027, 1, 18) = date(2027, 1, 18)
=========================== short test summary info ============================
FAILED practice/m06/reproducing-a-defect/example/test_delivery.py::test_order_on_thursday_arrives_on_monday
1 failed, 1 passed in 0.02s
```

O pedido de sexta está certo, como disse a cliente. O pedido de quinta, 14 de janeiro, dá 16 de janeiro, um sábado, e a regra pede segunda, 18 de janeiro. Este teste falha hoje, amanhã e em qualquer computador. Agora há algo para investigar.

## Erros comuns

Tentar uma vez com os seus próprios valores, ver funcionar e responder que não há defeito. Usar `date.today()` no teste: ele só falharia em alguns dias, como o programa. Reproduzir outro defeito: compare a falha com o relato, porque um erro por outro motivo não prova nada.

## Segurança

Um arquivo real de um cliente pode conter dados pessoais. Não o coloque no repositório. Escreva um pequeno, com dados inventados, que cause a mesma falha.

## Atividade guiada

Uma pessoa do setor de compras relata sobre a versão anterior do Stockroom: "O programa recusa o arquivo de produtos do nosso fornecedor. Eu abri, e as colunas estão certas. Copiei tudo para um arquivo novo no meu editor, e esse funciona!" A mensagem era:

```text
ValueError: products.csv must have the columns sku, name, quantity, reorder_point
```

Você pediu o começo do arquivo lido como bytes, isto é, sem convertê-lo em texto:

```text
b'\xef\xbb\xbfsku,name,quantity,reorder_point\r\n'
```

Este primeiro teste tenta reproduzir o relato, mas passa mesmo com o defeito:

```python
# practice/m06/reproducing-a-defect/start/test_supplier_file.py
from stockroom.importer import read_products

TEXT = "sku,name,quantity,reorder_point\nCAB-001,USB cable,10,4\n"


def test_the_file_of_the_supplier_is_imported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(TEXT, encoding="utf-8")
    assert [product.sku for product in read_products(path).products] == ["CAB-001"]
```

```bash
python practice/check.py m06/reproducing-a-defect
```

Compare os bytes com `TEXT`. O que o arquivo do fornecedor tem que o seu não tem? Mude o teste para que ele escreva um arquivo assim. `path.write_bytes(b"...")` escreve exatamente os bytes que você der. O Stockroom atual já está corrigido, então nele o teste deve passar. O verificador planta o defeito da versão anterior. Para ver o seu teste falhar e comparar a mensagem com o relato, use:

```bash
python practice/check.py m06/reproducing-a-defect --show m06-supplier-file-refused
```

Compare com a [resposta](../answers/README.pt-BR.md#reproduzir-um-defeito).

## Resumo

Uma reprodução tem a entrada exata, o resultado errado e o esperado. Se ela só falha às vezes, encontre a entrada escondida e fixe-a no teste.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Logs e saída capturada](../logs-and-captured-output/README.pt-BR.md) · [Próxima: Reduzir o caso que falha](../reducing-the-case/README.pt-BR.md)
