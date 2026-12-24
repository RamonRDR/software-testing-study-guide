# Perguntas de entrevista técnica: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Outras respostas podem ser tão boas quanto esta. Use a rubrica para avaliar o que a sua tem.

## Junior

### Questão 1

Quando não vale a pena escrever um teste automatizado?

Pergunto o que aconteceria se o código quebrasse e com que frequência alguém vai executá-lo. Um teste custa tempo para escrever, ler e mudar. Ele vale a pena quando o código fica, muda ou pode errar sem que ninguém perceba. Por exemplo, a regra de que um produto precisa de reposição no ponto de reposição merece um teste: um sinal errado esconderia um produto, e ninguém veria. Um script que executo uma vez para renomear dez arquivos não precisa, porque olho os dez nomes depois. Também não testaria se o Python sabe somar dois números, porque esse código não é nosso. Quando decido não escrever um teste, digo como conferi o resultado, para que a decisão fique visível.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Cita um custo dos testes, além do benefício
- Decide pela consequência de um defeito e por quem o perceberia
- Dá um exemplo que merece um teste e um que não merece
- Diz como conferir o resultado quando não há teste

**Aula:** [Por que testar software](../../../modules/m00/why-test/README.pt-BR.md)

### Questão 2

O que faz um teste ser fácil de entender quando ele falha?

Quando um teste falha, leio primeiro o nome, depois a mensagem e, por último, o código. Por isso o nome deve dizer a situação e o resultado esperado, como `test_product_at_the_reorder_point_needs_restock`. O nome `test_restock_2` me obrigaria a abrir o arquivo. Dentro dele, separo três partes com linhas em branco: preparar os dados, fazer uma ação, conferir o resultado. Com uma ação por teste, uma falha aponta para uma regra. No `assert`, comparo o valor real com o esperado, para que o pytest mostre os dois. `assert product.quantity == 7` me conta que recebi 6, mas `assert ok` só me conta que algo era falso. Também deixo no teste os números que explicam o resultado, e tiro os outros.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Quer um nome com a situação e o resultado esperado
- Separa preparação, ação e verificação, com uma só ação
- Explica por que a comparação deve estar no `assert`
- Compara um exemplo bom com um ruim

**Aula:** [Preparar, agir, verificar](../../../modules/m01/arrange-act-assert/README.pt-BR.md), [Nomes que explicam o comportamento](../../../modules/m01/test-names/README.pt-BR.md)

### Questão 3

Como você escolhe entre uma comparação exata, uma aproximada e uma sem ordem em um teste?

Começo pelo que a regra promete. Quase sempre a resposta é exata, e `==` está certo: 10 unidades menos 3 são 7, e não quase 7. Em um número com fração, um cálculo correto pode variar nos últimos dígitos, porque o computador guarda uma aproximação. Aí uso `pytest.approx`, por exemplo quando 10 unidades, a 3 por dia, duram `pytest.approx(3.3333333)` dias. Em uma coleção, pergunto se a ordem faz parte da regra. A lista de produtos vem em ordem de SKU, então comparo listas. Se ninguém prometeu uma ordem, ordeno os dois lados antes de comparar. Evito uma comparação mais frouxa do que a regra. Conferir só o tamanho de uma lista passaria com os produtos errados, e ninguém olharia de novo.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Decide pelo que a regra promete, e não pelo que faz o teste passar
- Explica por que números com fração precisam de tolerância
- Pergunta se a ordem de uma coleção faz parte da regra
- Alerta para uma comparação frouxa demais, com um exemplo

**Aula:** [Comparar números e coleções](../../../modules/m01/comparing-values/README.pt-BR.md)

### Questão 4

A regra é: "Pedidos de 20 unidades ou mais têm entrega grátis." Como você escolhe os casos de teste?

Primeiro divido as entradas em grupos que devem se comportar igual: pedidos que pagam, pedidos com entrega grátis e quantidades sem sentido, como 0. Um caso de cada grupo é um começo. Depois olho os limites, porque é ali que as pessoas escrevem `>` em vez de `>=`. Então testo 19, que paga, e 20, que não paga. Com números inteiros, esses dois vizinhos mostram um erro em qualquer direção. No outro limite, testo 1, o menor pedido, e 0, que deve ser recusado. A regra não diz o que acontece com 0, então pergunto a quem decide, em vez de executar o código e copiar a resposta dele. Eu não acrescentaria 25, 30 e 40, porque repetem o mesmo grupo e encontrariam os mesmos defeitos que 20.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Cita os grupos, inclusive o das quantidades inválidas
- Testa 19 e 20 e diz qual engano eles encontram
- Percebe que a regra não cobre 0 e pergunta a quem decide
- Deixa de fora casos repetidos e diz por quê

