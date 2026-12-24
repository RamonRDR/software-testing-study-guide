# Desafios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Como usar.** Em cada desafio, você escreve testes. O verificador exige que eles passem no código correto e falhem em cada defeito plantado. Encontrar todos não prova que a suíte está completa.

## Junior

### 1. A lista de reposição

`challenge-junior-01` · Dificuldade: fácil

Cerca de 20 minutos. `Stock.to_restock` responde à primeira pergunta de cada manhã: o que precisa ser comprado? O teste inicial só conta os elementos da resposta.

Teste estas regras:

- A lista tem o SKU de cada produto que está no ponto de reposição ou abaixo dele.
- Um produto acima do ponto de reposição não está na lista.
- Os SKUs vêm em ordem, seja qual for a ordem em que os produtos foram adicionados.

Escolha um produto para cada situação que pode mudar a resposta. Escreva uma pequena factory, para que cada teste mostre só os valores que importam para ele.

Seu trabalho fica em [`practice/m11/restock-list/start`](../stockroom/practice/m11/restock-list/start). Confira a partir da pasta `stockroom`:

```bash
python practice/check.py m11/restock-list
```

### 2. O texto de uma etiqueta

`challenge-junior-02` · Dificuldade: média

Cerca de 25 minutos. A função `label` não tem documentação, então estas são as regras dela, dadas por quem usa as etiquetas:

- Toda etiqueta tem o número do SKU e o nome em letras maiúsculas.
- Uma etiqueta de caixa também tem as unidades, sempre na forma `x4`. Ela nunca tem uma marca.
- Uma etiqueta de prateleira tem a marca `OUT` quando o produto não tem unidades.
- Uma etiqueta de prateleira tem um asterisco quando o produto tem unidades e está no ponto de reposição ou abaixo dele.
- Nos outros casos, uma etiqueta de prateleira não tem marca.

Duas condições decidem o texto: o tipo de etiqueta e o estado do estoque. Escreva primeiro a tabela de combinações, e depois um teste que execute todas. `make_label` já escolhe o tipo para você.

Seu trabalho fica em [`practice/m11/label-table/start`](../stockroom/practice/m11/label-table/start). Confira a partir da pasta `stockroom`:

```bash
python practice/check.py m11/label-table
```

### 3. Pedidos que não fazem sentido

`challenge-junior-03` · Dificuldade: média

Cerca de 25 minutos. `boxes_to_order` diz quantas caixas pedir ao fornecedor. Antes do cálculo, ela recusa pedidos que não fazem sentido:

- A meta precisa estar acima do ponto de reposição. Se não, o erro é `ValueError`, com a mensagem `target must be above the reorder point`.
- Uma caixa tem pelo menos 1 unidade. Se não, o erro é `ValueError`, com a mensagem `box must be at least 1`.
- A meta e a caixa são números inteiros. Se não, o erro é `TypeError`, e a mensagem diz qual é o campo, como em `target must be a whole number`.

O teste inicial usa uma meta longe do limite e aceita qualquer `ValueError`. Teste cada recusa onde ela começa. Para cada limite, teste também o valor aceito mais próximo.

Seu trabalho fica em [`practice/m11/impossible-orders/start`](../stockroom/practice/m11/impossible-orders/start). Confira a partir da pasta `stockroom`:

```bash
python practice/check.py m11/impossible-orders
```

### 4. Arquivos que não podem ser carregados

`challenge-junior-04` · Dificuldade: difícil

Cerca de 30 minutos. Toda noite a loja salva o estoque em um arquivo JSON com o nome do dia, e toda manhã `storage.load` lê um deles. Às vezes alguém edita o arquivo à mão e o estraga.

Teste estas regras:

- Todo arquivo cujo conteúdo não é uma lista de produtos completos dá um `ValueError`.
- A mensagem tem o nome do arquivo, porque a pasta tem muitos: `monday.json is not a valid stock file`.
- Uma lista vazia é um arquivo válido. É um estoque sem produtos.

Um arquivo pode estar estragado de mais de uma maneira. Leia `load` e pergunte que passos podem falhar: ler o texto como JSON, verificar que é uma lista e criar cada produto. Escreva os arquivos em `tmp_path`.

Seu trabalho fica em [`practice/m11/broken-stock-files/start`](../stockroom/practice/m11/broken-stock-files/start). Confira a partir da pasta `stockroom`:

```bash
python practice/check.py m11/broken-stock-files
```

## Mid-level

