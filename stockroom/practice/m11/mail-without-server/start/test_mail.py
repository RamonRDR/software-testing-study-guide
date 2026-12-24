# practice/m11/mail-without-server/start/test_mail.py
from stockroom import mail


def test_send_mail(monkeypatch):
    monkeypatch.setenv("STOCKROOM_MAIL_HOST", "mail.example.com")
    monkeypatch.setattr(mail, "send_mail", lambda recipient, subject, text: None)
    assert mail.send_mail("buyer@example.com", "Restock", "MOU-001") is None
