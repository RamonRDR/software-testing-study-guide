# practice/m11/mail-without-server/solution/test_mail.py
import pytest

from stockroom import mail


class FakeServer:
    """Take the place of smtplib.SMTP and keep what it receives."""

    def __init__(self, host, timeout=None):
        self.host, self.timeout, self.messages = host, timeout, []

    def __enter__(self):
        return self

    def __exit__(self, *error):
        return False

    def send_message(self, message):
        self.messages.append(message)


@pytest.fixture
def servers(monkeypatch):
    """Return the list of the servers that the code opens."""
    opened = []

    def open_server(*arguments, **options):
        opened.append(FakeServer(*arguments, **options))
        return opened[-1]

    monkeypatch.setattr(mail.smtplib, "SMTP", open_server)
    monkeypatch.setenv("STOCKROOM_MAIL_HOST", "mail.example.com")
    return opened


def test_the_configured_server_is_used_with_a_time_limit(servers):
    mail.send_mail("buyer@example.com", "Restock", "MOU-001")
    assert [server.host for server in servers] == ["mail.example.com"]
    assert servers[0].timeout is not None


def test_the_message_has_its_subject_and_text(servers):
    mail.send_mail("buyer@example.com", "Restock", "MOU-001")
    (message,) = servers[0].messages
    assert message["To"] == "buyer@example.com"
    assert message["Subject"] == "Restock"
    assert message.get_content() == "MOU-001\n"
