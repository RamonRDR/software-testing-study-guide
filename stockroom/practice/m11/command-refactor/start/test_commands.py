# practice/m11/command-refactor/start/test_commands.py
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


def test_receive_works(run):
    code, output, errors = run("receive", "CAB-001", "5")
    assert code == 0
