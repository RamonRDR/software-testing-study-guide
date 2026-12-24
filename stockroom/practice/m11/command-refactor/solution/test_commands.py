# practice/m11/command-refactor/solution/test_commands.py
import pytest

from stockroom.cli import main


@pytest.fixture
def run(tmp_path, capsys):
    """Run a command on a database with 10 cables. Return code, output and errors."""
    def run(*arguments):
        code = main(["--db", str(tmp_path / "stock.db"), *arguments])
        return code, *capsys.readouterr()

    path = tmp_path / "products.csv"
    path.write_text("sku,name,quantity,reorder_point\nCAB-001,USB cable,10,4\n",
                    encoding="utf-8")
    run("import", str(path))
    return run


def test_receive_adds_and_shows_the_total(run):
    assert run("receive", "CAB-001", "5") == (0, "CAB-001 now has 15 units\n", "")


def test_remove_takes_and_shows_the_total(run):
    assert run("remove", "CAB-001", "3") == (0, "CAB-001 now has 7 units\n", "")


@pytest.mark.parametrize(("arguments", "message"), [
    (["remove", "CAB-001", "11"], "CAB-001 has 10 units, cannot remove 11"),
    (["remove", "KEY-001", "1"], "KEY-001 is not in the stock"),
    (["receive", "KEY-001", "1"], "KEY-001 is not in the stock"),
])
def test_refused_command_writes_only_the_error(run, arguments, message):
    assert run(*arguments) == (1, "", f"error: {message}\n")
