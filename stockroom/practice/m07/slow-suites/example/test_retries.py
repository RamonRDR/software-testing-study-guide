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