**Aula:** [Da regra aos casos de teste](../../../modules/m02/from-rule-to-cases/README.pt-BR.md), [Partições de equivalência](../../../modules/m02/equivalence-partitions/README.pt-BR.md), [Valores-limite](../../../modules/m02/boundary-values/README.pt-BR.md)

### Questão 5

Quando você usa um teste parametrizado e quando escreve testes separados?

Parametrizo quando os passos são os mesmos e só os valores mudam. Por exemplo, as quantidades 0 e -1 devem ser recusadas com o mesmo erro, então uma função com dois casos basta. Cada caso é executado sozinho e tem seu próprio ID, então uma falha me diz qual valor quebrou. Um laço dentro de um teste pararia na primeira falha e esconderia as outras. Escrevo testes separados quando os passos ou o motivo são diferentes. Retirar unidades e recusar um pedido são duas regras, e cada uma merece um nome. Um sinal de alerta é um `if` dentro do teste parametrizado, como "se deve falhar, use `pytest.raises`". Aí há dois testes em uma função, e quem lê precisa descobrir que caminho cada caso segue. Eu dividiria.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Parametriza quando só os valores mudam
- Explica a vantagem sobre um laço: cada caso roda e relata sozinho
- Separa os testes de regras diferentes
- Reconhece lógica dentro do teste como um alerta

**Aula:** [Testes parametrizados](../../../modules/m02/parametrization/README.pt-BR.md)

### Questão 6

O que é uma propriedade em testes, e o que ela acrescenta aos testes com exemplos fixos?

Uma propriedade é algo que é verdade para toda entrada válida, e não só para um exemplo. Em um estoque, receber algumas unidades e depois retirar as mesmas devolve o mesmo produto. Não preciso escrever a quantidade esperada de cada caso, então um laço pode experimentar centenas de quantidades iniciais e de retiradas, inclusive algumas que eu não teria escolhido. É isso que ela acrescenta: muitas entradas a um custo baixo. Ela tem limites. Se `receive` e `remove` não fizessem nada, essa propriedade ainda valeria, então também mantenho alguns exemplos com resultado exato, como 10 mais 5 dá 15. Quando uma propriedade falha, a mensagem precisa mostrar a entrada, ou não consigo repetir a falha. E não copio a fórmula do código para o teste, porque os dois teriam o mesmo engano.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Define propriedade como algo verdadeiro para toda entrada válida
- Dá uma propriedade concreta de uma regra real
- Cita um defeito que a propriedade não encontraria, ou mantém exemplos exatos
- Diz que a entrada que falhou precisa estar visível

**Aula:** [Invariantes e raciocínio por propriedades](../../../modules/m02/invariants-and-properties/README.pt-BR.md)

### Questão 7

Quando você prepara os dados de teste com uma fixture e quando com uma função comum?

Uso uma fixture quando vários testes precisam do mesmo ponto de partida, ou quando algo precisa de limpeza no fim, como uma conexão com o banco. O teste a pede pelo nome, e o pytest dá uma nova a cada teste. Uso uma função comum, uma fábrica de dados, quando cada teste precisa de uma pequena variação. Por exemplo, `make_product(quantity=4, reorder_point=4)` tem valores padrão para o SKU e o nome, e mostra só os dois números que explicam o resultado. Com uma fixture fixa, esses números estariam em outro lugar, e quem lê teria de procurá-los. Se o resultado depende de um valor, escrevo esse valor no teste, mesmo quando ele é igual ao padrão. As duas trabalham juntas: uma fixture pode abrir a conexão, e a fábrica pode criar os produtos de cada teste.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Usa uma fixture para um ponto de partida comum ou para a limpeza
- Usa uma função quando cada teste precisa de uma variação
- Mantém no teste os valores que explicam o resultado
- Dá um exemplo de cada uma

**Aula:** [Sua primeira fixture](../../../modules/m03/first-fixture/README.pt-BR.md), [Fábricas de dados](../../../modules/m03/data-factories/README.pt-BR.md)

