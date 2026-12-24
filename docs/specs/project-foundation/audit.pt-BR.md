# Auditoria

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Conferido localmente em 23/12/2026 com Python 3.12.3 no Linux:

- O validador da fundação, o validador do currículo e os testes unitários passam, só com a biblioteca padrão.
- A suíte do Stockroom passa com pytest 9.2.0 e pytest-cov 7.1.0 do lock com hashes, na ordem do arquivo e na ordem inversa, com cobertura total de desvios.
- O smoke acusa um defeito plantado nas regras, um teste que depende da ordem, um teste pulado e uma contagem errada.

Repositório conferido por leitura no mesmo dia: público, MIT, `main` em `b372891`, só squash, exclusão automática de branches mescladas, secret scanning e push protection ligados. O ruleset `main protection` (30372933) está ativo e sem bypass; exige PR, conversas resolvidas e histórico linear, e bloqueia exclusão e force push.

Este registro não verifica: Windows, os checks obrigatórios e o Codex Review. A evidência deles fica no PR.

## Sprint 2

Conferido localmente em 23/12/2026 com Python 3.12.3 no Linux:

- Todos os comandos e sessões de Python do M00 foram executados, e a saída é igual à do texto, sem considerar os tempos.
- As soluções encontram todos os defeitos plantados dos seus exercícios, e a suíte do próprio projeto encontra os seis do catálogo.
- Os três starts se comportam como documentado: dois não têm testes coletados, e um não encontra nenhum dos dois defeitos.
- A atividade do ciclo diário foi feita à mão: o teste previsto falhou, passou depois que a mudança foi desfeita, e nenhuma mudança sobrou.

Este registro não verifica: os comandos de PowerShell da aula de ambiente, o Windows e o Codex Review. Os dois últimos ficam no PR. Os defeitos plantados mostram o que uma suíte detecta, não que ela está completa.

## Sprint 3

Conferido localmente em 23/12/2026 com Python 3.12.3 no Linux:

- Todos os comandos e sessões de Python do M00 ao M03 foram executados, e a saída é igual à do texto, sem considerar os tempos.
- Os comandos também foram executados com o Python 3.12.13, que sublinha mais código em um traceback do que o 3.12.3. O teste das aulas ignora essas linhas.
- As soluções encontram todos os defeitos plantados dos seus exercícios, e a suíte do próprio projeto encontra os 32 dos catálogos.
- Essa última conferência achou uma lacuna na suíte: nenhum teste percebia acentos gravados como códigos. Um teste foi acrescentado.
- Os três módulos foram escritos separadamente e depois lidos em conjunto em inglês. As traduções foram lidas por amostra.

Este registro não verifica: os comandos de PowerShell sobre código de saída do M01, o Windows e o Codex Review. Os dois últimos ficam no PR. Duas afirmações do M03 sobre as pastas temporárias do pytest vêm da documentação dele e não foram testadas.

## Sprint 4

Conferido localmente em 24/12/2026 com Python 3.12.3 e 3.12.13 no Linux:

- Todos os comandos e sessões de Python do M00 ao M06 foram executados com as duas versões, e a saída é igual à do texto.
- As soluções encontram todos os defeitos plantados dos seus exercícios, e a suíte do próprio projeto encontra os 59 dos catálogos.
- O script da aula de bisect e a primeira busca dele têm testes que rodam em uma pasta temporária.
- Os três módulos foram escritos separadamente e depois lidos em conjunto em inglês. As traduções foram lidas por amostra.

O CI não compara: as sessões do pdb e a saída do `git bisect`, copiadas de execuções reais com caminhos encurtados e só as linhas que importam. Este registro não verifica: o Windows e o Codex Review, que ficam no PR.

## Sprint 5

Conferido localmente em 24/12/2026 com Python 3.12.3 e 3.12.13 no Linux:

