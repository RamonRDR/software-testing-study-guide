# practice/m04/where-to-patch/example/test_autospec.py
from unittest.mock import patch

import pytest

from stockroom import alerts


def test_a_plain_patch_accepts_an_impossible_call():
    with patch("stockroom.alerts.send_mail") as mail:
        alerts.send_mail("ana@example.com")
    mail.assert_called_once_with("ana@example.com")


def test_autospec_refuses_it_like_the_real_function():
    with patch("stockroom.alerts.send_mail", autospec=True):
        with pytest.raises(TypeError, match="missing a required argument: 'subject'"):
            alerts.send_mail("ana@example.com")