### Questão 8

Como você testa uma função que grava um arquivo?

Nunca deixo o teste gravar em um lugar fixo, porque ele poderia trocar um arquivo real e deixar dados para a próxima execução. Com a fixture `tmp_path`, o pytest dá a cada teste uma pasta nova e vazia. Para isso, a função precisa aceitar o caminho como argumento. Se não aceita, eu mudaria isso primeiro. Depois confiro o que o usuário precisa. Em uma função `save(stock, path)`, salvo um estoque, carrego o arquivo de novo e comparo os produtos. Uso um nome com acento, porque a codificação é um engano comum. Esse teste pode esconder um problema se `save` e `load` tiverem o mesmo engano, então outro teste lê o texto do arquivo e procura aquele nome. Também salvo duas vezes no mesmo caminho, para conferir que o segundo arquivo substitui o primeiro.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Usa uma pasta nova por teste e diz o que um lugar fixo causaria
- Pede um caminho que possa ser passado
- Confere o conteúdo, e não só que o arquivo existe
- Cita um caso fácil de esquecer, como acentos ou um segundo salvamento

**Aula:** [Arquivos temporários com tmp_path](../../../modules/m03/tmp-path/README.pt-BR.md)

## Mid-level

### Questão 9

O que é injeção de dependência, e como ela ajuda os testes? Ela tem um custo?

É quando uma função recebe o que precisa em vez de procurar. Em Python, isso pode ser um simples parâmetro. Por exemplo, `notify(stock, send, history, today)` recebe a função que envia a mensagem e a data. Um teste passa uma função que guarda em uma lista e uma data fixa, e não precisa de servidor de e-mail nem de patch. No programa, uma função curta lê as configurações e passa as reais. Isso separa a decisão, que tem muitos casos, da comunicação, que tem poucos. O custo é uma lista maior de parâmetros e mais uma função para ler. Por isso injeto o que é lento, muda sozinho ou tem efeito externo, como e-mail, relógio e rede. Eu não injetaria a regra que compara dois números: o teste pode usar a real.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Explica como receber em vez de procurar, sem precisar de biblioteca
- Mostra com um exemplo o que o teste passa
- Cita um custo
- Escolhe o que injetar por um critério

**Aula:** [Dependências como parâmetros](../../../modules/m04/dependencies-as-parameters/README.pt-BR.md)

### Questão 10

Quando você prefere um fake escrito à mão a um mock?

Prefiro um fake quando o teste precisa de memória: o que uma chamada guarda, outra precisa encontrar. A regra "um alerta por dia para cada produto" é um bom exemplo. O teste chama `notify` duas vezes no mesmo dia e espera uma mensagem, e depois uma vez no dia seguinte e espera outra. Um histórico fake, com um conjunto de pares de produto e dia, faz isso em poucas linhas, e o teste confere resultados. Com um mock, eu teria de programar cada resposta, e o teste repetiria o que eu acredito sobre o código. Prefiro um mock quando a própria chamada é o contrato, por exemplo que a mensagem saiu exatamente uma vez com este assunto, ou para causar um erro com `side_effect`. O risco de um fake é ficar diferente do real, então executo os mesmos testes de contrato nos dois.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Escolhe um fake quando as chamadas dependem umas das outras
- Dá um caso em que um mock é a melhor escolha
- Explica como um mock pode repetir a implementação
- Cita o risco do fake e uma proteção contra ele

**Aula:** [Fakes escritos à mão](../../../modules/m04/hand-written-fakes/README.pt-BR.md), [Objetos mock e verificação de chamadas](../../../modules/m04/mock-objects/README.pt-BR.md)

### Questão 11

Alguém reorganizou um módulo sem mudar o que ele faz, e 40 testes falharam. O que isso diz a você, e o que você faz?

Isso sugere que os testes conhecem como o código funciona, e não só o que ele promete. Primeiro confiro a afirmação, porque a mudança pode ter quebrado algo: comparo alguns resultados visíveis de antes e depois. Se forem iguais, leio algumas falhas. Em geral, elas dizem coisas como "esperava uma chamada a `_load`", que é um passo interno. Eu não consertaria 40 mocks um por um, porque a próxima mudança os quebraria de novo. Escreveria poucos testes em torno do comportamento, como "depois deste pedido, o estoque tem 7 unidades", com as regras reais e dublês só na fronteira: e-mail, rede, relógio. Depois planto alguns defeitos, vejo que os testes novos os encontram e excluo os antigos. Faria isso em uma mudança separada da reorganização, para que cada uma seja fácil de revisar.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Confere primeiro se o comportamento realmente não mudou
- Identifica testes presos à implementação
- Propõe testes do comportamento visível, com dublês só na fronteira
- Tem um modo de mostrar que nenhuma proteção se perde

