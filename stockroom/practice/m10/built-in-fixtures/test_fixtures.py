# practice/m10/built-in-fixtures/test_fixtures.py
import logging
import subprocess
import sys
from datetime import date

import pytest

from stockroom import alerts
from stockroom.cli import main
from stockroom.rules import Product
from stockroom.stock import Stock
from stockroom.storage import load, save

DAY = date(2027, 1, 15)
CABLE = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


class NothingSent:
    def was_sent(self, sku, day):
        return False

    def record(self, sku, day):
        pass


def test_saved_stock_can_be_loaded(tmp_path):
    path = tmp_path / "stock.json"
    save(Stock([CABLE]), path)
    assert load(path).products() == [CABLE]


@pytest.fixture(scope="module")
def saved_file(tmp_path_factory):
    path = tmp_path_factory.mktemp("stock") / "stock.json"
    save(Stock([CABLE, MOUSE]), path)
    return path


def test_loaded_stock_needs_mice(saved_file):
    assert load(saved_file).to_restock() == ["MOU-001"]


def test_the_configured_buyer_gets_the_mail(monkeypatch):
    sent = []
    monkeypatch.setenv("STOCKROOM_BUYER", "ana@example.com")
    monkeypatch.setattr(alerts, "send_mail", lambda *mail: sent.append(mail[0]))
    alerts.daily_alert(Stock([MOUSE]), NothingSent())
    assert sent == ["ana@example.com"]


def test_an_unknown_product_is_an_error(tmp_path, capsys):
    assert main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"]) == 1
    assert "KEY-001 is not in the stock" in capsys.readouterr().err


def test_each_reading_starts_empty(capsys):
    print("first")
    assert capsys.readouterr().out == "first\n"
    print("second")
    assert capsys.readouterr().out == "second\n"


def test_output_of_another_process(capfd):
    subprocess.run([sys.executable, "-c", "print('label printed')"], check=True, timeout=30)
    assert "label printed" in capfd.readouterr().out


def test_a_failed_alert_is_logged(caplog):
    def broken(subject, text):
        raise ConnectionRefusedError("server is down")

    alerts.notify(Stock([MOUSE]), broken, NothingSent(), DAY)
    assert "alert not sent for MOU-001" in caplog.text


def test_a_sent_alert_is_logged(caplog):
    caplog.set_level(logging.INFO)
    alerts.notify(Stock([MOUSE]), lambda subject, text: None, NothingSent(), DAY)
    [record] = caplog.records
    assert record.levelno == logging.INFO
    assert record.getMessage() == "alert sent for MOU-001"


@pytest.fixture(params=["new", "loaded"])
def stock(request, tmp_path):
    if request.param == "new":
        return Stock([CABLE])
    save(Stock([CABLE]), tmp_path / "stock.json")
    return load(tmp_path / "stock.json")


def test_all_the_cables_can_leave(stock):
    stock.remove("CAB-001", 10)
    assert stock.get("CAB-001").quantity == 0