- Todos os comandos e sessões de Python do M00 ao M08, e todos os comandos do M10, foram executados com as duas versões, e a saída é igual à do texto.
- As soluções encontram todos os defeitos plantados dos seus exercícios, e a suíte do próprio projeto encontra os 72 dos catálogos.
- Cada exemplo da referência é um trecho de um arquivo ou um comando real. O CI não executa os comandos escritos como comentário dentro de um trecho.
- Os dois módulos e a referência foram escritos separadamente e depois lidos em conjunto em inglês. As traduções foram lidas por amostra.
- O README listava M01 a M03 duas vezes desde o Sprint 4. Isso foi corrigido, e agora o validador recusa uma entrada repetida, ausente ou fora do lugar.

O CI não compara as saídas de `--durations`, porque os tempos mudam. O start do exercício de teste instável não é executado, porque só falha às vezes. Este registro não verifica: o Windows e o Codex Review, que ficam no PR.

## Sprint 6

Conferido localmente em 24/12/2026 com Python 3.12.3 e 3.12.13 no Linux:

- Todos os comandos dos projetos e das soluções foram executados com as duas versões, e a saída é igual à do texto.
- As soluções encontram todos os defeitos plantados dos 8 projetos e 12 desafios. A suíte do próprio projeto encontra os 131 dos catálogos, depois de seis testes novos para detalhes que ela não percebia.
- O código dos quizzes foi executado, e cada saída concorda com a resposta publicada.
- Os projetos, desafios e avaliações foram escritos separadamente e depois lidos em conjunto em inglês. As traduções foram lidas por amostra.

O que as conferências não provam: a qualidade de uma resposta a uma pergunta ou entrevista, que depende da rubrica e da pessoa, e o tempo de cada projeto, que é uma estimativa. O CI não executa as extensões dos projetos. Este registro não verifica: o Windows e o Codex Review, que ficam no PR.

## Sprint 7

Conferido localmente em 24/12/2026 com Python 3.12.3 e 3.12.13 no Linux:

- As páginas em português e espanhol foram lidas por inteiro por revisores que não as escreveram, e o caminho de quem aprende foi seguido em inglês. Todas as correções foram aplicadas em cada idioma em que cabem.
- O achado mais importante: na primeira atividade do ciclo diário de testes, o comando parava em um teste diferente do que está na resposta. A atividade agora executa o arquivo certo.
- O SQL básico que o M05 exige, a semente de um gerador aleatório, `ANY` e os métodos por trás do `with` agora são explicados antes do uso.
- O consumidor de referência aceitou os arquivos congelados desta versão e recusou cada caso inválido. O arquivo com código plantado foi lido e nunca executado.

O que as conferências não provam: que um site mostra o conteúdo corretamente, porque nenhum o usa ainda, nem que as traduções não têm mais nenhum erro. Este registro não verifica: o Windows e o Codex Review, que ficam no PR.

## Sprint 8

Conferido localmente em 24/12/2026 com Python 3.12.3 no Linux:

- O vermelho tem contraste de 4,04:1 com o fundo azul-marinho e de 4,29:1 com o claro, então é usado em formas, não em texto pequeno. Em 24 pixels, o livro e o símbolo de código perdem detalhe.
- O README foi visto em uma simulação do GitHub, em larguras de desktop e celular, claro e escuro.
- Depois do merge do Sprint 7, um teste do Windows falhou na main, e outro falhou na única repetição, então a main fica vermelha até este PR. A causa: no Windows, o pytest também lê as pastas vizinhas à do teste, e outro teste apagou uma delas naquele momento. A falha foi reproduzida no Linux com o trecho do pytest para Windows e some com `--confcutdir`. Os quizzes agora usam essa opção. Os números do README vêm da última execução em que a main estava verde, depois do Sprint 6.

Este registro não verifica: como cada site mostra a imagem de prévia, que o mantenedor envia nas configurações do GitHub, nem o Windows e o Codex Review, que ficam no PR.

## Sprint 9

Conferido em 24/12/2026:

- A falha do Windows não voltou: o Sprint 8 passou no Ubuntu e no Windows no PR e na main, e o README agora usa os números dessa execução da main.
- A descrição, o site, a licença MIT e os 20 tópicos do repositório correspondem ao conteúdo e não precisam mudar.
- Este sprint muda só a apresentação, as notas e as verificações delas.

Este registro faz parte da versão, então foi escrito antes da tag. A tag, a release e a imagem de prévia são conferidas depois da publicação, fora deste arquivo.