**Aula:** [Quando há mocks demais](../../../modules/m04/too-many-mocks/README.pt-BR.md)

### Questão 12

Seus testes rápidos usam um banco de dados fake. Como você sabe que o fake se comporta como o real?

Eu não confio: verifico com testes de contrato. Um contrato é o que o resto do código espera do armazenamento: quais métodos existem, o que devolvem e quais erros geram. Escrevo esses testes uma vez e os executo nos dois, com uma fixture parametrizada que cria o fake ou o armazenamento real em SQLite. Por exemplo, acrescentar o mesmo SKU duas vezes deve gerar `ValueError`, e um SKU desconhecido deve gerar `UnknownProduct`. Se o fake aceitasse o SKU repetido, um defeito passaria em todos os testes rápidos e só apareceria para o usuário. O contrato só cobre o que escrevi nele. Por isso, quando um defeito escapa por causa de uma diferença, acrescento esse caso ao contrato. O que só o banco tem, como salvar em um arquivo e as restrições, precisa dos seus próprios testes de integração.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Descreve um conjunto de testes que roda nas duas implementações
- Inclui os erros no contrato, e não só os bons resultados
- Dá uma diferença concreta e a consequência dela
- Diz o que o contrato não cobre

**Aula:** [Contratos entre camadas](../../../modules/m05/contract-between-layers/README.pt-BR.md)

### Questão 13

Como você divide os testes de uma funcionalidade nova entre unitários e de integração?

Escrevo do que tenho medo, e cada medo mostra o seu nível. Imagine uma rota nova da API que retira unidades. A regra tem muitos casos: 0 unidades, 1, o estoque inteiro, uma unidade a mais. Eles são executados na memória como testes unitários, rápidos e com uma falha que aponta para uma linha. A rota tem outro risco: a tradução. Uma recusa vira 409 e um produto desconhecido vira 404? Um teste de integração para cada resposta basta, sem repetir todas as quantidades. Um terceiro risco é a mudança não ser salva, e aí uso um arquivo de banco real. Termino com muitos testes unitários e poucos de integração, mas o número é um resultado, e não uma meta. Se a regra fosse trivial e as consultas difíceis, eu teria mais testes de integração do que unitários.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Parte dos riscos, e não de uma proporção fixa
- Põe os muitos casos da regra no nível unitário
- Cita um risco que só um teste de integração consegue ver
- Evita repetir os mesmos casos em dois níveis

**Aula:** [Escolher o nível do teste](../../../modules/m05/choosing-the-level/README.pt-BR.md), [Testar uma API pequena](../../../modules/m05/api-tests/README.pt-BR.md)

### Questão 14

O que torna um teste de integração confiável?

Ele é confiável quando só uma mudança no código pode mudar o resultado. Então procuro tudo o mais que poderia fazer isso. Os dados compartilhados vêm primeiro: cada teste recebe o seu próprio banco em uma pasta temporária, com poucas linhas conhecidas, e a ordem deixa de importar. Depois o relógio: passo uma data fixa, porque um teste que pergunta a data de hoje duas vezes pode falhar à meia-noite. Depois a rede: troco a chamada a outro computador por uma função que controlo. As conexões precisam ser fechadas no fim, também quando o teste falha, ou o Windows não deixa apagar o arquivo. Se um teste ainda é lento, eu o marco, para deixá-lo de fora enquanto programo, mas ele roda antes de cada entrega. Para conferir tudo isso, executo os testes na ordem inversa e um deles sozinho.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Cita pelo menos duas fontes de variação: dados, relógio, rede
- Diz como controlar cada uma
- Fecha os recursos, também depois de uma falha
- Confere a independência mudando a ordem ou executando um sozinho

**Aula:** [Testes de integração rápidos e confiáveis](../../../modules/m05/reliable-integration/README.pt-BR.md), [Um banco SQLite isolado](../../../modules/m05/sqlite-isolation/README.pt-BR.md)

### Questão 15