### 5. O que a API responde

`challenge-mid-01` · Dificuldade: fácil

Cerca de 25 minutos. Outro programa usa a API do Stockroom e confia nas respostas sem olhar o estoque. O teste inicial só confere o status de uma retirada aceita.

Teste este contrato:

- Uma retirada aceita responde 200, e o corpo tem o produto como ele fica depois da retirada.
- Ler um SKU que não existe responde 404, e o detalhe diz `KEY-001 is not in the stock`.
- A quantidade é um número inteiro no JSON. Uma quantidade enviada como texto, como `"3"`, responde 422, e o estoque não muda.

A fixture `client` chama a aplicação no mesmo processo, sem um servidor.

Seu trabalho fica em [`practice/m11/api-answers/start`](../stockroom/practice/m11/api-answers/start). Confira a partir da pasta `stockroom`:

```bash
python practice/check.py m11/api-answers
```

### 6. A segunda importação

`challenge-mid-02` · Dificuldade: média

Cerca de 30 minutos. O fornecedor envia a lista completa de produtos toda semana, e alguém executa o comando `import` com ela. A partir da segunda semana, a maioria dos produtos já está no banco.

Teste o que o comando faz então:

- Um produto que já existe fica como está. As unidades que a loja tem agora valem mais do que as do arquivo.
- Os produtos novos são adicionados, também quando vêm depois de um que existe.
- O total na tela conta só os produtos que foram adicionados.
- Cada SKU que já existe é informado na saída de erros, e o código de saída é 1.

O teste inicial cobre só a primeira importação, em um banco vazio. Pense no que precisa acontecer entre as duas importações para que o teste diferencie um valor antigo de um novo.

Seu trabalho fica em [`practice/m11/second-import/start`](../stockroom/practice/m11/second-import/start). Confira a partir da pasta `stockroom`:

```bash
python practice/check.py m11/second-import
```

### 7. E-mail sem servidor

`challenge-mid-03` · Dificuldade: difícil

Cerca de 40 minutos. `send_mail` é a única função do Stockroom que fala com a rede. O teste inicial substitui a própria função, então nenhuma das linhas dela é executada.

Teste estas regras sem abrir nenhuma conexão:

- A mensagem passa pelo servidor indicado na variável `STOCKROOM_MAIL_HOST`.
- A conexão tem um tempo limite, para que o programa nunca espere para sempre. O número exato é um detalhe.
- A mensagem tem o destinatário, o assunto e o texto, cada um no seu lugar.

Leia `mail.py` e encontre o último nome do projeto antes da rede. Substitua esse nome por um pequeno fake que guarde o que recebe. Observe como o código usa o objeto: ele o abre com `with`.

Seu trabalho fica em [`practice/m11/mail-without-server/start`](../stockroom/practice/m11/mail-without-server/start). Confira a partir da pasta `stockroom`:

```bash
python practice/check.py m11/mail-without-server
```

### 8. Um fake que diz a verdade

`challenge-mid-04` · Dificuldade: média

Cerca de 35 minutos. Os testes dos alertas usam `FakeHistory`, porque ele é rápido. Ninguém nunca conferiu se ele se comporta como `SqliteHistory`, o histórico que a loja usa de verdade. Se os dois diferem, os testes dos alertas estão verdes sobre uma situação que não existe.

O contrato de um histórico é:

- Um alerta vale só para o seu próprio SKU.
- Um alerta vale só para o seu próprio dia, e não para os dias antes ou depois dele.
- Um novo alerta não apaga um anterior.
- Registrar o mesmo alerta duas vezes não muda nada.

Escreva um só conjunto de testes para o contrato e execute-o nos dois históricos. Se um teste falhar com só um deles, descubra qual quebra o contrato. O fake está no arquivo de testes, e você pode alterá-lo. `SqliteHistory` está correto.

Seu trabalho fica em [`practice/m11/trusted-fake/start`](../stockroom/practice/m11/trusted-fake/start). Confira a partir da pasta `stockroom`:

```bash
python practice/check.py m11/trusted-fake
```

## Senior

### 9. Verde aqui, vermelho em uma máquina limpa

`challenge-senior-01` · Dificuldade: fácil

Cerca de 20 minutos. Um colega lhe envia esta mensagem: "O teste passa no meu computador e falha no CI. Executei o CI de novo e continua vermelho. Podemos pular?"

Execute das duas maneiras e compare as mensagens:

```bash
python -m pytest -q practice/m11/clean-machine/start
```

