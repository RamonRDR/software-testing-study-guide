import smtplib
from unittest import mock

import pytest

from stockroom.mail import send_mail


def test_message_goes_through_the_configured_server(monkeypatch):
    monkeypatch.setenv("STOCKROOM_MAIL_HOST", "mail.example.com")
    with mock.patch("stockroom.mail.smtplib.SMTP", autospec=smtplib.SMTP) as smtp:
        send_mail("buyer@example.com", "Products to restock: 1", "MOU-001")
    smtp.assert_called_once_with("mail.example.com", timeout=10)
    (message,), _ = smtp.return_value.__enter__.return_value.send_message.call_args
    assert message["To"] == "buyer@example.com"
    assert message["Subject"] == "Products to restock: 1"
    assert message.get_content() == "MOU-001\n"


def test_missing_configuration(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)
    with pytest.raises(RuntimeError, match="set STOCKROOM_MAIL_HOST"):
        send_mail("buyer@example.com", "subject", "text")