Um usuário relata: "Às vezes o estoque fica errado depois de uma importação." O que você faz antes de mudar qualquer código?

Transformo o relato em passos que falham sempre. Pergunto três coisas: o que entrou, com o arquivo exato; o que saiu, com o número errado; e o que deveria ter saído. "Às vezes" significa que falta alguma entrada no relato, então comparo um arquivo que funcionou com um que não funcionou. Talvez só um deles tenha um SKU repetido ou tenha vindo de outro programa. Também leio o log daquele dia. Depois importo o arquivo real em um banco novo. Quando falha, eu o reduzo: tiro metade das linhas e executo de novo, até restarem duas ou três linhas, todas necessárias. Esse caso pequeno vira o teste de regressão. Se não consigo reproduzir, digo isso e acrescento um registro de log que ajudaria da próxima vez. Não adivinho uma correção.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Pede a entrada exata, o resultado e o resultado esperado
- Trata o "às vezes" como uma entrada que falta e procura a diferença
- Reduz o caso até que cada parte seja necessária
- Diz o que fazer quando o defeito não se reproduz

**Aula:** [Reproduzir um defeito](../../../modules/m06/reproducing-a-defect/README.pt-BR.md), [Reduzir o caso que falha](../../../modules/m06/reducing-the-case/README.pt-BR.md)

### Questão 16

Os testes devem conferir mensagens de log?

Só algumas. A maioria dos registros são anotações para quem investiga, e um teste do texto deles falharia a cada mudança de redação. Testo um registro quando alguém depende dele, sobretudo quando é o único sinal de um problema. No nosso serviço de alertas, `notify` devolve uma lista vazia quando não há nada para enviar e também quando o servidor de e-mail recusa a mensagem. Só o log mostra a diferença, e a equipe o acompanha. Então testo que uma entrega que falhou escreve um registro de nível `ERROR` com o SKU. Uso `caplog` e confiro o nível e a parte importante, não a frase completa. Também confiro que um dia normal não escreve erro, porque um alarme que sempre toca é ignorado. Se muitos testes precisam do log para saber o que houve, talvez a função deva devolver mais informação.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Testa só os registros dos quais alguém depende
- Dá um caso em que o log é o único sinal
- Confere o nível e a parte importante, não a frase inteira
- Cita o custo de testar todas as mensagens

**Aula:** [Logs e saída capturada](../../../modules/m06/logs-and-captured-output/README.pt-BR.md)

## Senior

### Questão 17

Quem gerencia a equipe quer bloquear toda mudança com menos de 90% de cobertura. O que você responde?

Primeiro perguntaria qual problema queremos resolver, provavelmente defeitos que chegam aos usuários. A cobertura ajuda em uma direção: uma linha que nenhum teste executou com certeza não está protegida. O contrário não vale. Posso mostrar com um exemplo pequeno: um teste que chama `days_left(cable, 5)` e não confere nada dá cobertura total e continua passando se o resultado estiver errado. Com um limite fixo, pessoas sob pressão escrevem exatamente testes assim. Então eu proporia outra coisa. Mostrar a cobertura das linhas mudadas em cada revisão e pedir um motivo quando falta um desvio importante. Nas regras que custam dinheiro quando falham, plantar alguns defeitos por mês e ver quais sobrevivem. Se ainda quiserem um número, eu aceitaria a regra de que a cobertura não cai, e avaliaria depois de três meses se menos defeitos escaparam.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Pergunta pelo objetivo por trás do número
- Explica o que cobertura baixa e alta provam e não provam
- Prevê como um limite fixo muda o que as pessoas fazem
- Oferece uma alternativa que se possa medir

**Aula:** [Cobertura de linhas e desvios](../../../modules/m07/line-and-branch-coverage/README.pt-BR.md), [O que a cobertura não prova](../../../modules/m07/what-coverage-misses/README.pt-BR.md)

### Questão 18

Na sua equipe nova, as pessoas executam o CI de novo até ficar verde. Como você muda isso?

