# Contratos preliminares

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Versão 0.1.0. Nenhuma integração está ativa.

## Manifesto do currículo

O [manifesto](../../../../curriculum/manifest.json) é o inventário planejado, conferido com o seu [schema](../../../../schemas/curriculum-manifest.schema.json).

- Os IDs das entradas seguem `mNN.semantic-slug` e não mudam com títulos ou traduções.
- A ordem é a de navegação. Os pré-requisitos só apontam para módulos e entradas anteriores, então ciclos são impossíveis.
- Títulos e objetivos existem em `en`, `pt-BR` e `es`, com o mesmo número de objetivos.
- Um caminho planejado ainda não pode existir. Uma entrada publicada precisa dos três arquivos, e uma aula publicada também precisa da estrutura fixa de seções.

## Referência

Doze categorias, com 100 registros no total. Os campos de cada registro são definidos no Sprint 5.

## Stockroom

O [Stockroom](../../../../stockroom/stockroom/rules.py) 0.1.0 oferece `Product`, `receive`, `remove` e `needs_restock`. Tipos inválidos geram `TypeError`, valores inválidos geram `ValueError`, e retirar mais do que o estoque gera `InsufficientStock`. As operações devolvem um produto novo e nunca alteram o original. Os próximos sprints ampliam este contrato por versão.

## Aulas e prática

O M00 define o formato das aulas dos outros módulos. O [validador](../../../../scripts/lesson_code.py) e o [teste das aulas](../../../../runtime_tests/test_lessons.py) conferem esse formato.

- Os blocos de código são iguais nos três idiomas.
- Um bloco que começa com `# practice/...` é cópia exata desse arquivo na pasta `stockroom`.
- Um bloco de texto que começa com `$ python` mostra um comando e a saída real dele, e um bloco `pycon` é uma sessão real de Python. O CI executa os dois.
- Os comandos são executados na pasta `stockroom`.
- As respostas de um módulo ficam em `modules/mNN/answers`, com um título por aula.

Um exercício fica em `stockroom/practice/mNN/slug`, com `start` e `solution`. Os defeitos plantados dele estão no [catálogo](../../../../stockroom/practice/defects.json): cada um substitui um trecho que aparece exatamente uma vez em `rules.py`. O [verificador](../../../../stockroom/practice/check.py) exige uma suíte que passe no código correto, sem testes pulados, e que falhe com cada defeito.

## Learning Hub

O consumidor, o lock e os casos negativos chegam no Sprint 7.
