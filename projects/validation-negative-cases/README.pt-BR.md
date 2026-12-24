# Validation & Negative Cases

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Cobrir a validação de produtos com partições, limites e casos negativos

## Nível

Junior. Reserve de 1 a 3 horas.

## Pré-requisitos

As aulas do M02 até [Entradas inválidas e casos negativos](../../modules/m02/negative-cases/README.pt-BR.md). Este projeto usa juntas [Partições de equivalência](../../modules/m02/equivalence-partitions/README.pt-BR.md), [Valores-limite](../../modules/m02/boundary-values/README.pt-BR.md) e [Testes parametrizados](../../modules/m02/parametrization/README.pt-BR.md). O ambiente está ativo e o terminal está na pasta `stockroom`.

## Cenário

O Stockroom logo terá um formulário em que os fornecedores cadastram os próprios produtos. Até agora, só duas pessoas da equipe faziam isso, e elas sabiam as regras de cor. Os fornecedores não sabem. Eles vão deixar campos vazios, copiar um SKU com um espaço no fim e escrever "dez" na quantidade.

`Product` é a única porta: o que ele aceita vai para o estoque. Quem escreve o formulário também depende dos erros dele, porque o formulário mostra a mensagem de um `ValueError` ao lado do campo. Um `TypeError` tem outro significado: o próprio formulário mandou um valor do tipo errado, e quem o programa precisa corrigi-lo.

Estas são as regras dos quatro campos:

| Campo | Aceito | Recusado com |
|---|---|---|
| `sku` | Três letras maiúsculas de A a Z, um hífen e três dígitos de 0 a 9, sem nada antes nem depois | `ValueError`: `sku must look like ABC-123` |
| `name` | Qualquer texto que tenha algo além de espaços | `ValueError`: `name must not be empty` |
| `quantity` | Números inteiros a partir de 0 | `ValueError`: `quantity must be at least 0` |
| `reorder_point` | Números inteiros a partir de 0 | `ValueError`: `reorder_point must be at least 0` |

Um valor do tipo errado é recusado com `TypeError`. A mensagem é o nome do campo e `must be text` (deve ser texto) ou `must be a whole number` (deve ser um número inteiro). `True` e `False` não são números para o Stockroom, embora o Python os trate como 1 e 0.

## Requisitos

1. Antes do código, divida os valores possíveis de cada campo em grupos: os aceitos e cada tipo de recusado. Anote um exemplo de cada grupo.
2. Cada caso recusado tem um só campo inválido. Os outros três são válidos.
3. Cada caso recusado verifica o tipo do erro e a parte da mensagem que diz o campo e a regra.
4. Cada limite da tabela tem um caso de cada lado. Isso inclui o número de letras e de dígitos do SKU.
5. Cada campo tem pelo menos um caso aceito junto do limite, como o menor número válido.
6. Os casos com o mesmo tipo de verificação são parametrizados, e cada um tem um ID em palavras.
7. A suíte passa no código original e encontra os nove defeitos plantados.
8. Você muda apenas os arquivos de `practice/m09/validation-negative-cases/start`.

## Como começar

A pasta tem um arquivo que parece completo. Ele cobre quatro produtos recusados e um válido:

```python
# practice/m09/validation-negative-cases/start/test_product_form.py
import pytest

from stockroom.rules import Product


@pytest.mark.parametrize(("sku", "name", "quantity", "reorder_point"), [
    ("CAB001", "USB cable", 10, 4),
    ("", "", 10, 4),
    ("cab-001", "USB cable", -5, -4),
    ("CAB-001", None, "10", 4),
])
def test_bad_products_are_refused(sku, name, quantity, reorder_point):
    with pytest.raises(Exception):
        Product(sku, name, quantity, reorder_point)


def test_good_product():
    assert Product("CAB-001", "USB cable", 10, 4)
```

1. Execute o verificador, como na próxima seção. O arquivo deixa passar quase todos os defeitos.
2. Para cada linha da tabela, anote quantos valores inválidos ela tem e qual verificação de `Product` é a primeira a barrá-la. As verificações estão em `stockroom/rules.py`, no método `__post_init__`, que o Python chama ao criar um produto.
3. A última linha tem dois problemas, um nome ausente e uma quantidade em texto. Plante o defeito que remove a verificação do nome. A suíte continua passando. Que erro barra este produto agora?

```bash
python practice/check.py m09/validation-negative-cases --show m09-name-of-any-type
```

4. Escreva uma função pequena que cria um produto válido e recebe só o campo que muda. Com ela, cada caso mostra um valor.
5. Reescreva o arquivo um campo por vez. Comece pelo SKU, que tem mais grupos.

## Confira seu trabalho

```bash
python practice/check.py m09/validation-negative-cases
```

Para cada `MISSED`, leia a descrição e procure o grupo de valores que ela muda. Depois pergunte por que os seus casos não perceberam: falta o grupo, há um segundo problema no mesmo caso, ou o teste aceita qualquer erro?

O verificador não consegue ver se:

- falta um grupo de valores recusados que não tem defeito plantado, como um SKU com duas letras;
- os IDs dizem por que o valor é recusado;
- há dez casos para um grupo e nenhum para outro.

Leia os nomes dos seus casos sem olhar os valores e confira-os com a tabela de regras. Depois compare com a [solução](solution/README.pt-BR.md).

## Rubrica

| Critério | Precisa melhorar | Bom | Excelente |
|---|---|---|---|
| Grupos | Valores inválidos escolhidos ao acaso | Toda regra da tabela tem um grupo recusado | Os grupos estão anotados, e cada caso diz qual deles representa |
| Um problema por vez | Algum caso tem dois campos inválidos | Todos os outros campos são válidos | A forma do teste impede um segundo problema, porque ele recebe um só campo |
| Erros | `Exception`, ou um tipo sem mensagem | Tipo e mensagem em todos os casos | Uma falha mostra na hora qual campo e qual regra |
| Vizinhos aceitos | Só um produto comum | O menor número válido e o formato do SKU estão lá | Cada grupo recusado tem um vizinho aceito que só difere no que a regra diz |
| Economia | O mesmo caso escrito várias vezes | Casos parametrizados com IDs | Cada tabela tem um tipo de verificação, e não há `if` no teste |

## Extensões

1. O formulário manda um produto com SKU em minúsculas e quantidade -1. Que erro o teste deve esperar? Escreva um teste que não prometa mais do que as regras prometem.
2. A regra fala em dígitos de 0 a 9. Outros sistemas de escrita têm os próprios dígitos, e o Python os conhece. Escreva um caso para um SKU com dígitos de outro sistema. Que mudança pequena no código só este caso perceberia?
3. Depois da aula [Arquivos temporários com tmp_path](../../modules/m03/tmp-path/README.pt-BR.md): `load`, em `stockroom/storage.py`, lê produtos de um arquivo que alguém pode ter editado. Teste que um produto salvo com quantidade negativa também é recusado. Quantos dos seus casos você deve repetir ali?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Solução](solution/README.pt-BR.md)