O hábito existe porque funciona no curto prazo, então eu mostraria o custo antes de pedir disciplina. Durante duas semanas, anotamos cada falha que sumiu com uma nova execução: qual teste, qual mensagem. Em geral, poucos testes causam a maioria. Eu pegaria o pior e procuraria a causa junto com a equipe: relógio, acaso, ordem de um conjunto, estado compartilhado, tempo limite curto. Por exemplo, se a mensagem mostra duas datas, passamos uma data fixa e buscamos uma falha que se repita. Às vezes a causa é um defeito real do programa, e esse exemplo convence mais do que qualquer regra. Um teste que não conseguimos consertar nesta semana sai da execução obrigatória, com responsável e data, para que o vermelho volte a significar algo. Aí o acordo é simples: executar de novo pode, mas só com o registro da causa ou uma tarefa para encontrá-la.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Reúne evidência de quais testes são instáveis
- Procura a causa de cada um, com um exemplo de como confirmá-la
- Considera que o defeito pode estar no próprio programa
- Trata do hábito da equipe, e não só dos testes

**Aula:** [Testes instáveis](../../../modules/m07/flaky-tests/README.pt-BR.md)

### Questão 19

Você herda uma suíte de 800 testes verdes. Como descobre se ela é boa?

O número 800 diz pouco, então faço três perguntas e respondo a cada uma com algo que executei. Primeiro, o que ela encontra? Escolho as cinco regras mais importantes, planto um ou dois defeitos pequenos em cada uma, como `<` no lugar de `<=`, e conto os sobreviventes. Também leio os últimos dez defeitos que chegaram aos usuários e pergunto por que nenhum teste os viu. Segundo, quanto ela custa? Meço os testes mais lentos e olho as últimas mudanças: se uma regra mudou e 30 testes tiveram de mudar, isso é um custo. Terceiro, as pessoas confiam nela? Executo na ordem inversa e vejo quantas vezes o CI falhou sem defeito. O resultado não é uma nota. É uma lista curta de decisões, por exemplo: reforçar as regras de desconto, juntar os testes repetidos do importador e consertar primeiro dois testes instáveis.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Mede quais defeitos a suíte encontra, plantados ou reais
- Olha o custo em tempo e em manutenção
- Olha a confiança: ordem, testes instáveis, falhas sem defeito
- Termina com decisões, e não com um só número

**Aula:** [Avaliar a saúde de uma suíte](../../../modules/m07/suite-health/README.pt-BR.md), [Avaliar a suíte com defeitos plantados](../../../modules/m07/planted-defects/README.pt-BR.md)

### Questão 20

Você precisa mudar uma função de 300 linhas que não tem testes, e ninguém lembra por que ela funciona assim. Como você procede?

Não começo limpando a função. Primeiro pergunto o que exatamente precisa mudar, para proteger essa parte e não as 300 linhas. Depois registro o que ela faz hoje, com testes de caracterização: chamo com uma entrada, comparo com algo absurdo, como `"?"`, e copio a resposta real para o teste. Escolho as entradas lendo cada `if`, e a cobertura de desvios me mostra os caminhos que faltam. Se a função grava em um banco ou envia e-mail, procuro antes a menor mudança que me deixe passar isso como parâmetro. Algumas respostas vão parecer erradas. Anoto e pergunto, mas não corrijo no mesmo passo, porque alguém pode depender delas. Com os testes verdes, faço mudanças pequenas na estrutura, executo-os depois de cada uma e só então acrescento o comportamento novo, em um commit próprio, com um teste próprio.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Limita a proteção à parte que vai mudar
- Registra o comportamento atual antes de qualquer mudança
- Não corrige em silêncio um comportamento estranho
- Separa a mudança de estrutura do comportamento novo

**Aula:** [Testar código legado](../../../modules/m08/legacy-code/README.pt-BR.md), [Refatorar com testes](../../../modules/m08/refactoring-with-tests/README.pt-BR.md)

### Questão 21

Um produto não tem testes automatizados e entra em uso em duas semanas. Por onde você começa?

Começo com uma hora com as pessoas que conhecem o produto, e não com o código. Juntos, listamos o que pode dar errado e damos a cada linha dois valores, alto, médio ou baixo: o impacto e a probabilidade, com um fato por trás. Em uma loja, "um pedido é cobrado duas vezes" tem impacto alto, e o código do pagamento mudou na semana passada. "A página de ajuda tem um logotipo antigo" pode esperar. Para as cinco primeiras linhas, escolho o teste mais barato que veria o problema: um unitário para um cálculo, um de integração para dados que precisam ser salvos. Também quero um teste que percorra o caminho mais importante do início ao fim, e a suíte no CI desde o primeiro dia. O que fica de fora é escrito com um motivo, para que a decisão seja da equipe. Eu não prometeria um número de cobertura em duas semanas.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Ordena o trabalho por impacto e probabilidade, com base em fatos
- Inclui as pessoas que conhecem o negócio
- Escolhe o nível de cada teste pelo risco
- Escreve o que fica de fora, e por quê

