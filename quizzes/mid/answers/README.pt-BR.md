# Quiz Mid-level: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Questão 1

**Resposta:** `0 0`

Ninguém configurou `history.was_sent`, então ele devolve outro `Mock`, que conta como verdadeiro. Para a função, o alerta já foi enviado, e nada sai. A resposta `1 1` exige `history.was_sent.return_value = False`.

**Aula:** [Objetos mock e verificação de chamadas](../../../modules/m04/mock-objects/README.pt-BR.md)

## Questão 2

**Resposta:** a) Um spy, porque anota as chamadas e o teste lê as anotações

`send` anota como foi chamada, e o teste olha as anotações depois: isso é um spy. Um mock responderia ele mesmo à pergunta, com uma verificação como `assert_called_once_with`. Um stub só daria ao código uma resposta fixa, e ninguém olharia as chamadas dele.

**Aula:** [Tipos de dublês](../../../modules/m04/kinds-of-doubles/README.pt-BR.md)

## Questão 3

**Resposta:** d) `"stockroom.cli.read_products"`

A linha `from ... import` criou um segundo nome em `cli.py`, e é lá que `_import` procura a função. Um patch em `stockroom.importer`, onde a função foi escrita, muda só o primeiro nome, e o comando continuaria a ler o arquivo.

**Aula:** [Onde aplicar o patch e autospec](../../../modules/m04/where-to-patch/README.pt-BR.md)

## Questão 4

**Resposta:** Verdadeiro

O teste escolhe as duas coisas que mudam: a data e a semente. Dois objetos `random.Random(7)` partem do mesmo ponto e dão o mesmo primeiro número. Com um só objeto para as duas chamadas seria diferente, porque a segunda chamada pegaria o número seguinte.

**Aula:** [Controlar tempo e aleatoriedade](../../../modules/m04/controlling-time/README.pt-BR.md)

## Questão 5

**Resposta:** b) Receber unidades e depois lê-las com uma segunda conexão ao arquivo

Sem o bloco `with`, ninguém salva a mudança. A conexão que a fez ainda a vê, então um teste que lê com a mesma conexão passa. Só outra conexão com o mesmo arquivo vê o que foi mesmo salvo. A regra em si está certa, então mais casos de `rules.receive` não ajudam.

**Aula:** [Escolher o nível do teste](../../../modules/m05/choosing-the-level/README.pt-BR.md), [Um banco SQLite isolado](../../../modules/m05/sqlite-isolation/README.pt-BR.md)

## Questão 6

**Resposta:** `10`

O cabo vai de 10 para 6, e então o mouse recusa, porque tem só 3 unidades. O erro sai do bloco `with`, e o rollback desfaz a mudança do cabo. A resposta 6 estaria certa sem a transação.

**Aula:** [Transações e restrições](../../../modules/m05/transactions-and-constraints/README.pt-BR.md)

## Questão 7

**Resposta:** a) O valor de retorno 1, a mensagem em `err` e nada em `out`

`main` captura `InsufficientStock`, imprime a mensagem em `sys.stderr` e devolve 1. A saída fica vazia, então um script que a salva não mistura um erro com dados. O código 2 é do `argparse`, para um comando com uso errado, e este comando está bem escrito.

**Aula:** [Testar uma linha de comando](../../../modules/m05/command-line-tests/README.pt-BR.md)

## Questão 8

**Resposta:** c) Dois produtos e dois problemas

A quantidade `three` não é um número inteiro, e o segundo `CAB-001` é um SKU repetido: dois problemas. O primeiro cabo e o teclado são bons, porque 0 unidades é uma quantidade válida. A função só gera `ValueError` quando as colunas do arquivo estão erradas.

**Aula:** [Arquivos e importação de CSV](../../../modules/m05/files-and-csv/README.pt-BR.md)

## Questão 9

**Resposta:** `422`

A requisição tem dois problemas: o SKU não existe, e a quantidade não é válida. O FastAPI confere os dados antes de executar a nossa função, então ninguém procura o SKU, e a resposta não é 404. Para testar o 404, envie uma quantidade válida: uma coisa inválida de cada vez.

**Aula:** [Testar uma API pequena](../../../modules/m05/api-tests/README.pt-BR.md)

## Questão 10

**Resposta:** d) Na primeira exceção: um `TypeError`, porque faltam campos

O texto é um JSON válido e é uma lista, então as primeiras linhas funcionam. `Product(**item)` falha com `TypeError`, porque faltam o nome e os dois números. O código captura esse erro e o explica com `from error`. A última exceção diz o que o programa informou, e a origem está acima dela.

**Aula:** [Ler um traceback](../../../modules/m06/reading-tracebacks/README.pt-BR.md)

## Questão 11

**Resposta:** a) Porque o Git troca os arquivos a cada passo, e um commit antigo não teria o teste

O Git troca os arquivos da pasta pelos do commit que está conferindo. Se o teste estivesse em um commit recente, ele não existiria nos mais antigos, e lá o comando falharia pelo motivo errado. Um arquivo que não está em nenhum commit, o Git deixa onde está.

**Aula:** [Encontrar o commit com git bisect](../../../modules/m06/bisecting-history/README.pt-BR.md)

## Questão 12

**Resposta:** Falso

O mouse vem primeiro e recusa logo, então a versão antiga nem toca no cabo, e o teste passa com o defeito. O cabo precisa vir primeiro: as unidades dele saem, e depois o mouse recusa. Ver o teste falhar antes da correção teria mostrado o engano.

**Aula:** [Testes de regressão](../../../modules/m06/regression-tests/README.pt-BR.md), [Reduzir o caso que falha](../../../modules/m06/reducing-the-case/README.pt-BR.md)

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
