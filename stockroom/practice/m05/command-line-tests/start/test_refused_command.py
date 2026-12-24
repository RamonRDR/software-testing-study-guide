# practice/m05/command-line-tests/start/test_refused_command.py
from stockroom.cli import main


def test_unknown_product_is_refused(tmp_path, capsys):
    main(["--db", str(tmp_path / "stock.db"), "remove", "KEY-001", "1"])
    captured = capsys.readouterr()
    assert "KEY-001 is not in the stock" in captured.out + captured.err