**Aula:** [Uma estratégia de testes por risco](../../../modules/m08/risk-based-strategy/README.pt-BR.md)

### Questão 22

Você usa desenvolvimento guiado por testes? Quando ele ajuda e quando não ajuda?

Uso quando consigo dizer o próximo resultado antes de escrever o código. Uma regra de desconto é ideal: 9 unidades dão 0 por cento, 10 dão 5. Escrevo um caso, vejo-o falhar pelo motivo que espero, escrevo o código mais simples e arrumo enquanto os testes estão verdes. Isso me ajuda de duas formas. O passo vermelho prova que o teste consegue falhar, e os passos pequenos mostram cedo um caso que falta, como o que acontece com exatamente 50 unidades. Também funciona bem para um defeito, porque o teste vem do relato. Ajuda menos quando estou explorando, por exemplo com uma biblioteca que não conheço. Aí experimento em um script pequeno, jogo fora e recomeço com um teste. Não exijo isso de todos. O que peço é que cada mudança chegue com um teste que alguém viu falhar.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Descreve os três passos e a finalidade do vermelho
- Dá uma situação em que ele ajuda
- Dá uma situação em que ele ajuda menos, e o que fazer então
- Mostra critério, em vez de uma regra fixa para todos

**Aula:** [O ciclo do TDD](../../../modules/m08/tdd-cycle/README.pt-BR.md)

### Questão 23

O que você executa em cada pull request e o que executa com menos frequência?

Em cada pull request executo o que pode dizer "não junte isto" com rapidez e confiança: os testes unitários, os de integração com um banco local e os sistemas que atendemos. Coloco os rápidos primeiro e quero uma resposta em cerca de dez minutos, porque depois disso as pessoas param de esperar. Tudo nessa execução precisa ser repetível. Um teste que chama um serviço na internet não cabe aqui, porque a falha dele não diz nada sobre a mudança. Com menos frequência, por exemplo a cada noite, executo o que é lento ou depende de outros: defeitos plantados por uma ferramenta, a suíte na ordem inversa, uma chamada real ao fornecedor. Alguém precisa ler o resultado dessas execuções, ou elas não servem para nada. Se uma execução noturna encontra um defeito duas vezes na mesma área, procuro um teste mais rápido que o encontre no pull request.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Dá um critério: rápido, confiável e ligado à mudança
- Deixa fora da execução obrigatória o que depende de outros sistemas
- Dá exemplos para a execução menos frequente e diz quem lê o resultado
- Considera o tempo que as pessoas esperam

**Aula:** [A suíte no CI](../../../modules/m08/suite-in-ci/README.pt-BR.md), [Testes de integração rápidos e confiáveis](../../../modules/m05/reliable-integration/README.pt-BR.md)

### Questão 24

Quando você exclui um teste, e como defende essa decisão?

Excluo um teste em dois casos: a regra que ele confere não existe mais, ou outro teste encontra todos os defeitos que ele encontra. Um teste vermelho não é motivo. Se a regra mudou de propósito, atualizo o teste, e se não sei por que ele falha, investigo primeiro. Por exemplo, uma suíte tinha um teste que recebia 5 unidades e outro que recebia 6. É o mesmo tipo de entrada, então fiquei com o mais claro. Um teste com 1 unidade ficaria, porque é um limite. Para defender a decisão, digo qual é a regra e qual teste ainda a protege. Planto alguns defeitos antes e depois e mostro que os mesmos são encontrados. Isso só é evidência para aqueles defeitos, então leio a regra também. O motivo vai na mensagem do commit, onde a próxima pessoa vai procurá-lo.

**Rubrica.** Dê a cada linha 0 (ausente), 1 (em parte) ou 2 (clara, com um motivo ou um exemplo).

- Cita motivos válidos: a regra acabou ou a proteção é repetida
- Recusa excluir um teste só porque está vermelho
- Mostra evidência de que a proteção continua, e o limite dela
- Registra o motivo para a próxima pessoa

**Aula:** [Manter e remover testes](../../../modules/m08/test-maintenance/README.pt-BR.md)

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar às perguntas](../README.pt-BR.md)