Aqui o verificador se comporta como o CI: ele copia a suíte para uma pasta nova e a executa lá. O arquivo `supplier.csv` está ao lado do teste e vai junto com ele.

Primeiro, explique a diferença em uma frase. Depois corrija o teste, para que ele passe nos dois lugares sem uma cópia do arquivo em outra pasta. Por fim, faça-o conferir o que o importador promete sobre este arquivo:

- O nome do produto chega com os acentos.
- A linha com a quantidade errada é informada com o número da linha e o nome da coluna.

Seu trabalho fica em [`practice/m11/clean-machine/start`](../stockroom/practice/m11/clean-machine/start). Confira a partir da pasta `stockroom`:

```bash
python practice/check.py m11/clean-machine
```

### 10. Testes que não podem falhar

`challenge-senior-02` · Dificuldade: média

Cerca de 30 minutos. Esta suíte chegou em um pull request. Ela tem três bons nomes e três testes verdes, e nenhum dos três percebe o defeito que o seu nome promete encontrar.

As regras nos nomes estão certas:

- Só os produtos no ponto de reposição ou abaixo dele precisam de reposição.
- Uma retirada acima do estoque é recusada, e a mensagem diz quantas unidades existem.
- Os produtos vêm em ordem de SKU.

Para cada teste, descubra por que ele continua verde antes de alterá-lo. Escreva o motivo em uma frase, como um comentário para quem o escreveu. Depois corrija o teste e mantenha o nome. Você mesmo pode plantar cada defeito, em uma cópia do código ou com `--show` e o nome dele no verificador.

Seu trabalho fica em [`practice/m11/silent-tests/start`](../stockroom/practice/m11/silent-tests/start). Confira a partir da pasta `stockroom`:

```bash
python practice/check.py m11/silent-tests
```

### 11. Dois comandos, uma função

`challenge-senior-03` · Dificuldade: média

Cerca de 45 minutos. Em `cli.py`, as funções `_receive` e `_remove` são quase iguais. A equipe quer uma só função para as duas, porque a próxima mudança teria de ser feita duas vezes.

Este desafio também confere código. A sua versão é `start/code/cli.py`, e a pasta `stockroom/stockroom` não muda.

1. Primeiro escreva os testes que tornam a refatoração segura, em `start/test_commands.py`. Eles descrevem o que cada comando faz hoje: o código de saída, a saída normal e a saída de erros, quando funciona e quando o estoque o recusa.
2. Depois junte as duas funções em passos pequenos. Execute sua suíte na sua versão após cada um:

```bash
python practice/check.py m11/command-refactor --run
```

O comportamento continua o mesmo, e o texto `now has` aparece só uma vez no arquivo. O verificador diz `the acceptance tests fail on your code` até que isso seja verdade. Depois, ele planta erros comuns nesse tipo de mudança.

Seu trabalho fica em [`practice/m11/command-refactor/start`](../stockroom/practice/m11/command-refactor/start). Confira a partir da pasta `stockroom`:

```bash
python practice/check.py m11/command-refactor
```

### 12. Muitas operações, uma resposta

`challenge-senior-04` · Dificuldade: difícil

Cerca de 45 minutos. `Stock` guarda os produtos em memória, e `SqliteStock` faz o mesmo em um banco de dados. As docstrings dos dois prometem as mesmas operações e os mesmos erros. Os exemplos pequenos passam, mas a loja diz que o banco fica errado "depois de um dia cheio". Ninguém sabe que situação causa isso.

Não tente adivinhar a situação. Escreva um teste que repita muitas operações nos dois estoques e os compare após cada uma:

- As operações são `receive` e `remove_all`, com vários produtos e quantidades diferentes.
- Após cada operação, os dois estoques têm os mesmos produtos.
- Quando um recusa um pedido, o outro o recusa com a mesma mensagem.
- As operações são escolhidas ao acaso, mas toda execução usa as mesmas.
- Quando o teste falha, a mensagem diz qual semente, qual passo e qual operação.

Depois pergunte se as suas operações são variadas o bastante. Os estoques ficam vazios? Ficam grandes? Há pedidos com muitos produtos?

Seu trabalho fica em [`practice/m11/random-operations/start`](../stockroom/practice/m11/random-operations/start). Confira a partir da pasta `stockroom`:

```bash
python practice/check.py m11/random-operations
```

## Navegação

[Guia](../docs/localized/README.pt-BR.md) · [Respostas](answers/README.pt-BR.md)
