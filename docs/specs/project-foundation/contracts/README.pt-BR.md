# Contratos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Nenhuma integração está ativa.

## Manifesto do currículo

O [manifesto](../../../../curriculum/manifest.json) é o inventário planejado, conferido com o seu [schema](../../../../schemas/curriculum-manifest.schema.json).

- Os IDs das entradas seguem `mNN.semantic-slug` e não mudam com títulos ou traduções.
- A ordem é a de navegação. Os pré-requisitos só apontam para módulos e entradas anteriores, então ciclos são impossíveis.
- Títulos e objetivos existem em `en`, `pt-BR` e `es`, com o mesmo número de objetivos.
- Um caminho planejado ainda não pode existir. Uma entrada publicada precisa dos três arquivos, e uma aula publicada também precisa da estrutura fixa de seções.

## Referência

Doze categorias com 100 entradas no total. O [validador](../../../../scripts/reference.py) confere cada página publicada:

- As entradas têm os mesmos quatro campos, nesta ordem: finalidade, assinatura, exemplo e aula.
- O título de uma entrada é o nome a consultar. O código em um título é o mesmo nos três idiomas.
- Todo exemplo é um trecho de um arquivo da pasta `stockroom`, ou um comando com a saída real. As últimas seções executam os exemplos e levam ao guia.
- A aula é uma aula publicada deste guia, no mesmo idioma.

## Stockroom

O [Stockroom](../../../../stockroom/stockroom/rules.py) 0.4.0 tem estes módulos:

- `rules`: `Product`, `receive`, `remove` e `needs_restock`. Eles devolvem um produto novo e nunca alteram o original.
- `stock`: `Stock` guarda vários produtos e muda no próprio objeto. `remove_all` retira unidades de todos os produtos pedidos ou de nenhum.
- `orders`: `decide_order` devolve `"ship"`, `"hold"`, `"backorder"` ou `"reject"`.
- `forecast`: `days_left` devolve quantos dias o estoque dura.
- `storage`: `save` e `load` guardam um estoque em um arquivo JSON.
- `importer`: `read_products` devolve as linhas boas de um arquivo CSV e um problema para cada linha ruim.
- `database`: `SqliteStock` tem as operações e os erros de `Stock`, e `SqliteHistory` lembra os alertas. Quem chama abre e fecha a conexão.
- `alerts`: `notify` recebe tudo de que precisa. `daily_alert` encontra sozinha o comprador, a função de e-mail e a data.
- `mail`: `send_mail` precisa de `STOCKROOM_MAIL_HOST`. Nenhuma aula ou teste chama um servidor real.
- `references`: `new_reference` depende da data e do acaso, e os dois podem ser passados como parâmetro.
- `cli`: `main` devolve 0, ou 1 quando o estoque recusa o comando. O `argparse` termina com 2 quando o uso está errado.
- `api`: `create_app` responde 404 para um SKU desconhecido, 409 para estoque insuficiente e 422 para dados inválidos. É o único módulo que precisa do FastAPI.
- `purchasing`: `boxes_to_order` devolve as caixas inteiras que levam um produto até a quantidade desejada.
- `labels`: `label` mantém os casos estranhos de um sistema antigo. Os testes dela registram esses casos.

Tipos inválidos geram `TypeError`, valores inválidos geram `ValueError`, retirar mais do que o estoque gera `InsufficientStock`, e um SKU que não está no estoque gera `UnknownProduct`. Os próximos sprints ampliam este contrato por versão.

## Aulas e prática

O M00 define o formato das aulas dos outros módulos. O [validador](../../../../scripts/lesson_code.py) e o [teste das aulas](../../../../runtime_tests/test_lessons.py) conferem esse formato.

- Os blocos de código são iguais nos três idiomas.
- Um bloco que começa com `# practice/...`, `# tests/...` ou `# pyproject.toml` é cópia exata desse arquivo na pasta `stockroom`.
- Um bloco que começa com `# from` e um caminho mostra um trecho desse arquivo.
- Um bloco de texto que começa com `$ python` mostra um comando e a saída real dele, e um bloco `pycon` é uma sessão real de Python. O CI executa os dois. A comparação ignora os tempos, a largura das linhas de separação e as linhas que só sublinham código com `^`, porque mudam com o sistema e com a versão de correção do Python 3.12.
- Os comandos são executados na pasta `stockroom`.
- As respostas de um módulo ficam em `modules/mNN/answers`, com um título por aula.

Um exercício fica em `stockroom/practice/mNN/slug`, com `start` e `solution`. Os defeitos plantados dele vêm do [catálogo comum](../../../../stockroom/practice/defects.json) ou do `defects.json` do módulo: cada um substitui um trecho que aparece exatamente uma vez em um arquivo do Stockroom. O exercício com `anyOrder` também precisa passar do último teste para o primeiro. O [verificador](../../../../stockroom/practice/check.py) exige uma suíte que passe no código correto, sem testes pulados, e que falhe com cada defeito.

## Projetos

Cada projeto tem uma página em `projects/slug` e uma página de solução separada em `projects/slug/solution`. O [validador](../../../../scripts/projects.py) confere as dez seções da página, a rubrica, os links entre enunciado e solução e o código, como nas aulas. Os arquivos de prática ficam em `stockroom/practice/m09/slug`.

Duas opções do verificador servem aos projetos:

- `code`: a pessoa também altera um módulo do Stockroom, em `start/code`. Os testes fixos em `acceptance` e a suíte dela precisam passar nesse código. Os defeitos plantados sempre usam o código original.
- `hashSeeds`: a suíte também precisa passar uma vez com cada um destes valores de `PYTHONHASHSEED`, que mudam a ordem dos conjuntos.

## Avaliações

Os arquivos JSON em [assessments](../../../../assessments/quizzes.json) são a fonte dos 36 quizzes, 12 desafios, 24 perguntas e 3 simulados de entrevista. O [script](../../../../scripts/assessments.py) confere quantidades, níveis, IDs, idiomas e links de aulas, e escreve as páginas em `quizzes`, `challenges` e `interviews`. O CI falha quando uma página difere dos dados.

- IDs como `quiz-junior-01` nunca mudam. A senioridade, a dificuldade e as aulas são campos separados.
- Um quiz tem uma escolha por letra, um valor verdadeiro ou falso, ou uma linha de texto exato. Um quiz com código também tem uma conferência: o CI a executa e compara a saída.
- As respostas ficam sempre em uma página separada, com link no enunciado: a resposta com o motivo, a solução com a explicação ou a resposta-modelo com a rubrica.

## Learning Hub

Um site usa um único commit aprovado, com um lock que ele mesmo guarda. O [contrato](../../../../integration/contract.json) lista os arquivos de dados e os caminhos congelados, a [página de entrega](../../../learning-hub/handoff.pt-BR.md) tem as regras, e o [consumidor de referência](../../../../scripts/consumer.py) as aplica. O CI confere que ele recusa cada caso inválido.
