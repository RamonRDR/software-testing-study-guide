# Suítes lentas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Medir os testes mais lentos e reduzir o tempo sem perder proteção

## Pré-requisitos

[Testes que dependem da ordem](../order-dependence/README.pt-BR.md), com o ambiente ativo e o terminal na pasta `stockroom`.

## Conceitos

Uma suíte lenta é executada menos vezes, e um defeito encontrado mais tarde custa mais. Mas o palpite sobre o que é lento costuma estar errado, então meça primeiro. A opção `--durations=3` lista as três etapas mais lentas e diz se o tempo foi gasto no teste (`call`), na preparação (`setup`) ou na limpeza (`teardown`).

Em geral, poucos testes gastam a maior parte do tempo. Para cada um, pergunte o que ele está esperando:

- **Uma pausa de verdade.** Passe a espera como parâmetro e confira-a em vez de esperar por ela.
- **Um processo, um arquivo ou um banco** de que a regra não precisa. Teste a regra em um nível mais baixo e mantenha um teste da ligação real.
- **Uma preparação cara repetida em cada teste.** Um escopo maior para a fixture ajuda quando nada a modifica, como no M03.

Apagar ou pular um teste também é rápido, mas aí um defeito pode passar. Depois de cada mudança, confira se a suíte ainda encontra os mesmos defeitos.

## Exemplos

`send_with_retries` espera entre as tentativas. Dois dos testes abaixo conferem a mesma regra: um espera de verdade, e o outro passa uma função que só anota as pausas:

```python
# practice/m07/slow-suites/example/test_retries.py
import time

import pytest


def send_with_retries(send, wait=time.sleep):
    """Try to send three times, with a pause between the attempts."""
    for pause in (0.05, 0.1):
        try:
            return send()
        except OSError:
            wait(pause)
    return send()


def broken_send():
    raise ConnectionRefusedError("server is down")


def test_gives_up_after_three_attempts_slow():
    with pytest.raises(ConnectionRefusedError):
        send_with_retries(broken_send)


def test_gives_up_after_three_attempts_fast():
    pauses = []
    with pytest.raises(ConnectionRefusedError):
        send_with_retries(broken_send, wait=pauses.append)
    assert pauses == [0.05, 0.1]


def test_sends_once_when_the_server_works():
    assert send_with_retries(lambda: "sent") == "sent"
```

```bash
python -m pytest -q --durations=3 practice/m07/slow-suites/example
```

## Resultados esperados

Esta é a saída de uma execução. Os tempos mudam em cada computador, então compare a proporção, e não os números:

```text
...                                                                      [100%]
============================= slowest 3 durations ==============================
0.15s call     practice/m07/slow-suites/example/test_retries.py::test_gives_up_after_three_attempts_slow

(2 durations < 0.005s hidden.  Use -vv to show these durations.)
3 passed in 0.17s
```

Um teste gasta quase todo o tempo. Os outros dois ficam abaixo de 0,005 segundo, e o pytest os esconde. A versão rápida do mesmo teste também é mais forte: ela confere a duração das pausas, e a lenta só espera por elas. Aqui a lenta pode ser removida.

Sem a opção, o resultado é o de sempre:

```text
$ python -m pytest -q practice/m07/slow-suites/example
...                                                                      [100%]
3 passed in 0.16s
```

## Erros comuns

Melhorar um teste de 0,01 segundo porque é fácil, quando outro leva dois segundos. Trocar tudo por dublês: a suíte fica rápida, e ninguém confere se as partes reais se encaixam. Ampliar o escopo de uma fixture que os testes modificam: você ganha tempo e uma dependência de ordem. Medir uma vez só: a primeira execução pode incluir um trabalho que as próximas não repetem.

## Segurança

Antes de substituir um processo ou um banco, descubra qual defeito só o real mostra. Faça essa verificação com a versão lenta ainda presente, para poder comparar.

## Atividade guiada

Alguém achou esta suíte lenta e pulou dois testes. Cada um inicia um novo processo do Python:

```python
# from practice/m07/slow-suites/start/test_refusals.py
@pytest.fixture
def run(tmp_path):
    """Run a command in a new process. Return its code, output and errors."""
    def run(*arguments):
        result = subprocess.run(
            [sys.executable, "-m", "stockroom", "--db", str(tmp_path / "stock.db"), *arguments],
            capture_output=True, text=True, encoding="utf-8", timeout=30)
        return result.returncode, result.stdout, result.stderr
    return run


def test_list_of_an_empty_stock(run):
    assert run("list") == (0, "", "")


@pytest.mark.skip(reason="slow")
def test_remove_refuses_an_unknown_product(run):
    assert run("remove", "KEY-001", "1") == (1, "", "error: KEY-001 is not in the stock\n")


@pytest.mark.skip(reason="slow")
def test_receive_refuses_an_unknown_product(run):
    assert run("receive", "KEY-001", "1") == (1, "", "error: KEY-001 is not in the stock\n")
```

Meça e depois execute o verificador, que não aceita testes pulados:

```bash
python -m pytest -q --durations=3 practice/m07/slow-suites/start
python practice/check.py m07/slow-suites
```

Traga de volta os dois testes e reduza o número de processos. `main`, de `stockroom.cli`, executa um comando no processo atual e devolve o código de saída, e `capsys` lê o que ele imprimiu. O verificador planta três defeitos. Se você usar só `main`, um deles sobrevive: qual, e por quê? Termine com os três encontrados e com um único processo iniciado. Compare com a [resposta](../answers/README.pt-BR.md#suítes-lentas).

## Resumo

Meça, comece pelo mais lento, tire a espera ou o nível de que a regra não precisa e mantenha um teste da ligação real. A prova é um tempo menor com os mesmos defeitos encontrados.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Testes que dependem da ordem](../order-dependence/README.pt-BR.md) · [Próxima: Avaliar a saúde de uma suíte](../suite-health/README.pt-BR.md)
