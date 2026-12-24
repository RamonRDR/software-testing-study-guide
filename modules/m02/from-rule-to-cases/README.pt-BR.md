# Da regra aos casos de teste

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Transformar uma regra escrita em uma lista de casos com entradas e resultados esperados

## Pré-requisitos

[Ler relatórios e códigos de saída](../../../modules/m01/reading-reports/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Um caso de teste é uma situação: entradas concretas e um resultado esperado. Uma regra escrita costuma conter mais de um caso, e os mais fáceis de esquecer não aparecem no nome da função.

Para ir da regra aos casos:

1. Copie a regra em palavras, da documentação ou de quem decide.
2. Divida-a em partes. Cada parte é algo que poderia quebrar sozinho.
3. Para cada parte, escreva as entradas e o resultado esperado, com valores reais.
4. Pergunte qual defeito cada caso encontraria. Um caso sem resposta pode sair.

Se você não consegue preencher o resultado esperado, a regra está incompleta. Não execute o código para descobrir: talvez o errado seja ele. Pergunte a quem decide a regra.

## Exemplos

`Stock`, em `stockroom/stock.py`, reúne os produtos. `Stock([...])` começa com uma lista de produtos, e `get` devolve o produto com um certo SKU. A regra para um produto novo tem duas frases, em inglês no código: "adicione um produto novo" e "cada SKU aparece só uma vez":

```python
# from stockroom/stock.py
    def add(self, product):
        """Add a new product. Each SKU appears only once."""
        if product.sku in self._products:
            raise ValueError(f"{product.sku} is already in the stock")
        self._products[product.sku] = product
```

O nome `add` sugere apenas a primeira frase. A lista tem um caso para cada uma:

| Parte da regra | Entradas | Resultado esperado |
|---|---|---|
| Adicionar um produto novo | Um estoque vazio e o produto `CAB-001` | `get("CAB-001")` devolve esse produto |
| Cada SKU aparece só uma vez | Um estoque com `CAB-001` e outro produto `CAB-001` | `ValueError`, "CAB-001 is already in the stock" |

Só então escreva os testes, um para cada linha:

```python
# practice/m02/from-rule-to-cases/example/test_add.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


def make_cable(name="USB cable"):
    return Product("CAB-001", name, quantity=10, reorder_point=4)


def test_an_added_product_is_in_the_stock():
    stock = Stock()
    stock.add(make_cable())
    assert stock.get("CAB-001") == make_cable()


def test_a_repeated_sku_is_refused():
    stock = Stock([make_cable()])
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(make_cable(name="Another cable"))
```

## Resultados esperados

```text
$ python -m pytest -q practice/m02/from-rule-to-cases/example
..                                                                       [100%]
2 passed in 0.02s
```

Se alguém apagar a verificação de SKU repetido, o primeiro teste continua passando, porque ali o estoque começa vazio. Só o segundo falha. Uma suíte feita a partir do nome da função não teria percebido.

## Erros comuns

Partir do código e escrever um teste para cada função: as partes da regra ficam escondidas. Escrever "um produto válido" como entrada: sem valores, duas pessoas vão testar coisas diferentes. Colocar todas as partes em um só teste: a primeira que falha esconde as outras.

## Segurança

Uma lista de casos pode vir de um relato real. Copie a situação, não os dados: use nomes, SKUs e quantidades inventados.

## Atividade guiada

`to_restock` diz quais produtos precisam ser comprados. A regra está em uma frase: devolver os SKUs que precisam de reposição, em ordem.

```python
# from stockroom/stock.py
    def to_restock(self):
        """Return the SKUs that need restock, in order."""
        return [p.sku for p in self.products() if rules.needs_restock(p)]
```

Um produto precisa de reposição quando está no ponto de reposição ou abaixo dele. O teste atual passa e não encontra nenhum dos defeitos plantados:

```python
# practice/m02/from-rule-to-cases/start/test_to_restock.py
from stockroom.rules import Product
from stockroom.stock import Stock


def test_to_restock():
    stock = Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])
    assert stock.to_restock() == ["MOU-001"]
```

Primeiro, divida a frase e escreva uma tabela como a de cima. Depois, em `practice/m02/from-rule-to-cases/start/test_to_restock.py`, troque o teste por um teste para cada caso e execute:

```bash
python -m pytest -q practice/m02/from-rule-to-cases/start
python practice/check.py m02/from-rule-to-cases
```

Qual parte da frase um estoque com um único produto nunca consegue verificar? Compare com a [resposta](../answers/README.pt-BR.md#da-regra-aos-casos-de-teste).

## Resumo

Divida a regra em partes, dê a cada parte entradas concretas e um resultado esperado, e só então escreva código. Uma célula vazia na tabela é uma pergunta sobre a regra.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Partições de equivalência](../equivalence-partitions/README.pt-BR.md)
