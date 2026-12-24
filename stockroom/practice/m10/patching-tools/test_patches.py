# practice/m10/patching-tools/test_patches.py
import os
from unittest.mock import patch

import pytest

from stockroom import alerts
from stockroom.mail import send_mail
from stockroom.rules import Product
from stockroom.stock import Stock


class NothingSent:
    def was_sent(self, sku, day):
        return False

    def record(self, sku, day):
        pass


def make_stock():
    return Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])


def test_the_text_of_the_mail(monkeypatch):
    texts = []
    monkeypatch.setattr(alerts, "send_mail", lambda to, subject, text: texts.append(text))
    alerts.daily_alert(make_stock(), NothingSent())
    assert texts == ["MOU-001"]


@pytest.fixture
def mails(monkeypatch):
    sent = []
    monkeypatch.setattr(alerts, "send_mail", lambda *mail: sent.append(mail[0]))
    return sent


def test_the_configured_buyer(mails, monkeypatch):
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]


def test_mail_needs_a_server(monkeypatch):
    monkeypatch.delenv("STOCKROOM_MAIL_HOST", raising=False)
    with pytest.raises(RuntimeError, match="set STOCKROOM_MAIL_HOST"):
        send_mail("ana@example.com", "subject", "text")


def test_one_mail_is_sent():
    with patch("stockroom.alerts.send_mail") as mail:
        alerts.daily_alert(make_stock(), NothingSent())
    mail.assert_called_once()


def test_a_call_without_subject_is_refused():
    with patch("stockroom.alerts.send_mail", autospec=True):
        with pytest.raises(TypeError, match="missing a required argument: 'subject'"):
            alerts.send_mail("ana@example.com")


def test_nothing_low_sends_nothing():
    with patch.object(alerts, "send_mail", autospec=True) as mail:
        alerts.daily_alert(Stock(), NothingSent())
    mail.assert_not_called()


def test_the_buyer_only_inside_the_block(mails):
    with patch.dict(os.environ, {"STOCKROOM_BUYER": "ana@example.com"}):
        alerts.daily_alert(make_stock(), NothingSent())
    assert mails == ["ana@example.com"]
